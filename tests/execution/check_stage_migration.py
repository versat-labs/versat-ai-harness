"""Exercise explicit v2 to v3 migration against an immutable provider snapshot."""

from pathlib import Path
import tempfile
import shutil
import yaml
from provider_fixture import ROOT, git, make_lock, snapshot, verify_cli

PREVIOUS = "ceb4934975dd17006926d211b8f75376b88ff513"


def rehearse(work):
    old, new, app = (work / n for n in ("previous", "current", "app"))
    git(work, "clone", "-q", "--no-checkout", "--shared", str(ROOT), str(old))
    git(old, "checkout", "-q", "--detach", PREVIOUS)
    snapshot(new)
    shutil.copytree(old / "project-templates/base", app)
    manifest = app / ".versat/project.yaml"
    lock = app / ".versat/standards.lock"
    identity = yaml.safe_load(manifest.read_text())
    identity["project"].update(
        name="content-site", owner="content", visibility="internal"
    )
    identity["technologies"] = ["python", "fastapi"]
    manifest.write_text(yaml.safe_dump(identity))
    lock.write_text(yaml.safe_dump(make_lock(old, identity)))
    custom = app / "custom-check"
    custom.write_text("preserve")

    def assets(provider):
        shutil.copytree(
            provider / "project-templates/artifacts/validation/python",
            app,
            dirs_exist_ok=True,
        )

    assets(old)
    wrapper = app / "scripts/validate/run.sh"
    config = app / ".versat/validation.yaml"
    before = {p: p.read_bytes() for p in (manifest, lock, custom, wrapper, config)}
    original = verify_cli(old, app)
    verify_cli(new, app, 2)
    upgraded = dict(
        identity,
        schema_version=3,
        project=dict(identity["project"], lifecycle_stage="production"),
    )
    manifest.write_text(yaml.safe_dump(upgraded))
    verify_cli(new, app, 2)
    verify_cli(old, app, 2)
    lock.write_text(yaml.safe_dump(make_lock(new, upgraded)))
    assets(new)
    if (
        b"infrastructure/discover.py" not in wrapper.read_bytes()
        or config.read_bytes() != before[config]
    ):
        raise AssertionError("Wrapper or original checks missing")
    current = verify_cli(new, app)
    if (
        current["standards"].count("core/infrastructure.md") != 1
        or custom.read_bytes() != before[custom]
    ):
        raise AssertionError("Selection or custom check changed")
    for path, data in before.items():
        path.write_bytes(data)
    if verify_cli(old, app) != original or any(
        p.read_bytes() != v for p, v in before.items()
    ):
        raise AssertionError("Rollback differs")
    print("PASS v2 control, mixed versions rejected, v3 adoption and rollback")


if __name__ == "__main__":
    with tempfile.TemporaryDirectory() as directory:
        rehearse(Path(directory))
