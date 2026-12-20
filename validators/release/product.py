"""Pure release transformations over blobs from an explicit Git base."""

from dataclasses import dataclass
from datetime import date
import hashlib
import json
import os
from pathlib import Path, PurePosixPath
import re
import subprocess
import sys

import yaml

HARNESS = "versat-labs/versat-ai-harness"
CONFIG = ".versat/release.yaml"
SEMVER = r"(?:0|[1-9][0-9]*)\.(?:0|[1-9][0-9]*)\.(?:0|[1-9][0-9]*)"
LEGACY = "### Release preparation\n\n- The Codex and Claude catalogs target v0.6.0. Installation from these catalogs requires the annotated release tag on the reviewed merge commit."


def git(root, *args):
    result = subprocess.run(["git", "-C", root, *args], capture_output=True, timeout=60)
    if result.returncode:
        raise ValueError(f"Git {args[0]} failed in the selected repository")
    return result.stdout


def commit(root, rev):
    return (
        git(root, "rev-parse", "--verify", "--end-of-options", rev + "^{commit}")
        .decode()
        .strip()
    )


def slug(root):
    url = git(root, "remote", "get-url", "origin").decode().strip().removesuffix(".git")
    match = re.fullmatch(
        r"(?:https://github\.com/|git@github\.com:|ssh://git@github\.com/)([\w.-]+/[\w.-]+)",
        url,
        re.ASCII,
    )
    if not match:
        raise ValueError(
            "Configure origin with a credential-free github.com repository URL"
        )
    return match[1].lower()


def version(text):
    if not isinstance(text, str) or not re.fullmatch(SEMVER, text):
        raise ValueError("Expected a stable X.Y.Z product version")
    return tuple(map(int, text.split(".")))


def blob(root, rev, path):
    entry = git(root, "ls-tree", "-z", rev, "--", path)
    if (
        not entry.startswith((b"100644 blob ", b"100755 blob "))
        or entry.split(b"\t", 1)[1] != path.encode() + b"\0"
    ):
        raise ValueError(f"Expected a regular tracked file at {path}")
    return git(root, "show", f"{rev}:{path}").decode("utf-8")


class UniqueLoader(yaml.SafeLoader):
    def construct_mapping(self, node, deep=False):
        result = super().construct_mapping(node, deep=deep)
        if len(result) != len(node.value):
            raise ValueError("Duplicate YAML key")
        return result


def load_yaml(text):
    try:
        return yaml.load(text, Loader=UniqueLoader)
    except yaml.YAMLError as exc:
        raise ValueError("Invalid YAML in release inputs") from exc


def safe_name(path):
    if not isinstance(path, str) or not re.fullmatch(
        r"[A-Za-z0-9_.-]+(?:/[A-Za-z0-9_.-]+)*", path
    ):
        raise ValueError("Invalid repository-relative release path")
    parts = PurePosixPath(path).parts
    if (
        path != str(PurePosixPath(path))
        or any(p.startswith(".") for p in parts)
        or parts[-1] in {"plugin.json", "standards.lock", "AGENTS.md", "CLAUDE.md"}
        or parts[0]
        in {
            "standards",
            "specs",
            "skills",
            "validators",
            "scripts",
            "project-templates",
            "sdd",
            "schemas",
        }
    ):
        raise ValueError(f"Reserved or ambiguous release path: {path}")
    return path


@dataclass
class Product:
    repo: str
    branch: str
    pattern: str
    changelog: str
    fields: list
    visibility: str

    def tag(self, v):
        return self.pattern.replace("{version}", v)


def contract(root, base, repo):
    if repo == HARNESS:
        fields = [
            ("VERSION", (), ""),
            ("plugin.json", ("version",), ""),
            (".codex-plugin/plugin.json", ("version",), ""),
            (".claude-plugin/plugin.json", ("version",), ""),
            (
                "project-templates/base/.versat/standards.lock",
                ("harness", "version"),
                "",
            ),
        ]
        for path in (
            ".agents/plugins/marketplace.json",
            ".claude-plugin/marketplace.json",
        ):
            catalog = json.loads(blob(root, base, path))
            matches = [
                i
                for i, x in enumerate(catalog["plugins"])
                if x["name"] == "versat-ai-harness"
            ]
            if len(matches) != 1:
                raise ValueError("Expected one Harness entry in each catalog")
            fields.append((path, ("plugins", matches[0], "source", "ref"), "v"))
        return Product(repo, "main", "v{version}", "CHANGELOG.md", fields, "public")
    cfg = load_yaml(blob(root, base, CONFIG))
    keys = {
        "schema_version",
        "repository",
        "branch",
        "tag_pattern",
        "changelog",
        "fields",
    }
    if (
        not isinstance(cfg, dict)
        or set(cfg) != keys
        or type(cfg["schema_version"]) is not int
        or cfg["schema_version"] != 1
        or cfg["repository"] != repo
    ):
        raise ValueError("Review .versat/release.yaml for this repository")
    branch = cfg["branch"]
    pattern = cfg["tag_pattern"]
    if (
        not isinstance(branch, str)
        or branch.startswith("-")
        or not isinstance(pattern, str)
        or pattern.startswith("-")
        or not re.fullmatch(r"[A-Za-z0-9._/-]*\{version\}[A-Za-z0-9._/-]*", pattern)
    ):
        raise ValueError("Invalid release branch or tag pattern")
    git(root, "check-ref-format", "refs/heads/" + branch)
    git(root, "check-ref-format", "refs/tags/" + pattern.replace("{version}", "1.2.3"))
    log = safe_name(cfg["changelog"])
    if not log.endswith(".md"):
        raise ValueError("Select a Markdown changelog")
    fields = []
    if not isinstance(cfg["fields"], list) or not cfg["fields"]:
        raise ValueError("Declare the primary product version field")
    for item in cfg["fields"]:
        if not isinstance(item, dict) or set(item) not in ({"path"}, {"path", "keys"}):
            raise ValueError("Expected path and optional JSON keys")
        path = safe_name(item["path"])
        keys = item.get("keys", [])
        if not isinstance(keys, list) or not all(isinstance(k, str) for k in keys):
            raise ValueError("Expected an array of JSON property names")
        if (
            path == log
            or bool(keys) != path.endswith(".json")
            or (keys and keys[-1] != "version")
            or (path, tuple(keys), "") in fields
        ):
            raise ValueError("Conflicting or unsupported product version field")
        fields.append((path, tuple(keys), ""))
    visibility = load_yaml(blob(root, base, ".versat/project.yaml"))["project"][
        "visibility"
    ]
    if visibility not in {"private", "public"}:
        raise ValueError("Adopt a supported project visibility")
    return Product(repo, branch, pattern, log, fields, visibility)


def unique(pairs):
    result = dict(pairs)
    if len(result) != len(pairs):
        raise ValueError("Duplicate JSON property")
    return result


def scalar(text, path, keys):
    if not keys:
        match = re.fullmatch(r"([^\r\n]+)(?:\r?\n)?", text)
        if not match:
            raise ValueError("Expected a one-line product version")
        return match[1], 0, len(match[1])
    if path.endswith(".json"):
        value = json.loads(text, object_pairs_hook=unique)
        for key in keys:
            value = value[key]
    else:
        value = load_yaml(text)
        for key in keys:
            value = value[key]
    node = yaml.compose(text, Loader=yaml.BaseLoader)
    for key in keys:
        if isinstance(node, yaml.SequenceNode) and isinstance(key, int):
            node = node.value[key]
        elif isinstance(node, yaml.MappingNode):
            matches = [v for k, v in node.value if k.value == key]
            if len(matches) != 1:
                raise ValueError(f"Ambiguous or missing version in {path}")
            node = matches[0]
        else:
            raise ValueError(f"Unsupported version path in {path}")
    start, end = node.start_mark.index, node.end_mark.index
    raw = text[start:end]
    if raw[:1] in ('"', "'") and raw[-1:] == raw[:1]:
        start += 1
        end -= 1
    if text[start:end] != value:
        raise ValueError(f"Expected literal version string in {path}")
    return value, start, end


def current(root, base, product):
    path, keys, _ = product.fields[0]
    old = scalar(blob(root, base, path), path, keys)[0]
    version(old)
    return old


def release_notes(text: str, number: str, day: str) -> str:
    """Read exactly one dated section using the same heading boundary as rollover."""
    version(number)
    title = f"## [{number}]"
    text = text.replace("\r\n", "\n")
    headings = list(re.finditer(r"^## .*$", text, re.M))
    matches = [i for i, heading in enumerate(headings) if heading[0].startswith(title)]
    if len(matches) != 1:
        raise ValueError("Expected exactly one section for the requested version")
    i = matches[0]
    if headings[i][0] != f"{title} - {date.fromisoformat(day).isoformat()}":
        raise ValueError("Version heading differs from approved release date")
    end = headings[i + 1].start() if i + 1 < len(headings) else None
    body = text[headings[i].end() : end].strip()
    if not body:
        raise ValueError("Empty release notes")
    return body


def sections(text):
    headings = list(re.finditer(r"^## (.+?)\r?$", text, re.M))
    indexes = [i for i, h in enumerate(headings) if h[1] == "[Unreleased]"]
    if indexes != [0]:
        raise ValueError("Expected exactly one leading Unreleased section")
    first = headings[0]
    end = headings[1].start() if len(headings) > 1 else len(text)
    return text[: first.start()], text[first.end() : end].strip(), text[end:]


def pending(root, base, product, old):
    text = blob(root, base, product.changelog)
    prefix, notes, history = sections(text)
    nl = "\r\n" if "\r\n" in text else "\n"
    legacy = LEGACY.replace("\n", nl)
    if (
        product.repo == HARNESS
        and old == "0.6.0"
        and (notes == legacy or notes.endswith(nl * 2 + legacy))
    ):
        notes = notes[: -len(legacy)].rstrip()
    return prefix, notes, history, nl


def render(root, base, product, new, day):
    old = current(root, base, product)
    if version(new) <= version(old) or date.fromisoformat(day).isoformat() != day:
        raise ValueError("Release version must increase and date must be ISO-formatted")
    original = {}
    for path, keys, prefix in product.fields:
        text = original.get(path)
        if text is None:
            text = blob(root, base, path)
        observed, start, end = scalar(text, path, keys)
        if observed != prefix + old:
            raise ValueError(f"Inconsistent base version in {path}")
        original[path] = text[:start] + prefix + new + text[end:]
    pre, notes, history, nl = pending(root, base, product, old)
    if not re.search(r"^[-*+]\s+\S", notes, re.M) or re.search(
        r"^## \[" + re.escape(new) + r"\]", history, re.M
    ):
        raise ValueError("Missing substantive notes or version already recorded")
    original[product.changelog] = (
        pre
        + "## [Unreleased]"
        + nl * 2
        + f"## [{new}] - {day}"
        + nl * 2
        + notes
        + nl
        + (nl + history if history else "")
    )
    return {path: text.encode() for path, text in original.items()}


def classify(root, base, head="HEAD", repo=None):
    base = commit(root, base)
    head = commit(root, head)
    product = contract(root, base, repo or slug(root))
    new = current(root, head, product)
    text = blob(root, head, product.changelog)
    _, unreleased, history = sections(text)
    match = re.match(
        r"## \[" + re.escape(new) + r"\] - (\d{4}-\d{2}-\d{2})\r?(?:\n|$)", history
    )
    if unreleased or not match:
        raise ValueError("Candidate changelog is not an exact release rollover")
    outputs = render(root, base, product, new, match[1])
    names = set(
        git(
            root,
            "diff",
            "--ignore-submodules=none",
            "--no-renames",
            "--name-only",
            "-z",
            base,
            head,
        )
        .decode()
        .split("\0")[:-1]
    )
    if names != set(outputs):
        raise ValueError("Candidate paths differ from generated release")
    for path, data in outputs.items():
        oldmode = git(root, "ls-tree", base, "--", path).split()[0]
        if (
            git(root, "ls-tree", head, "--", path).split()[0] != oldmode
            or blob(root, head, path).encode() != data
        ):
            raise ValueError(f"Candidate differs from generated release at {path}")
    return {
        "version": new,
        "date": match[1],
        "base": base,
        "tree": git(root, "rev-parse", head + "^{tree}").decode().strip(),
        "contract_digest": hashlib.sha256(repr(product).encode()).hexdigest(),
        "tag": product.tag(new),
    }


def qualifies(root, base):
    try:
        if git(root, "status", "--porcelain", "--untracked-files=all").strip():
            return False
        base = commit(root, base)
        parents = git(root, "show", "-s", "--format=%P", "HEAD").decode().split()
        if not parents or parents[0] != base or len(parents) > 2:
            return False
        if len(parents) == 2 and (
            git(root, "show", "-s", "--format=%P", parents[1]).decode().strip() != base
            or git(root, "rev-parse", parents[1] + "^{tree}")
            != git(root, "rev-parse", "HEAD^{tree}")
        ):
            return False
        repo = slug(root)
        product = contract(root, base, repo)
        event_path = os.environ.get("GITHUB_EVENT_PATH")
        if event_path and os.environ.get("GITHUB_ACTIONS") == "true":
            payload = json.loads(Path(event_path).read_text())
            if os.environ.get("GITHUB_EVENT_NAME") == "pull_request":
                pull = payload["pull_request"]
                if (
                    pull["base"]["ref"] != product.branch
                    or pull["base"]["sha"] != base
                    or pull["head"]["ref"] != "release/" + product.branch
                    or pull["head"]["repo"]["full_name"].lower() != repo
                    or parents != [base, pull["head"]["sha"]]
                ):
                    return False
            elif payload["ref"] == "refs/heads/" + product.branch and (
                payload["before"] != base or payload["after"] != commit(root, "HEAD")
            ):
                return False
        classify(root, base, repo=repo)
        return True
    except (
        ValueError,
        KeyError,
        IndexError,
        TypeError,
        OSError,
        subprocess.SubprocessError,
    ):
        return False


if __name__ == "__main__":
    sys.exit(0 if qualifies(Path(sys.argv[1]), sys.argv[2]) else 1)
