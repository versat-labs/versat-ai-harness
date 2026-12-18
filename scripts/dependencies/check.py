"""Read-only dependency validation for a Git target and working candidate."""

import argparse
import hashlib
import json
import os
from pathlib import Path
import platform
import re
import subprocess
import sys
import tempfile
import time
import tomllib

PACKAGE = Path(__file__).resolve().parents[2]
sys.path[:0] = [str(PACKAGE / "validators"), str(PACKAGE / "scripts/dependencies")]
from dependencies import policy  # noqa: E402
from quality.validate import commit, event_base  # noqa: E402
from advisories import observe  # noqa: E402
from native import decisions, equivalent  # noqa: E402

TARGET = "/".join([platform.system(), platform.machine(), platform.python_version()])
LEGACY = "ff9a98f23e64bbb612d6837b0273700cccf2336f"
LEGACY_SHA = "32b985d71a912860df87f49b24b7c17ff02b6615581a0f09a7d9be6cf0850707"
PUBLIC = {
    "attrs",
    "jsonschema",
    "jsonschema-specifications",
    "packaging",
    "pyyaml",
    "referencing",
    "rpds-py",
    "ruff",
    "typing-extensions",
}
NATIVE = re.compile(r"requirements(?:-[\w.-]+)?\.(in|txt)$")
OTHER = re.compile(
    r"(?:requirements(?:[-_][^/]*)?\.(?:txt|in)|pyproject\.toml|Pipfile(?:\.lock)?|poetry\.lock|uv\.lock|package(?:-lock)?\.json|npm-shrinkwrap\.json|yarn\.lock|pnpm-lock\.yaml|pom\.xml|.*\.[cfv][sb]proj|packages\.(?:config|lock\.json)|directory\.packages\.props|pubspec\.(?:yaml|lock))$",
    re.I,
)


def git(root, *args):
    run = subprocess.run(["git", "-C", root, *args], capture_output=True, timeout=45)
    if run.returncode:
        raise ValueError("Restore complete Git history and target inputs")
    return run.stdout


def paths(root, base=None):
    if base:
        for row in git(root, "ls-tree", "-r", "-z", base).split(b"\0"):
            if row:
                info, name = row.split(b"\t", 1)
                yield name.decode(), info.split()[0].startswith(b"100")
    else:
        for row in git(root, "ls-files", "--cached", "-z").split(b"\0"):
            if row:
                yield row.decode(), True
        for row in git(root, "ls-files", "--others", "--exclude-standard", "-z").split(
            b"\0"
        ):
            if row:
                yield row.decode(), False


def inputs(root, base=None):
    files = {}
    folded = set()
    for name, regular in paths(root, base):
        path = Path(name)
        if path.parts[:2] == (".versat", "validation-runs"):
            continue
        if not OTHER.fullmatch(path.name):
            continue
        if (
            path.parts[0] == ".harness-provider"
            and (root / path.parts[0]).resolve() == PACKAGE
        ):
            continue
        if not regular:
            raise ValueError("Stage new package inputs and remove unsafe Git entries")
        if name.casefold() in folded or ".." in path.parts or path.is_absolute():
            raise policy.Violation("Resolve ambiguous manifest paths")
        folded.add(name.casefold())
        if base:
            raw = git(root, "show", base + ":" + name)
        else:
            file = root / path
            if any((root / p).is_symlink() for p in (path, *path.parents)):
                raise policy.Violation("Replace symlinked package inputs")
            if not file.exists():
                raise ValueError("Stage deleted package inputs")
            if not file.is_file() or file.stat().st_size > 4_000_000:
                raise ValueError("Invalid package input")
            raw = file.read_bytes()
        if len(raw) > 4_000_000:
            raise ValueError("Package input too large")
        data = raw.decode()
        if path.name == "pyproject.toml":
            cfg = tomllib.loads(data)
            if not (
                {"project", "build-system", "dependency-groups"} & cfg.keys()
                or {"poetry", "uv", "pdm"} & cfg.get("tool", {}).keys()
            ):
                continue
        files[name] = data
    return files


def discover(root, base):
    if git(root, "rev-parse", "--is-shallow-repository").strip() != b"false":
        raise ValueError("Fetch complete history")
    oid = commit(root, base)
    return oid, inputs(root, oid), inputs(root)


def trusted_path(root, value):
    path = Path(value)
    if (
        not path.is_absolute()
        or path.is_symlink()
        or path.resolve().is_relative_to(root.resolve())
    ):
        raise ValueError("Use trusted storage outside the checkout")
    return path.resolve()


def settings(root):
    config = os.environ.get("VERSAT_DEPENDENCY_POLICY")
    if config:
        path = trusted_path(root, config)
        if path.stat().st_mode & 0o022 or path.stat().st_uid not in (0, os.getuid()):
            raise ValueError("Restore trusted policy permissions")
        value = json.loads(path.read_text())
        if not isinstance(value, dict) or not isinstance(value.get("public", []), list):
            raise ValueError("Review the external dependency policy")
        return value
    return {"public": sorted(PUBLIC) if root == PACKAGE else []}


def resolve(manifest, lock, public, wheels):
    direct = policy.parse(manifest)
    pins = policy.parse(lock, True)
    if (direct.keys() | pins.keys()) - set(public):
        raise ValueError(
            "Package lookup not authorized. Configure trusted native coverage"
        )
    if sys.version_info[:2] != (3, 11) or platform.system() not in {"Linux", "Darwin"}:
        raise ValueError("Use a supported CPython 3.11 reference target")
    with tempfile.TemporaryDirectory() as tmp:
        report = Path(tmp) / "report.json"
        clean = Path(tmp) / "locked.txt"
        clean.write_text(
            "".join(
                f"{name}{req.specifier} "
                + " ".join("--hash=sha256:" + h for h in hashes)
                + "\n"
                for name, (req, hashes) in pins.items()
            )
        )
        source = (
            ["--no-index", "--find-links", str(wheels)]
            if wheels
            else ["--index-url", policy.SOURCE]
        )
        run = subprocess.run(
            [
                sys.executable,
                "-I",
                "-B",
                "-m",
                "pip",
                "--isolated",
                "--disable-pip-version-check",
                "--no-cache-dir",
                "install",
                "--dry-run",
                "--ignore-installed",
                # Validate dependencies against the full lock locally. Never follow metadata URLs.
                "--no-deps",
                "--only-binary=:all:",
                "--require-hashes",
                "--retries",
                "0",
                "--report",
                report,
                *source,
                "-r",
                clean,
            ],
            env={"PATH": os.defpath, "HOME": tmp, "PIP_CONFIG_FILE": os.devnull},
            cwd=tmp,
            stdin=subprocess.DEVNULL,
            capture_output=True,
            timeout=120,
        )
        if run.returncode:
            if any(
                code in run.stderr
                for code in [
                    b"ResolutionImpossible",
                    b"THESE PACKAGES DO NOT MATCH",
                    b"all requirements must have",
                    b"Hashes are required",
                ]
            ):
                raise policy.Violation(
                    "Conflict or invalid hash. Recompile the reviewed lock"
                )
            raise ValueError("Restore compatible approved wheels and pip")
        return policy.graph(direct, pins, json.loads(report.read_bytes()), bool(wheels))


def graphs(root, files, config, wheels, legacy=False):
    graphs = {}
    files = files.copy()
    if legacy and root == PACKAGE and set(files) == {"requirements-validation.txt"}:
        data = files["requirements-validation.txt"]
        if hashlib.sha256(data.encode()).hexdigest() == LEGACY_SHA:
            files["requirements-validation.in"] = data
            files["requirements-validation.txt"] = (
                PACKAGE / "validators/dependencies/ff9a98f.pins"
            ).read_text()
    for name in sorted(files):
        native = NATIVE.fullmatch(Path(name).name)
        if not native:
            if not os.environ.get("GITHUB_ACTIONS"):
                print("Uncovered input", repr(name), file=sys.stderr)
            raise ValueError(
                "Uncovered package input. Configure a reviewed native check"
            )
        if name.endswith(".txt"):
            if name[:-4] + ".in" not in files:
                raise ValueError(
                    "Pair standalone requirements with their direct inputs"
                )
            continue
        lock = name[:-3] + ".txt"
        if lock not in files:
            raise policy.Violation("Regenerate the missing package lock")
        try:
            graphs[name] = resolve(files[name], files[lock], config["public"], wheels)
        except (ValueError, OSError):
            if not os.environ.get("GITHUB_ACTIONS"):
                print("Check package input", repr(name), file=sys.stderr)
            raise
    return graphs


def binding(root, info, config):
    return policy.digest(
        [info, TARGET, config, (PACKAGE / "standards/core/dependencies.md").read_text()]
    )


def policy_digest(config):
    return policy.digest(
        [config, (PACKAGE / "standards/core/dependencies.md").read_text()]
    )


def assess(root, base, *, details=False, collector=observe):
    info = discover(root, base)
    oid, previous, current = info
    if not previous and not current:
        if discover(root, base) != info:
            raise ValueError("Inputs changed. Rerun the full command")
        return 0, None
    if oid == commit(root, "HEAD") and previous == current:
        raise ValueError("Select an independent target for delivery")
    config = settings(root)
    wheels = os.environ.get("VERSAT_WHEELS")
    wheels = trusted_path(root, wheels) if wheels else None
    before = binding(root, info, config)
    if "equivalent" in config:
        proof = equivalent(root, info, TARGET, config["equivalent"])
        if before != binding(root, discover(root, base), settings(root)):
            raise ValueError("Inputs changed during native evaluation")
        return 0, dict(
            result="pass",
            inputs=before,
            base_graph=policy.digest(previous),
            candidate_graph=policy.digest(current),
            policy=policy_digest(config),
            target=TARGET,
            source="reviewed-native",
            observation=policy.digest(proof),
            observed=proof["observed"],
            expires=proof["expires"],
            coverage=proof["coverage"],
            findings=proof["findings"],
        )
    old = graphs(root, previous, config, wheels, oid == LEGACY)
    new = graphs(root, current, config, wheels)
    keys = policy.coordinates([*old.values(), *new.values()])
    cache = os.environ.get("VERSAT_ADVISORY_CACHE")
    policy_id = policy_digest(config)
    forms = {}
    for graph in [*old.values(), *new.values()]:
        for name, node in graph.items():
            key = name + "@" + node["version"]
            forms[key] = sorted(set([*forms.get(key, []), node["distribution"]]))
    observation = collector(
        keys, TARGET, policy_id, trusted_path(root, cache) if cache else None, forms
    )
    code, issues, expires = policy.evaluate(
        old,
        new,
        observation,
        int(time.time()),
        TARGET,
        decisions(root, config),
        config.get("stricter", []),
    )
    if before != binding(root, discover(root, base), settings(root)):
        raise ValueError("Inputs changed. Rerun the full command")
    if details and not os.environ.get("GITHUB_ACTIONS"):
        print(json.dumps(issues), file=sys.stderr)
    result = dict(
        result=["pass", "fail", "unverified"][code],
        inputs=before,
        base_graph=policy.digest(old),
        candidate_graph=policy.digest(new),
        policy=policy_id,
        target=TARGET,
        source=policy.FEED,
        observation=policy.digest(observation),
        observed=observation["observed"],
        expires=expires,
        coverage=len(keys),
        findings=len(issues),
    )
    return code, result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=Path.cwd())
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument("--base")
    group.add_argument("--github-event", type=Path)
    parser.add_argument("--details", action="store_true")
    args = parser.parse_args()
    root = args.root.resolve()
    try:
        base = args.base or event_base(
            root,
            os.environ.get("GITHUB_EVENT_NAME"),
            json.loads(args.github_event.read_bytes()),
        )
        code, summary = assess(root, base, details=args.details)
        print(json.dumps(summary or {"dependencies": "no managed inputs"}))
        if summary and summary["findings"]:
            print(
                "Findings require review. Use --details in an authorized local environment.",
                file=sys.stderr,
            )
        if code:
            print(
                "Review dependency advisories and refresh evidence in a trusted environment",
                file=sys.stderr,
            )
        return code
    except policy.Violation as err:
        print("Dependency failure:", err, file=sys.stderr)
        return 1
    except (
        ValueError,
        OSError,
        KeyError,
        TypeError,
        AttributeError,
        subprocess.SubprocessError,
    ) as err:
        print(
            "Dependency check unverified:",
            str(err)
            if type(err) is ValueError and not os.environ.get("GITHUB_ACTIONS")
            else "Check history, package inputs, trusted sources and advisory access",
            file=sys.stderr,
        )
        return 2


if __name__ == "__main__":
    sys.exit(main())
