"""Run only reviewed, backend-free, mock-only plans in an offline container."""

import hashlib
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from discover import discover, git, EXTENSIONS  # noqa: E402
from infrastructure.native import counts, preflight, require  # noqa: E402

IMAGE = "alpine@sha256:49340b346798875b5592e5d420241f2f9cfba5f47e62ebb1446a1b34734e898f"
LINT = "3265635aa3832d84f7718d2315947a51cccb0b31634421776e9ac405c74c1923"
SCRIPT = """
set -eu
export HOME=/tmp CHECKPOINT_DISABLE=1 TF_CLI_CONFIG_FILE=/tmp/terraform.rc
echo 'provider_installation { filesystem_mirror { path = "/mirror" } }' > /tmp/terraform.rc
export PATH=/tools:/usr/bin:/bin
cp -R /input /tmp/review
cd "/tmp/review/$1"
terraform fmt -check -recursive >&2
terraform init -backend=false -input=false -lockfile=readonly >&2
terraform validate -json >&2
tflint --no-color >&2
terraform test -json
"""


def verify(file, digest):
    with file.open("rb") as stream:
        require(
            hashlib.file_digest(stream, "sha256").hexdigest() == digest,
            "tool or provider integrity mismatch",
        )


def execute(root, tools, entry, modules, parser):
    catalog = json.loads((HERE / "providers.json").read_bytes())
    path = entry["path"]
    with tempfile.TemporaryDirectory() as directory:
        stage = Path(directory)
        inputs = stage / "input"
        mirror = stage / "mirror"
        mirror.mkdir()
        approved = {}
        for module in modules:
            rel = os.path.relpath(module["path"], path)
            approved[rel if rel.startswith(".") else "./" + rel] = module
        # Only tracked, regular HCL and lock files enter the container.
        docs = {}
        for file in git(root, "ls-files", "-z").split("\0"):
            if not file.endswith(EXTENSIONS) or str(Path(file).parent) not in {
                path,
                *(m["path"] for m in modules),
            }:
                continue
            target = inputs / file
            target.parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(root / file, target)
            parsed = parser.loads(target.read_text())
            if str(Path(file).parent) == path:
                docs[target.name] = parsed
            else:
                require(
                    target.suffix == ".tf"
                    and set(parsed) <= {"variable", "output", "locals"},
                    "unsupported vendored module",
                )
        expected, providers = preflight(docs, catalog, approved)
        for key, source in providers.items():
            _, version, digest, h1 = catalog[key]
            zipfile = (
                Path(source) / f"terraform-provider-{key}_{version}_linux_arm64.zip"
            )
            (mirror / zipfile).parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(tools / "mirror" / zipfile, mirror / zipfile)
            verify(mirror / zipfile, digest)
        (stage / "bin").mkdir()
        for tool, digest in (("terraform", entry["integrity"]), ("tflint", LINT)):
            dest = stage / "bin" / tool
            shutil.copyfile(tools / "bin" / tool, dest)
            verify(dest, digest)
            dest.chmod(0o555)
        args = [
            "docker",
            "run",
            "--rm",
            "--pull=never",
            "--platform=linux/arm64",
            "--network=none",
            "--read-only",
            "--cap-drop=ALL",
            "--security-opt=no-new-privileges",
            "--pids-limit=128",
            "--memory=2g",
            "--tmpfs=/tmp:rw,exec,nosuid,size=1500m",
        ]
        for source, destination in (
            (stage / "bin", "tools"),
            (inputs, "input"),
            (mirror, "mirror"),
        ):
            args.extend(
                ["--mount", f"type=bind,src={source},dst=/{destination},readonly"]
            )
        result = subprocess.run(
            [*args, IMAGE, "sh", "-c", SCRIPT, "sh", path],
            capture_output=True,
            timeout=240,
            env={"PATH": os.environ["PATH"], "HOME": str(stage)},
        )
        if result.returncode in (125, 126, 127):
            raise OSError("container unavailable")
        require(result.returncode == 0, "native validation failed")
        return counts(result.stdout, expected)


def main(report):
    root = Path.cwd()
    label = "inventory"
    try:
        data = discover(root)
        tools = Path(os.environ["VERSAT_TERRAFORM_TOOLS"]).resolve(strict=True)
        if (
            tools.is_relative_to(root)
            or (tools / "hcl").resolve().is_relative_to(root)
            or not all(
                (tools / "hcl" / (pin + ".dist-info")).is_dir()
                for pin in (
                    "python_hcl2-7.3.1",
                    "regex-2026.12.19",
                    "lark-1.2.2",
                    "python_dateutil-2.9.0.post0",
                    "six-1.17.0",
                )
            )
        ):
            raise OSError("trusted tools missing")
        sys.path.insert(0, str(tools / "hcl"))
        import hcl2

        total = 0
        for index, entry in enumerate(data["roots"], 1):
            label = f"root {index}"
            n = execute(root, tools, entry, data["modules"], hcl2)
            print(label, n, "mock plans passed")
            total += n
        require(total > 0, "empty suite")
        report.write_text(
            json.dumps(
                dict(
                    schema_version=1,
                    collected=total,
                    executed=total,
                    skipped=0,
                    failed=0,
                    errors=0,
                )
            )
        )
        return 0
    except (KeyError, ImportError, OSError, subprocess.SubprocessError):
        print(label, "unverified, restore reviewed tools, mirror and local Docker")
        return 2
    except Exception as error:
        # Parser diagnostics and Terraform stderr may contain values from input.
        print(
            label,
            "review HCL, provider locks, mocks and native checks",
            type(error).__name__,
        )
        return 1


if __name__ == "__main__":
    sys.exit(main(Path(sys.argv[2])))
