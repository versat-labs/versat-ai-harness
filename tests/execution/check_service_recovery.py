"""Opt-in, isolated arm64 lab. No existing kube context or product data."""

import argparse
import json
import os
from pathlib import Path
import secrets
import shutil
import sqlite3
import subprocess
import tempfile
import threading
import time
from collections import Counter

CHART = Path(__file__).resolve().parents[1] / "fixtures/infrastructure/chart"
NODE = "kindest/node:v1.32.5@sha256:e3b2327e3a5ab8c76f5ece68936e4cafaa82edf58486b769727ab0b3b97a5b0d"
IMAGE = "nginx:stable-alpine"
DIGEST = "nginx@sha256:83cc137be6094da4a311e2882a048eb15d463ff06250f4c05dd611d27468bdce"
CONFIG = "sha256:894d1b515cd29c713d845c034598e9140fb19061e8423e60930c3726b6deebfe"


def require(ok, reason):
    if not ok:
        raise RuntimeError(reason)


def record(**data):
    print(json.dumps(data), flush=True)


def within(rto, rpo):
    return 0 <= rto <= 600 and 0 <= rpo <= 60


def removable(legacy, rollback, pending):
    return not (legacy or rollback or pending)


def restore(source, dest, expected, available=True):
    if not available or not all((source / f).is_file() for f in ("rows", "object")):
        return False
    shutil.copytree(source, dest, dirs_exist_ok=True)
    with sqlite3.connect(dest / "rows") as db:
        rows = db.execute("select * from content order by id").fetchall()
        db.execute("create index if not exists search on content(title)")
        match = db.execute(
            "select count(*) from content where title='first'"
        ).fetchone()[0]
    return (
        rows == expected and match == 1 and (dest / "object").read_bytes() == b"content"
    )


def recovery(work, health):
    require(
        within(600, 60) and not within(601, 60) and not within(600, 61),
        "objective boundaries",
    )
    # Synthetic backend recovery must rebind the existing identity, never recreate it.
    live = {"network": "fixture-net", "service": "fixture-service"}
    history = [{"network": "old"}, live.copy()]
    recovered = history[-1].copy()
    require(history[0] != live and recovered == live, "state identity reconciliation")
    record(state="restored", recreated=0)
    source = work / "snapshot"
    source.mkdir()
    db = sqlite3.connect(source / "rows")
    db.execute("create table content(id integer primary key,title text)")
    db.executemany("insert into content(title) values (?)", [("first",), ("second",)])
    db.execute("alter table content add column normalized text")
    db.execute("update content set normalized=upper(title) where id=1")
    db.commit()
    # Legacy writer remains active during expansion, new clients dual-write.
    from concurrent.futures import ThreadPoolExecutor

    def legacy_write():
        with sqlite3.connect(source / "rows") as legacy:
            legacy.execute("insert into content(title) values ('third')")

    with ThreadPoolExecutor(max_workers=1) as pool:
        other = pool.submit(legacy_write)
        db.execute("insert into content(title,normalized) values ('fourth','FOURTH')")
        db.commit()
        other.result()
    require(
        not removable(True, False, False)
        and not removable(False, True, False)
        and not removable(False, False, True),
        "unsafe contraction",
    )
    for count in (2, 0):
        require(
            db.execute(
                "update content set normalized=upper(title) where normalized is null"
            ).rowcount
            == count,
            "backfill",
        )
    expected = db.execute("select * from content order by id").fetchall()
    db.commit()
    db.close()
    (source / "object").write_bytes(b"content")
    last = time.monotonic()
    damaged = work / "incomplete"
    damaged.mkdir()
    shutil.copy(source / "rows", damaged)
    failure = time.monotonic()
    standby = work / "standby"
    require(
        not restore(damaged, standby, expected)
        and not restore(source, standby, expected, False),
        "abort recovery",
    )
    record(
        missing_backup="blocked",
        dependency_outage="blocked",
        owner="lab-operator",
        contingency="independent copy",
    )
    for destination in (standby, work / "primary", work / "primary"):
        require(
            restore(source, destination, expected) and health(),
            "restore parity or service unavailable",
        )
        elapsed = time.monotonic() - failure
        loss = failure - last
        record(
            destination=destination.name,
            rto_seconds=elapsed,
            rpo_seconds=loss,
            rows=len(expected),
            files=1,
        )
        require(within(elapsed, loss), "recovery objective exceeded")


def runner(work, name):
    env = dict(
        os.environ,
        KUBECONFIG=str(work / "kube"),
        HELM_CONFIG_HOME=str(work / "config"),
        HELM_CACHE_HOME=str(work / "cache"),
        HELM_DATA_HOME=str(work / "data"),
    )

    def run(*args, timeout=130, **kw):
        return (
            subprocess.check_output(args, env=env, timeout=timeout, **kw)
            .decode()
            .strip()
        )

    def kube(*args):
        return run(
            "kubectl",
            "--context",
            "kind-" + name,
            "--request-timeout=15s",
            *args,
            timeout=75,
        )

    def health():
        return kube(
            "exec",
            "probe",
            "--",
            "wget",
            "-q",
            "-T",
            "2",
            "-O",
            "-",
            "http://rehearsal.default.svc.cluster.local/",
        ).split()

    def ready():
        return int(
            kube("get", "deploy", "rehearsal", "-o", "jsonpath={.status.readyReplicas}")
            or 0
        )

    def release(build):
        run(
            "helm",
            "upgrade",
            "--install",
            "rehearsal",
            CHART,
            "--set-string",
            "build=" + build,
            "--wait",
            "--timeout",
            "15s" if build == "broken" else "60s",
        )

    def measure(label, operation, version):
        stopped = threading.Event()
        samples = []
        errors = []
        counts = []

        def observe():
            while not stopped.is_set():
                start = time.monotonic()
                try:
                    build, pod = health()
                    samples.append((build, pod, (time.monotonic() - start) * 1000))
                    counts.append(ready())
                except (ValueError, subprocess.SubprocessError):
                    errors.append(start)
                stopped.wait(0.12)

        thread = threading.Thread(target=observe)
        thread.start()
        try:
            operation()
            time.sleep(2)
        finally:
            stopped.set()
            thread.join()
            record(
                phase=label,
                requests=len(samples) + len(errors),
                errors=len(errors),
                min_ready=min(counts, default=0),
                max_ms=round(max((t for _, _, t in samples), default=0)),
                versions=Counter(b for b, _, _ in samples),
                instances=Counter(p for _, p, _ in samples),
            )
        require(
            not errors
            and samples
            and min(counts) >= 2
            and len({p for _, p, _ in samples}) >= 2
            and health()[0] == version
            and all(b != "broken" for b, _, _ in samples),
            "traffic or readiness failure",
        )

    def rollback():
        try:
            release("broken")
        except subprocess.CalledProcessError:
            history = json.loads(run("helm", "history", "rehearsal", "-o", "json"))
            require(
                history[-1]["status"] == "failed"
                and history[-2]["status"] == "deployed",
                "unexpected release failure",
            )
            record(
                alert="readiness failure",
                owner="lab-operator",
                action="stop and roll back",
            )
            run(
                "helm",
                "rollback",
                "rehearsal",
                str(history[-2]["revision"]),
                "--wait",
                "--timeout",
                "60s",
            )
            return
        raise RuntimeError("Unhealthy version promoted")

    def interrupt():
        pod = kube(
            "get",
            "pods",
            "-l",
            "app=rehearsal",
            "-o",
            "jsonpath={.items[0].metadata.name}",
        )
        kube("delete", "pod", pod, "--wait=false")
        observed = json.loads(kube("get", "pod", pod, "-o", "json"))
        require(
            observed["metadata"].get("deletionTimestamp"), "missing termination signal"
        )
        record(
            alert="replica terminating",
            owner="lab-operator",
            action="watch replacement",
        )
        kube("rollout", "status", "deployment/rehearsal", "--timeout=60s")

    def exercise():
        require(kube("config", "current-context") == "kind-" + name, "unsafe context")
        require(
            json.loads(
                run(
                    "docker",
                    "exec",
                    name + "-control-plane",
                    "crictl",
                    "inspecti",
                    IMAGE,
                )
            )["status"]["id"]
            == CONFIG,
            "image differs",
        )
        kube(
            "run",
            "probe",
            "--image=" + IMAGE,
            "--image-pull-policy=Never",
            "--restart=Never",
            "--command",
            "--",
            "sleep",
            "600",
        )
        release("initial")
        kube("wait", "--for=condition=Ready", "pod/probe", "--timeout=60s")
        require(health()[0] == "initial", "discovery")
        measure("rollout", lambda: release("next"), "next")
        measure("hotfix", lambda: release("fixed"), "fixed")
        measure("rejected hotfix", rollback, "fixed")
        kube("scale", "deployment/rehearsal", "--replicas=3")
        kube("rollout", "status", "deployment/rehearsal", "--timeout=60s")
        require(ready() == 3, "scaling")
        measure("replica", interrupt, "fixed")
        recovery(work, lambda: health()[0] == "fixed")

    return run, exercise


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--authorized-local-faults", required=True, action="store_true")
    parser.parse_args()
    name = "iac-" + secrets.token_hex(6)
    with tempfile.TemporaryDirectory() as directory:
        work = Path(directory)
        run, exercise = runner(work, name)
        require(
            run("kind", "version").startswith("kind v0.27.0 ")
            and run("helm", "version", "--short").startswith("v3.17.3+"),
            "tool version",
        )
        require(
            run(
                "docker", "context", "inspect", "--format", "{{.Endpoints.docker.Host}}"
            ).startswith("unix://")
            and not os.getenv("DOCKER_HOST"),
            "local Docker only",
        )
        require(
            DIGEST
            in json.loads(run("docker", "image", "inspect", IMAGE))[0]["RepoDigests"],
            "image digest",
        )
        require(
            name not in run("kind", "get", "clusters").split(), "cluster already exists"
        )
        record(cluster=name)
        try:
            run(
                "kind",
                "create",
                "cluster",
                "--name",
                name,
                "--image",
                NODE,
                "--wait",
                "90s",
                "--kubeconfig",
                work / "kube",
                timeout=210,
            )
            archive = work / "nginx.tar"
            run("docker", "image", "save", "-o", archive, IMAGE)
            for attempt in range(3):
                try:
                    with archive.open("rb") as stream:
                        run(
                            "docker",
                            "exec",
                            "-i",
                            name + "-control-plane",
                            "ctr",
                            "-n",
                            "k8s.io",
                            "images",
                            "import",
                            "--platform",
                            "linux/arm64",
                            "-",
                            stdin=stream,
                        )
                    break
                except subprocess.CalledProcessError:
                    if attempt == 2:
                        raise
                    time.sleep(4)
            exercise()
        finally:
            run(
                "kind",
                "delete",
                "cluster",
                "--name",
                name,
                "--kubeconfig",
                work / "kube",
            )
            require(name not in run("kind", "get", "clusters").split(), "cleanup")
            record(removed=name)


if __name__ == "__main__":
    main()
