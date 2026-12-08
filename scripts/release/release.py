#!/usr/bin/env python3
"""Prepare and publish reviewed releases of the selected GitHub product."""

import argparse
from contextlib import contextmanager
from datetime import datetime, timezone
import difflib
import json
from pathlib import Path
import re
import shutil
import subprocess
import sys
import tempfile
from urllib.parse import quote, urlencode

sys.dont_write_bytecode = True
PACKAGE = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(PACKAGE / "validators/release"))
from product import (  # noqa: E402
    HARNESS,
    blob,
    classify,
    commit,
    contract,
    current,
    git,
    pending,
    render,
    slug,
    version,
)


def gh(*args, optional=False):
    result = subprocess.run(["gh", *args], capture_output=True, text=True, timeout=90)
    if result.returncode:
        if optional and "(HTTP 404)" in result.stderr:
            return None
        raise ValueError(
            f"GitHub {args[0]} failed. Verify repository access, required checks and the selected ref."
        )
    return result.stdout


class GitHub:
    def __init__(self, root):
        self.repo = slug(root)
        self.prefix = "repos/" + self.repo

    def api(self, path="", optional=False):
        data = gh(
            "api", "--hostname", "github.com", self.prefix + path, optional=optional
        )
        return json.loads(data) if data is not None else None

    def pages(self, path):
        pages = json.loads(
            gh(
                "api",
                "--hostname",
                "github.com",
                "--paginate",
                "--slurp",
                self.prefix + path,
            )
        )
        return [item for page in pages for item in page]

    def ref(self, kind, name, optional=False):
        row = self.api("/git/ref/" + kind + "/" + quote(name, safe="/"), optional)
        if row is None:
            return None
        if row["ref"] != "refs/" + kind + "/" + name:
            raise ValueError("Unexpected remote Git ref")
        return row["object"]

    def release(self, tag):
        return self.api("/releases/tags/" + quote(tag, safe=""), optional=True)


def release_branch(product):
    return "release/" + product.branch


def resolve(root, hub):
    local = contract(root, "HEAD", hub.repo)
    info = hub.api()
    if info["full_name"].lower() != hub.repo or info["visibility"] != local.visibility:
        raise ValueError(
            "Remote identity or visibility differs from the product contract"
        )
    base = commit(root, hub.ref("heads", local.branch)["sha"])
    product = contract(root, base, hub.repo)
    if product != local:
        raise ValueError(
            "Check out the reviewed release contract from the target branch"
        )
    if hub.repo != HARNESS:
        sys.path.insert(0, str(PACKAGE / "scripts/testing"))
        from provider import verify

        verify(root)
        if blob(root, "HEAD", ".versat/standards.lock") != blob(
            root, base, ".versat/standards.lock"
        ):
            raise ValueError("Provider lock differs from target branch")
    return product, base


def open_pull(hub, product):
    query = urlencode(
        dict(
            state="open",
            base=product.branch,
            head=hub.repo.split("/")[0] + ":" + release_branch(product),
        )
    )
    rows = hub.pages("/pulls?" + query)
    if len(rows) > 1:
        raise ValueError("Multiple open release candidates")
    return rows[0] if rows else None


def tag_target(hub, tag, annotated=False):
    obj = hub.ref("tags", tag, optional=True)
    if obj is None:
        return None
    if obj["type"] == "tag":
        data = hub.api("/git/tags/" + obj["sha"])
        if data["tag"] != tag:
            raise ValueError("Unexpected annotated tag name")
        obj = data["object"]
    elif annotated:
        raise ValueError("Existing tag is lightweight")
    if obj["type"] != "commit":
        raise ValueError("Tag must reference a commit")
    return obj["sha"]


def recommendation(old, notes, subjects):
    major, minor, patch = version(old)
    context = notes + "\n" + "\n".join(subjects)
    if re.search(
        r"breaking[ -]change|\b\w+(?:\([^)]*\))?!:|^### Removed", context, re.I | re.M
    ):
        return (
            f"{major + 1}.0.0" if major else None,
            "Breaking compatibility requires a maintainer decision",
        )
    if re.search(r"^### Added\s*$", notes, re.I | re.M):
        return f"{major}.{minor + 1}.0", "Reviewed notes add functionality"
    if re.search(r"^### (Fixed|Security)\s*$", notes, re.I | re.M) and not re.search(
        r"^### (Changed|Deprecated)", notes, re.I | re.M
    ):
        return (
            f"{major}.{minor}.{patch + 1}",
            "Reviewed notes describe compatible corrections",
        )
    return None, "Choose an explicit version after reviewing compatibility"


def plan(root, hub, requested=None):
    p, base = resolve(root, hub)
    if requested is not None:
        version(requested)
    old = current(root, base, p)
    prior = p.tag(old)
    release = hub.release(prior)
    start = tag_target(hub, prior)
    if (
        not start
        or not release
        or release["draft"]
        or release["prerelease"]
        or release["tag_name"] != prior
    ):
        raise ValueError("Select an existing published stable product baseline")
    git(root, "merge-base", "--is-ancestor", start, base)
    if current(root, start, p) != old:
        raise ValueError("Previous release differs from the tracked version")
    history = (
        git(root, "rev-list", "--reverse", "--first-parent", start + ".." + base)
        .decode()
        .splitlines()
    )
    pulls = {}
    subjects = []
    for sha in history:
        subjects.append(git(root, "show", "-s", "--format=%B", sha).decode().strip())
        for row in hub.pages("/commits/" + sha + "/pulls"):
            if (
                row["merged_at"]
                and row["base"]["ref"] == p.branch
                and row["base"]["repo"]["full_name"].lower() == p.repo
            ):
                pulls[row["number"]] = dict(
                    number=row["number"], title=row["title"], url=row["html_url"]
                )
    active = open_pull(hub, p)
    _, notes, _, _ = pending(root, base, p, old)
    proposed, reason = recommendation(old, notes, subjects)
    result = dict(
        repository=p.repo,
        branch=p.branch,
        visibility=p.visibility,
        base=base,
        previous=prior,
        open_pr=active["html_url"] if active else None,
        commits=subjects,
        pulls=list(pulls.values()),
        notes=notes,
        recommendation=proposed,
        reason=reason,
    )
    if not history:
        return p, dict(result, status="nothing-to-release"), {}
    if not notes:
        raise ValueError(
            "Merged work lacks substantive Unreleased notes. Review the changelog before preparing."
        )
    new = requested or proposed
    if new is None:
        return p, dict(result, status="choose-version"), {}
    if hub.ref("tags", p.tag(new), optional=True) or hub.release(p.tag(new)):
        raise ValueError("Requested release version already exists")
    day = datetime.now(timezone.utc).date().isoformat()
    existing = hub.ref("heads", release_branch(p), optional=True)
    previous_branch = None
    if existing and not active:
        # Some repositories retain merged branches, including after squash merges.
        merged = hub.pages("/commits/" + start + "/pulls")
        previous_branch = next(
            (
                existing["sha"]
                for row in merged
                if row.get("merged_at")
                and row.get("merge_commit_sha") == start
                and row["base"]["ref"] == p.branch
                and row["base"]["repo"]["full_name"].lower() == p.repo
                and row["head"]["repo"]["full_name"].lower() == p.repo
                and row["head"]["ref"] == release_branch(p)
                and row["head"]["sha"] == existing["sha"]
            ),
            None,
        )
    if existing and not previous_branch:
        with checkout(root, base) as scratch:
            git(
                scratch,
                "fetch",
                "--no-tags",
                "https://github.com/" + p.repo + ".git",
                "refs/heads/" + release_branch(p),
            )
            if commit(scratch, "FETCH_HEAD") != existing["sha"]:
                raise ValueError("Release branch advanced. Preview again.")
            candidate = classify(scratch, base, "FETCH_HEAD", p.repo)
            parent = commit(scratch, "FETCH_HEAD^")
        if candidate["version"] != new or parent != base:
            raise ValueError(
                "Existing release branch conflicts. Review its base and version."
            )
        day = candidate["date"]
    files = render(root, base, p, new, day)
    diff = "".join(
        line
        for path, data in files.items()
        for line in difflib.unified_diff(
            blob(root, base, path).splitlines(True),
            data.decode().splitlines(True),
            fromfile="a/" + path,
            tofile="b/" + path,
        )
    )
    return (
        p,
        dict(
            result,
            status="ready",
            version=new,
            date=day,
            diff=diff,
            previous_branch=previous_branch,
        ),
        files,
    )


@contextmanager
def checkout(root, revision):
    with tempfile.TemporaryDirectory(prefix="product-release-") as directory:
        work = Path(directory) / "checkout"
        git(
            root,
            "clone",
            "--quiet",
            "--no-local",
            "--no-checkout",
            str(root),
            str(work),
        )
        git(work, "checkout", "--quiet", "--detach", revision)
        yield work


def private_preflight(root, work, product, head):
    # Keep both successful and failed attempts after the isolated checkout closes.
    sys.path.insert(0, str(PACKAGE / "scripts/testing"))
    from common import contract as testing

    output = ".versat/validation-runs"
    directory = testing.safe_path(root, output)
    git(root, "check-ignore", "--", output + "/probe")
    if git(root, "ls-files", "--", output):
        raise ValueError("Private evidence storage must be untracked")
    directory.mkdir(exist_ok=True, parents=True, mode=0o700)
    saved = Path(tempfile.mkdtemp(prefix="release-", dir=directory))
    git(work, "checkout", "--quiet", "--detach", head)
    git(
        work,
        "remote",
        "set-url",
        "origin",
        "https://github.com/" + product.repo + ".git",
    )
    try:
        result = subprocess.run(
            [
                sys.executable,
                "-B",
                PACKAGE / "scripts/testing/pre_pr.py",
                "--root",
                work,
                "--release",
                "--target",
                "origin/" + product.branch,
            ],
            capture_output=True,
            text=True,
        )
    finally:
        attempts = (work / output).resolve()
        if attempts.is_dir():
            shutil.copytree(attempts, saved, dirs_exist_ok=True, symlinks=True)
    if result.returncode:
        (saved / "preflight.stderr").write_text(result.stderr)
        raise ValueError(
            f"Private pre-PR validation failed. Inspect the reference environment and local attempt at {saved}"
        )
    data = json.loads(result.stdout)
    relative = Path(data["report"]).relative_to(attempts)
    return dict(candidate_report=str(saved / relative), report_sha256=data["sha256"])


def prepare(root, hub, requested):
    p, preview, files = plan(root, hub, requested)
    if not files:
        return preview
    branch = release_branch(p)
    base = preview["base"]
    remote = "https://github.com/" + p.repo + ".git"
    with checkout(root, base) as work:
        for path, data in files.items():
            (work / path).write_bytes(data)
        git(work, "add", "--", *files)
        git(work, "commit", "-qm", "chore: prepare " + p.tag(requested))
        classify(work, base, "HEAD", p.repo)
        if hub.ref("heads", p.branch)["sha"] != base:
            raise ValueError("Release base advanced. Refresh and preview again.")
        observed = hub.ref("heads", branch, optional=True)
        previous = preview["previous_branch"]
        if not observed or (previous and observed["sha"] == previous):
            try:
                git(
                    work,
                    "push",
                    "--force-with-lease=refs/heads/" + branch + ":" + (previous or ""),
                    remote,
                    "HEAD:refs/heads/" + branch,
                )
            except ValueError:
                if not hub.ref("heads", branch, optional=True):
                    raise
        git(work, "fetch", "--no-tags", remote, "refs/heads/" + branch)
        if commit(work, "FETCH_HEAD^") != base or git(
            work, "rev-parse", "FETCH_HEAD^{tree}"
        ) != git(work, "rev-parse", "HEAD^{tree}"):
            raise ValueError("A different release candidate owns the remote branch")
        winner = commit(work, "FETCH_HEAD")
        pull = open_pull(hub, p)
        evidence = {}
        if not pull and p.visibility == "private":
            evidence = private_preflight(root, work, p, winner)
            if (
                hub.ref("heads", p.branch)["sha"] != base
                or hub.ref("heads", branch)["sha"] != winner
            ):
                raise ValueError("Private candidate changed during pre-PR validation")
        if not pull:
            body = work.parent / "notes.md"
            body.write_text(preview["notes"] + "\n")
            try:
                gh(
                    "pr",
                    "create",
                    "--repo",
                    "github.com/" + p.repo,
                    "--base",
                    p.branch,
                    "--head",
                    branch,
                    "--title",
                    "Release " + p.tag(requested),
                    "--body-file",
                    str(body),
                )
            except ValueError:
                if not open_pull(hub, p):
                    raise
            pull = open_pull(hub, p)
        if not pull or pull["head"]["sha"] != winner or pull["base"]["sha"] != base:
            raise ValueError("Release PR changed during preparation")
        return dict(
            repository=p.repo,
            base=base,
            head=winner,
            version=requested,
            pr=pull["html_url"],
            **evidence,
        )


def approved(hub, pr, head, author, merged_at, report_digest=None):
    reviews = {}
    for row in hub.pages(f"/pulls/{pr}/reviews"):
        if row["state"] in {"APPROVED", "CHANGES_REQUESTED", "DISMISSED"}:
            reviews[row["user"]["login"].lower()] = row
    for login, row in reviews.items():
        if row["state"] == "CHANGES_REQUESTED":
            raise ValueError("Unresolved changes requested")
    for login, row in reviews.items():
        if (
            login != author.lower()
            and row["state"] == "APPROVED"
            and datetime.fromisoformat(row["submitted_at"])
            <= datetime.fromisoformat(merged_at)
            and row["commit_id"] == head
            and row["user"]["type"] == "User"
            and (
                report_digest is None
                or re.search(
                    r"^candidate-report-sha256: " + report_digest + r"\s*$",
                    row.get("body") or "",
                    re.M,
                )
            )
        ):
            access = hub.api("/collaborators/" + quote(login, safe="") + "/permission")
            if access["permission"] in {"admin", "write", "maintain"}:
                return
    raise ValueError("Independent approval of the final head is required")


def verify_checks(hub, product, pr):
    branch = quote(product.branch, safe="")
    rules = hub.pages("/rules/branches/" + branch)
    protection = hub.api("/branches/" + branch)
    required = {
        check["context"]
        for rule in rules
        if rule["type"] == "required_status_checks"
        for check in rule["parameters"]["required_status_checks"]
    }
    classic = protection["protection"]["required_status_checks"] or {"contexts": []}
    required.update(classic["contexts"])
    if not required:
        if product.visibility == "private" and not any(
            rule["type"] == "workflows" for rule in rules
        ):
            return
    checks = json.loads(
        gh(
            "pr",
            "checks",
            str(pr),
            "--repo",
            "github.com/" + product.repo,
            "--required",
            "--json",
            "name,bucket",
        )
    )
    if (
        not checks
        or not required.issubset({c["name"] for c in checks})
        or any(c["bucket"] != "pass" for c in checks)
    ):
        raise ValueError(
            "Independent required check evidence is absent or unsuccessful"
        )


def publish(root, hub, pr, report):
    p, tip = resolve(root, hub)
    if not hub.api()["permissions"]["push"]:
        raise ValueError("Publication requires product write access")
    row = hub.api(f"/pulls/{pr}")
    if (
        not row["merged"]
        or row["base"]["ref"] != p.branch
        or row["head"]["ref"] != release_branch(p)
        or any(row[k]["repo"]["full_name"].lower() != p.repo for k in ("base", "head"))
    ):
        raise ValueError("Expected a merged release PR in the selected product")
    head = commit(root, row["head"]["sha"])
    merge = commit(root, row["merge_commit_sha"])
    base = commit(root, merge + "^1")
    git(root, "merge-base", "--is-ancestor", merge, tip)
    if git(root, "show", "-s", "--format=%P", head).decode().strip() != base:
        raise ValueError("Prepared release base differs from final merge base")
    candidate = classify(root, base, head, p.repo)
    if (
        git(root, "rev-parse", merge + "^{tree}").decode().strip() != candidate["tree"]
        or contract(root, base, p.repo) != p
    ):
        raise ValueError("Merged content or contract differs from the reviewed release")
    report_digest = None
    if p.visibility == "private":
        sys.path.insert(0, str(PACKAGE / "validators/testing"))
        import candidate as local

        with checkout(root, head) as work:
            git(
                work,
                "remote",
                "set-url",
                "origin",
                "https://github.com/" + p.repo + ".git",
            )
            expected = local.identity(work, None, p.repo, p.branch, head, base)
            local_report, report_digest = local.read_report(report, with_digest=True)
            local.verify(work, local_report, expected)
    approved(hub, pr, head, row["user"]["login"], row["merged_at"], report_digest)
    verify_checks(hub, p, pr)
    tag = candidate["tag"]
    document = blob(root, merge, p.changelog)
    title = f"## [{candidate['version']}] - {candidate['date']}"
    notes = re.split(r"^## ", document.split(title, 1)[1], maxsplit=1, flags=re.M)[
        0
    ].strip()

    def inspect_release():
        observed = hub.release(tag)
        if observed is None and any(
            r["tag_name"] == tag for r in hub.pages("/releases?per_page=100")
        ):
            raise ValueError(
                "Conflicting or inaccessible release for the requested tag"
            )
        if observed and (
            observed["draft"]
            or observed["prerelease"]
            or observed["tag_name"] != tag
            or observed["body"].replace("\r\n", "\n").strip()
            != notes.replace("\r\n", "\n")
            or not observed["html_url"].startswith(
                "https://github.com/" + p.repo + "/releases/tag/"
            )
        ):
            raise ValueError("Published release conflicts with merged notes or state")
        return observed

    existing = inspect_release()
    target = tag_target(hub, tag, annotated=True)
    if (target and target != merge) or (existing and not target):
        raise ValueError("Conflicting release tag target")
    with checkout(root, merge) as work:
        if not target:
            git(work, "tag", "-a", tag, merge, "-m", "Release " + tag)
            try:
                git(
                    work,
                    "push",
                    "https://github.com/" + p.repo + ".git",
                    "refs/tags/" + tag,
                )
            except ValueError:
                if tag_target(hub, tag, annotated=True) != merge:
                    raise
        if tag_target(hub, tag, annotated=True) != merge:
            raise ValueError("Annotated tag readback failed")
        if not existing:
            path = work.parent / "notes.md"
            path.write_text(notes + "\n")
            try:
                gh(
                    "release",
                    "create",
                    tag,
                    "--repo",
                    "github.com/" + p.repo,
                    "--verify-tag",
                    "--title",
                    tag,
                    "--notes-file",
                    str(path),
                )
            except ValueError:
                if not inspect_release():
                    raise
    release = inspect_release()
    if (
        not release
        or tag_target(hub, tag, annotated=True) != merge
        or hub.api()["visibility"] != p.visibility
    ):
        raise ValueError("Release readback incomplete")
    return dict(
        repository=p.repo,
        visibility=p.visibility,
        tag=tag,
        merge=merge,
        url=release["html_url"],
    )


def feature_context(path):
    if path is None:
        return []
    rows = json.loads(path.read_text())
    fields = {
        "source",
        "audience",
        "benefit",
        "first_action",
        "availability",
        "channel",
        "decision",
    }
    if not isinstance(rows, list):
        raise ValueError("Use a JSON array of feature decisions")
    for row in rows:
        if (
            not isinstance(row, dict)
            or set(row) != fields
            or any(not isinstance(v, str) or not v.strip() for v in row.values())
            or row["decision"] not in {"notes-only", "guidance", "defer", "draft"}
        ):
            raise ValueError("Review each feature decision against the operator guide")
    return rows


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    subs = parser.add_subparsers(dest="command", required=True)
    for cmd in ("preview", "prepare", "publish"):
        sub = subs.add_parser(cmd)
        sub.add_argument("--root", type=Path, required=True)
        if cmd == "preview":
            sub.add_argument("--feature-plan", type=Path)
        if cmd == "publish":
            sub.add_argument("--pr", type=int, required=True)
            sub.add_argument("--candidate-report", type=Path)
        else:
            sub.add_argument("--version", required=cmd == "prepare")
    args = parser.parse_args()
    root = args.root.resolve()
    hub = GitHub(root)
    if args.command == "publish":
        result = publish(root, hub, args.pr, args.candidate_report)
    elif args.command == "prepare":
        result = prepare(root, hub, args.version)
    else:
        _, result, _ = plan(root, hub, args.version)
        result["features"] = feature_context(args.feature_plan)
    print(json.dumps(result, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    try:
        main()
    except (
        ValueError,
        KeyError,
        IndexError,
        TypeError,
        OSError,
        subprocess.SubprocessError,
    ) as exc:
        sys.exit(f"Release stopped: {exc}")
