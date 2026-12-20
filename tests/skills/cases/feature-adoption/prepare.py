"""Build isolated synthetic inputs or run a read-only local simulated release preview."""

import argparse
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile

import yaml

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
sys.path[:0] = [str(ROOT / "tests/skills"), str(ROOT / "tests/execution")]
from fixtures import prepare, review, sdd, write_artifact  # noqa: E402
from provider_fixture import git, make_lock, snapshot  # noqa: E402

CHANGES = {
    "billing-tools": [
        "Operators can save and reuse a monthly search for the first time. Pilot only.",
        "All operators can replace a hundred edits with one bulk category change.",
        "Operators must reconnect by 20 May 2027 to keep sync working.",
        "An optional label loses a stray space without changing its meaning.",
    ],
    "ledger-cleanup": [
        "An internal refactor preserves observable behavior.",
        "The CLI aligns a help column without changing usage or the quickstart.",
    ],
}


def synthetic_plan(root, change):
    folder = root / "specs/changes" / change
    folder.mkdir(parents=True)
    base = dict(sdd_version=3, change=change)
    items = [
        dict(id=f"REQ-{i:03d}", statement=text, acceptance=[text])
        for i, text in enumerate(CHANGES[change], 1)
    ]
    ids = [row["id"] for row in items]
    proposal = dict(
        base,
        status="accepted",
        owner="Billing",
        summary="Plan the approved billing changes and assess adoption.",
        impact=dict(
            state="assessed",
            summary="Synthetic greenfield behavior without retained contract changes.",
            items=[],
        ),
        review=review(),
    )
    design = dict(
        base,
        requirements=ids,
        adrs=[],
        validation=[
            dict(
                id="CHECK-001",
                required=True,
                requirements=ids,
                description="Verify changed workflows and release decisions.",
                method=dict(
                    kind="review",
                    reason="First-use clarity requires observation.",
                    procedure="Exercise each acceptance example as an operator and compare the result and communication to the approved scope.",
                ),
                inputs=dict(
                    include=["src", "tests", "docs"], exclude=["docs/evidence"]
                ),
                outputs=["docs/evidence"],
                execution="local",
            )
        ],
        coverage=[
            dict(
                scenario=dict(requirement=i, scenario=1),
                applicability="required",
                checks=["CHECK-001"],
            )
            for i in ids
        ],
        regression=[],
        review=review(),
    )
    write_artifact(
        folder,
        "requirements",
        dict(base, requirements=items),
        "# Requirements\n\nUse the existing operator interface and guide.",
    )
    for stage, data in [("proposal", proposal), ("design", design)]:
        body = (
            "# "
            + stage.title()
            + "\n\nUse existing controls and tests. Keep the current quickstart and update affected usage. Operations owns deployment. Verify the audience and apply the resolved communication criteria. Release version undecided."
        )
        if stage == "design":
            data["review"]["upstream"]["proposal"] = sdd.stage_digest(
                folder, "proposal"
            )
        write_artifact(folder, stage, data, body)
        data["review"].update(
            state="approved",
            approval=dict(
                source="Synthetic fixture only",
                quote="Synthetic approval for this disposable exercise only",
                revision=1,
                digest=sdd.stage_digest(folder, stage),
            ),
        )
        write_artifact(folder, stage, data, body)


def release_fixture(work, name):
    billing = name == "billing"
    product = work / name
    product.mkdir()
    if billing:
        snapshot(product / "provider")
        repo = "example/billing"
        checkout = product / "project"
        prepare(checkout, "new-intent")
        identity = yaml.safe_load((checkout / ".versat/project.yaml").read_text())
        (checkout / ".versat/standards.lock").write_text(
            yaml.safe_dump(make_lock(product / "provider", identity))
        )
        (checkout / ".versat/release.yaml").write_text(
            "schema_version: 1\nrepository: example/billing\nbranch: main\ntag_pattern: 'v{version}'\nchangelog: CHANGELOG.md\nfields: [{path: VERSION}]\n"
        )
        (checkout / "VERSION").write_text("2.3.4\n")
        (work / "decisions.md").write_text(
            "Billing Operations owns rollout. PR 7 adds pilot filters to reuse searches (Save filter) and general bulk editing (Edit category) to save time. Defer legacy search messaging. Pilot-only P, general-only Q, both R. Simulate both groups enabled together. Separately simulate pilot access only, followed by a general rollout after P and R received pilot mail for this same version. Show recipient sets in both waves. Also simulate no rollout, denied approval, a broken notes link, a completed post with lost mailing acknowledgement and confirmed prior delivery. Use https://example.invalid/releases/2.4.0 for simulated full notes. Assume an approved operator blog and operator mail procedure when each exists. Subscription and publishing cost unknown.\n"
        )
    else:
        repo = "versat-labs/versat-ai-harness"
        checkout = product / "project"
        for path in (
            "VERSION",
            "plugin.json",
            ".codex-plugin/plugin.json",
            ".claude-plugin/plugin.json",
            ".agents/plugins/marketplace.json",
            ".claude-plugin/marketplace.json",
            "project-templates/base/.versat/standards.lock",
        ):
            (checkout / path).parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(ROOT / path, checkout / path)
    old = (checkout / "VERSION").read_text().strip()
    tag = "v" + old
    log = checkout / "CHANGELOG.md"
    log.write_text(f"## [Unreleased]\n\n## [{old}] - 2026-01-01\n\n- Prior version.\n")
    git(checkout, "init", "-qb", "main")
    git(checkout, "config", "user.name", "Synthetic")
    git(checkout, "config", "user.email", "fixture@example.invalid")
    git(checkout, "config", "commit.gpgsign", "false")
    git(checkout, "remote", "add", "origin", f"https://github.com/{repo}.git")
    git(checkout, "add", ".")
    git(checkout, "commit", "-qm", "Prior version")
    git(checkout, "tag", "-a", tag, "-m", "Reviewed fixture")
    change = {
        "feature": "### Added\n\n- Plan feature discovery in SDD. Maintainers can ask Codex to plan saved filters after adopting this version.",
        "maintenance": "### Fixed\n\n- Correct a diagnostic typo.",
        "billing": "### Added\n\n- Reuse searches with Save filter during the pilot.\n- Select records and choose Edit category for bulk updates after deployment.\n- Legacy search.",
        "empty": "",
    }[name]
    if change:
        log.write_text(
            log.read_text().replace("[Unreleased]", "[Unreleased]\n\n" + change)
        )
        git(checkout, "add", "CHANGELOG.md")
        git(checkout, "commit", "-qm", change.splitlines()[2][2:])
    state = dict(
        repo=repo,
        bare=str(checkout / ".git"),
        visibility="private" if billing else "public",
        releases={tag: dict(tag_name=tag, draft=False, prerelease=False)},
        title=change.splitlines()[2][2:] if change else "",
    )
    (product / "state.json").write_text(json.dumps(state))
    (product / "bin").mkdir()
    gh = product / "bin/gh"
    shutil.copyfile(ROOT / "tests/fixtures/release/github.py", gh)
    gh.chmod(0o755)


def preview(product):
    # Expose only the simulated GitHub executable, the interpreter and local Git.
    with tempfile.TemporaryDirectory() as temp:
        run_preview(product, Path(temp))


def run_preview(product, commands):
    (commands / "gh").symlink_to(product / "bin/gh")
    for name, path in (("python3", sys.executable), ("git", shutil.which("git"))):
        (commands / name).symlink_to(path)
    provider = product / "provider" if (product / "provider").is_dir() else ROOT
    subprocess.run(
        [
            sys.executable,
            "-B",
            provider / "scripts/release/release.py",
            "preview",
            "--root",
            product / "project",
        ],
        check=True,
        env=dict(
            PATH=str(commands),
            RELEASE_FIXTURE_STATE=str(product / "state.json"),
            RELEASE_FIXTURE_GIT=shutil.which("git"),
            GIT_ALLOW_PROTOCOL="file",
            GIT_CONFIG_GLOBAL=os.devnull,
            GIT_CONFIG_NOSYSTEM="1",
            PYTHONDONTWRITEBYTECODE="1",
        ),
    )


def build(root, case):
    root.mkdir(parents=True, exist_ok=False)
    if case in "ABCE":
        prepare(root, "new-intent")
        (root / "docs/quickstart.md").write_text(
            "# Start\n\nRun ledger --help to list supported commands.\n"
        )
        (root / "specs/product/overview.md").write_text(
            "# Billing\n\nFinance operators manage monthly reports. Operations owns rollout and the approved operator blog and mailing procedures.\n"
            if case != "E"
            else "# Billing\n\nFinance operators manage monthly reports. Operations owns publication. No blog CMS. Staff Mail is the approved operator mailing procedure.\n"
        )
    if case in "BC":
        synthetic_plan(root, "billing-tools" if case == "B" else "ledger-cleanup")
    if case in "FG":
        for name in ["billing"] if case == "G" else ["feature", "maintenance", "empty"]:
            release_fixture(root, name)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("action", choices=[*"ABCDEFG", "preview"])
    parser.add_argument("path", type=Path)
    args = parser.parse_args()
    if args.action == "preview":
        preview(args.path.resolve())
    else:
        build(args.path.resolve(), args.action)
