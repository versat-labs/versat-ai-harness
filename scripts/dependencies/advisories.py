"""Collect only authorized public coordinates, without credentials or redirects."""

import json
import os
from pathlib import Path
import re
import tempfile
import time
from urllib.parse import urlencode
from urllib.request import build_opener, Request, HTTPRedirectHandler

from dependencies.policy import FEED, TTL, digest

API = "https://api.github.com/advisories"


class NoRedirect(HTTPRedirectHandler):
    def redirect_request(self, *args):
        return None


def lookup(key, deadline, spellings=()):
    opener = build_opener(NoRedirect)
    name, version = key.split("@")
    forms = {name, *spellings}
    if any(re.sub("[-_.]+", "-", v.lower()) != name for v in forms):
        raise ValueError("Invalid distribution spelling")
    # GitHub's affects filter can distinguish PyYAML and pyyaml.
    query = ",".join(f"{v}@{version}" for v in sorted(forms))
    url = (
        API
        + "?"
        + urlencode(dict(type="reviewed", ecosystem="pip", affects=query, per_page=100))
    )
    found = {}
    seen = set()
    while url:
        remaining = deadline - time.monotonic()
        if remaining <= 0 or url in seen or len(seen) >= 50:
            raise ValueError("Incomplete advisory pagination")
        seen.add(url)
        request = Request(
            url,
            headers={
                "Accept": "application/vnd.github+json",
                "User-Agent": "versat-dependency-check",
            },
        )
        with opener.open(request, timeout=min(remaining, 12)) as response:
            if response.status != 200:
                raise ValueError("Unexpected advisory response")
            data = response.read(2_000_001)
            links = response.headers.get("Link", "")
        if len(data) > 2_000_000:
            raise ValueError("Advisory response too large")
        page = json.loads(data)
        if not isinstance(page, list):
            raise ValueError("Malformed advisory page")
        for item in page:
            if item.get("withdrawn_at"):
                continue
            ident = item["ghsa_id"]
            if (
                not re.fullmatch(r"GHSA-[a-z0-9-]+", ident)
                or item["type"] != "reviewed"
            ):
                raise ValueError("Unexpected advisory")
            affected = [
                v
                for v in item["vulnerabilities"]
                if v["package"]["ecosystem"] == "pip"
                and re.sub("[-_.]+", "-", v["package"]["name"].lower())
                == key.split("@")[0].lower()
            ]
            if not affected:
                raise ValueError("Mismatched advisory")
            fixes = sorted(
                {
                    v["first_patched_version"]
                    for v in affected
                    if v.get("first_patched_version")
                }
            )
            row = dict(id=ident, severity=item["severity"], fix=", ".join(fixes))
            if found.setdefault(ident, row) != row:
                raise ValueError("Inconsistent advisory")
        next_links = re.findall(r'<([^>]+)>;\s*rel="next"', links)
        if (
            len(next_links) > 1
            or ("next" in links and not next_links)
            or (len(page) == 100 and not links)
        ):
            raise ValueError("Incomplete advisory page")
        url = next_links[0] if next_links else None
        if url and not url.startswith(API + "?"):
            raise ValueError("Untrusted pagination")
    return [found[k] for k in sorted(found)]


def observe(keys, target, policy, cache=None, spellings=None):
    spellings = spellings or {}
    start = int(time.time())
    deadline = time.monotonic() + 300
    path = None
    if cache:
        cache = Path(cache)
        cache.mkdir(parents=True, mode=0o700, exist_ok=True)
        if (
            cache.is_symlink()
            or cache.stat().st_uid != os.getuid()
            or cache.stat().st_mode & 0o077
        ):
            raise ValueError("Use an owner-only cache")
        path = cache / (digest([FEED, keys, target, policy, spellings]) + ".json")
        if path.is_file() and not path.is_symlink():
            saved = json.loads(path.read_bytes())
            if (
                saved["source"] == FEED
                and saved["target"] == target
                and saved["policy"] == policy
                and sorted(saved["rows"]) == keys
                and 0 <= start - saved["observed"] < TTL
                and not os.environ.get("VERSAT_REFRESH_ADVISORIES")
            ):
                return saved
    rows = {key: lookup(key, deadline, spellings.get(key, ())) for key in keys}
    if time.monotonic() > deadline:
        raise ValueError("Advisory collection timed out")
    result = dict(
        source=FEED,
        observed=start,
        completed=int(time.time()),
        target=target,
        policy=policy,
        rows=rows,
    )
    if path:
        with tempfile.NamedTemporaryFile(mode="w", dir=cache, delete=False) as stream:
            json.dump(result, stream)
        os.replace(stream.name, path)
    return result
