#!/usr/bin/env python3
"""Synthetic GitHub CLI with real disposable Git objects and no network."""

import json
import os
from pathlib import Path
import subprocess
import sys
from urllib.parse import unquote

args = sys.argv[1:]
state_path = Path(os.environ["RELEASE_FIXTURE_STATE"])
s = json.loads(state_path.read_text())
repo = s["repo"]
base_url = "https://github.com/" + repo


def git(*args):
    return subprocess.check_output(
        [os.environ["RELEASE_FIXTURE_GIT"], "--git-dir", s["bare"], *args],
        text=True,
        stderr=subprocess.DEVNULL,
    ).strip()


def missing():
    sys.exit("gh: Not Found (HTTP 404)")


def pull():
    return dict(
        number=42,
        html_url=base_url + "/pull/42",
        state="closed" if s.get("merge") else "open",
        merged=bool(s.get("merge")),
        merged_at="2026-12-08T13:00:00Z" if s.get("merge") else None,
        mergeable=True,
        merge_commit_sha=s.get("merge"),
        base=dict(ref="main", sha=git("rev-parse", "main"), repo=dict(full_name=repo)),
        head=dict(
            ref="release/main",
            sha=git("rev-parse", "refs/heads/release/main"),
            repo=dict(full_name=repo),
        ),
        user=dict(login="author"),
    )


def api(path):
    if path == "":
        return dict(
            full_name=repo, visibility=s["visibility"], permissions={"push": True}
        )
    if path.startswith("/git/ref/"):
        ref = "refs/" + unquote(path.removeprefix("/git/ref/"))
        try:
            sha = git("rev-parse", "--verify", ref)
        except subprocess.CalledProcessError:
            missing()
        return dict(ref=ref, object=dict(sha=sha, type=git("cat-file", "-t", sha)))
    if path.startswith("/git/tags/"):
        lines = git("cat-file", "-p", path.split("/")[-1]).splitlines()
        return dict(tag=lines[2][4:], object=dict(type="commit", sha=lines[0][7:]))
    if path.startswith("/releases?"):
        return list(s["releases"].values())
    if path.startswith("/releases/tags/"):
        tag = unquote(path.removeprefix("/releases/tags/"))
        if tag not in s["releases"]:
            missing()
        return s["releases"][tag]
    if path.startswith("/pulls?"):
        return [pull()] if s.get("pr") and not s.get("merge") else []
    if path == "/pulls/42":
        return pull()
    if path.startswith("/commits/"):
        return [
            dict(
                number=7,
                merged_at="2026-01-01",
                base=dict(ref="main", repo=dict(full_name=repo)),
                title=s.get("title", "Export receipts"),
                html_url=base_url + "/pull/7",
            )
        ]
    if path == "/pulls/42/reviews":
        return [
            dict(
                state="APPROVED",
                submitted_at="2026-12-08T12:00:00Z",
                commit_id=s.get("approved"),
                user=dict(login="reviewer", type="User"),
                body=s.get("review_body", ""),
            )
        ]
    if path == "/collaborators/reviewer/permission":
        return dict(permission="write")
    if path == "/rules/branches/main":
        return []
    if path == "/branches/main":
        return dict(
            protection=dict(required_status_checks=dict(contexts=["independent"]))
        )
    sys.exit("Unexpected fixture API operation " + path)


if args[0] == "api":
    endpoint = args[-1]
    prefix = "repos/" + repo
    assert endpoint == prefix or endpoint.startswith(prefix + "/")
    response = api(endpoint[len(prefix) :])
    if "--paginate" in args:
        response = [response]
elif args[:2] == ["pr", "create"]:
    assert args[args.index("--repo") + 1] == "github.com/" + repo
    s["pr"] = True
    s["pr_body"] = Path(args[args.index("--body-file") + 1]).read_text()
    response = pull()["html_url"]
elif args[:2] == ["pr", "checks"]:
    response = [dict(name="independent", bucket=s.get("check", "pass"))]
elif args[:2] == ["release", "create"]:
    if s.get("deny_release"):
        sys.exit("Denied by fixture")
    assert "--verify-tag" in args
    tag = args[2]
    assert git("cat-file", "-t", "refs/tags/" + tag) == "tag"
    s["releases"][tag] = dict(
        tag_name=tag,
        draft=False,
        prerelease=False,
        body=Path(args[args.index("--notes-file") + 1]).read_text(),
        html_url=base_url + "/releases/tag/" + tag,
    )
    response = s["releases"][tag]["html_url"]
else:
    sys.exit("Unexpected fixture command")
if args[:2] in (["release", "create"], ["pr", "create"]):
    state_path.write_text(json.dumps(s))
    if s.get("create_race") and args[:2] == ["pr", "create"]:
        sys.exit("Existing candidate")
print(json.dumps(response))
