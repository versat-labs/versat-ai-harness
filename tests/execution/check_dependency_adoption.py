"""Explicit local qualification. Use disposable consumers and a prepared wheelhouse."""

import argparse
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import venv
from unittest.mock import patch

import yaml
from provider_fixture import ROOT, git, make_lock, snapshot, verify_cli

sys.path.insert(0, str(ROOT / "scripts/dependencies"))
import check  # noqa: E402
import advisories  # noqa: E402


def require(condition, message):
    if not condition:
        raise AssertionError(message)


def install_twice(folder, direct, lock, wheels):
    observations = []
    for attempt in ("one", "two"):
        env = folder / attempt
        venv.EnvBuilder(with_pip=True).create(env)
        result = env / "report.json"
        subprocess.run(
            [
                env / "bin/python",
                "-I",
                "-m",
                "pip",
                "--isolated",
                "--no-cache-dir",
                "install",
                "--no-index",
                "--only-binary=:all:",
                "--find-links",
                wheels,
                "--require-hashes",
                "--report",
                result,
                "-r",
                lock,
            ],
            check=True,
            stdout=subprocess.DEVNULL,
            timeout=120,
        )
        observations.append(
            check.policy.graph(
                check.policy.parse(direct.read_text()),
                check.policy.parse(lock.read_text(), True),
                json.loads(result.read_bytes()),
                True,
            )
        )
    require(observations[0] == observations[1], "Installations differ")
    return observations[0]


def save(root, title):
    git(root, "add", ".")
    git(
        root,
        "-c",
        "user.name=Fixture",
        "-c",
        "user.email=test@example.invalid",
        "-c",
        "commit.gpgsign=false",
        "commit",
        "-qm",
        title,
    )
    return git(root, "rev-parse", "HEAD")


def tracked(root):
    return {
        path: (root / path).read_bytes() for path in git(root, "ls-files").splitlines()
    }


def compile_lock(root, wheels, uv):
    subprocess.run(
        [
            uv,
            "pip",
            "compile",
            "--no-cache",
            "--offline",
            "--no-index",
            "--find-links",
            wheels,
            "--no-config",
            "--no-header",
            "--no-annotate",
            "--generate-hashes",
            "--python-version",
            "3.11.4",
            "--only-binary",
            ":all:",
            "requirements.in",
            "-o",
            "requirements.txt",
            "--quiet",
        ],
        cwd=root,
        check=True,
        timeout=120,
    )


def rehearse(work, base):
    wheels = check.trusted_path(ROOT, os.environ["VERSAT_WHEELS"])
    uv = Path(shutil.which("uv")).resolve()
    old = work / "previous"
    git(work, "clone", "--quiet", "--no-checkout", "--shared", str(ROOT), str(old))
    git(old, "checkout", "--quiet", "--detach", base)
    provider = work / "provider"
    snapshot(provider)
    root = work / "example"
    shutil.copytree(old / "project-templates/base", root)
    identity_file = root / ".versat/project.yaml"
    identity = yaml.safe_load(identity_file.read_text())
    identity["technologies"] = ["python"]
    identity["project"].update(name="sample", visibility="public")
    identity_file.write_text(yaml.safe_dump(identity))
    lockfile = root / ".versat/standards.lock"
    lockfile.write_text(yaml.safe_dump(make_lock(old, identity)))
    verify_cli(old, root)
    git(root, "init", "-q")
    (root / "CHANGELOG.md").write_text("# Changelog\n\n## [Unreleased]\n")
    (root / "tests").mkdir(exist_ok=True)
    (root / "tests/test_example.py").write_text(
        "import unittest\nclass Existing(unittest.TestCase):\n    def test_contract(self): self.assertEqual(1,1)\n"
    )
    (root / "src").mkdir(exist_ok=True)
    prior = save(root, "Existing consumer")
    original = tracked(root)
    shutil.copytree(
        provider / "project-templates/artifacts/validation/python",
        root,
        dirs_exist_ok=True,
    )
    lockfile.write_text(yaml.safe_dump(make_lock(provider, identity)))
    verify_cli(provider, root)
    config = root / ".versat/validation.yaml"
    cfg = yaml.safe_load(config.read_text())
    cfg["inputs"]["include"].extend(["requirements.in", "requirements.txt"])
    config.write_text(yaml.safe_dump(cfg))
    direct = root / "requirements.in"
    lock = root / "requirements.txt"
    direct.write_text("PyYAML==6.0.1\njsonschema==4.22.0\npackaging==24.2\n")
    compile_lock(root, wheels, uv)
    (root / "CHANGELOG.md").write_text(
        "# Changelog\n\n## [Unreleased]\n\n- Adopt verification.\n"
    )
    head = save(root, "Adopt dependency validation")
    candidate = tracked(root)
    harness = install_twice(
        work / "harness",
        ROOT / "requirements-validation.in",
        ROOT / "requirements-validation.txt",
        wheels,
    )
    consumer = install_twice(work / "consumer", direct, lock, wheels)
    # Isolate deterministic test observations from real service evidence.
    cache = work / "synthetic-cache"
    policy_file = work / "public.json"
    policy_file.write_text(json.dumps({"public": sorted(check.PUBLIC)}))
    os.environ.update(
        VERSAT_ADVISORY_CACHE=str(cache),
        VERSAT_DEPENDENCY_POLICY=str(policy_file),
        VERSAT_HARNESS_ROOT=str(provider),
        PYTHON=sys.executable,
    )
    os.environ.pop("VERSAT_REFRESH_ADVISORIES", None)
    sys.path.insert(
        0, str(provider / "project-templates/artifacts/validation/dependencies")
    )
    import propose

    updates = propose.choices(
        {name: propose.Version(node["version"]) for name, node in consumer.items()},
        wheels,
        set(),
    )
    require(
        {"jsonschema", "pyyaml"} <= updates["compatible"].keys()
        and "breaking-packaging" in updates,
        "Expected grouped and separate major updates",
    )
    require(
        "security"
        in propose.choices({"pyyaml": propose.Version("6.0.1")}, wheels, {"pyyaml"}),
        "Missing security priority",
    )
    require(
        "breaking-packaging"
        in propose.choices({"packaging": propose.Version("0.1")}, wheels, set()),
        "Unstable versions must be separated",
    )
    try:
        propose.render(
            direct.read_text(),
            lock.read_text(),
            {"attrs": propose.Version("1.0")},
            wheels,
            uv,
        )
    except ValueError:
        pass
    else:
        raise AssertionError("Unsatisfiable update emitted")
    refreshed = propose.render(
        direct.read_text(), lock.read_text(), updates["compatible"], wheels, uv
    )
    updated = check.resolve(*refreshed, check.PUBLIC, wheels)
    for graphs in ([consumer], [consumer, updated]):
        forms = {}
        for graph in graphs:
            for name, node in graph.items():
                forms[name + "@" + node["version"]] = [node["distribution"]]
        with patch.object(advisories, "lookup", return_value=[]):
            advisories.observe(
                sorted(forms),
                check.TARGET,
                check.policy_digest(check.settings(root)),
                cache,
                forms,
            )

    def wrapper(expected):
        run = subprocess.run(
            ["bash", "scripts/validate/run.sh", "--quality-base", prior],
            cwd=root,
            capture_output=True,
            timeout=180,
        )
        require(run.returncode == expected, run.stderr.decode()[-800:])

    wrapper(0)
    direct.write_text("PyYAML==6.0.2\n")
    wrapper(1)
    direct.write_bytes(candidate["requirements.in"])
    wrapper(0)
    patches = []
    for _ in range(2):
        run = subprocess.run(
            [
                sys.executable,
                Path(propose.__file__),
                "requirements.in",
                "--uv",
                uv,
                "--group",
                "compatible",
            ],
            cwd=root,
            capture_output=True,
            timeout=180,
        )
        require(
            b"requirements.txt" in run.stdout and b"requirements.in" in run.stdout,
            run.stderr.decode()[-800:],
        )
        require(b'"result": "pass"' in run.stderr, run.stderr.decode()[-800:])
        require(
            run.returncode == 0 or b"CHANGELOG" in run.stderr,
            "Unexpected validation failure",
        )
        patches.append(run.stdout)
    require(
        patches[0] == patches[1]
        and tracked(root) == candidate
        and git(root, "rev-parse", "HEAD") == head,
        "Unstable proposal or changed source",
    )
    # Switch only the disposable rehearsal repository to its original commit.
    git(root, "switch", "--quiet", "--detach", prior)
    require(tracked(root) == original, "Consumer rollback differs")
    verify_cli(old, root)
    subprocess.run(
        [
            sys.executable,
            "-m",
            "unittest",
            "test_ci.VisibilityCompositionTests",
            "test_private_candidate",
        ],
        cwd=ROOT / "tests/execution",
        check=True,
        timeout=240,
    )
    return dict(
        target=check.TARGET,
        provider=git(provider, "rev-parse", "HEAD"),
        base=base,
        harness=check.policy.digest(harness),
        consumer=check.policy.digest(consumer),
        installations=4,
        proposal="stable",
        rollback="identical",
        observations="synthetic",
    )


if __name__ == "__main__":
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("--base", required=True)
    args = cli.parse_args()
    with tempfile.TemporaryDirectory() as work:
        print(json.dumps(rehearse(Path(work).resolve(), check.commit(ROOT, args.base))))
