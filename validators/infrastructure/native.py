"""Allow only the offline Terraform subset supported by the pinned adapter."""

import json


def require(ok, rule):
    if not ok:
        raise ValueError(rule)


def preflight(documents, catalog, modules):
    providers = {}
    locks = {}
    tests = {}
    used = set()
    versions = []

    def inspect(value):
        if isinstance(value, dict):
            require(
                not set(value)
                & {
                    "provisioner",
                    "connection",
                    "dynamic",
                    "action_trigger",
                    "local-exec",
                    "remote-exec",
                    "actions",
                    "provider",
                    "providers",
                },
                "unsupported execution or provider mapping",
            )
            for child in value.values():
                inspect(child)
        if isinstance(value, list):
            for child in value:
                inspect(child)

    for name, doc in documents.items():
        if name == ".terraform.lock.hcl":
            for entry in doc.get("provider", []):
                for source, selection in entry.items():
                    require(source not in locks, "duplicate lock")
                    locks[source] = selection
            continue
        require(
            "override" not in name and name.endswith((".tf", ".tftest.hcl")),
            "unsupported file",
        )
        if name.endswith(".tftest.hcl"):
            tests[name] = doc
            continue
        require(
            set(doc)
            <= {
                "terraform",
                "module",
                "resource",
                "variable",
                "locals",
                "output",
                "check",
            },
            "unsupported top-level block",
        )
        inspect(doc)
        for block in doc.get("terraform", []):
            require(
                set(block) <= {"required_version", "required_providers"},
                "backend or unapproved setting",
            )
            if "required_version" in block:
                versions.append(block["required_version"])
            for group in block.get("required_providers", []):
                for key, spec in group.items():
                    require(
                        key in catalog and key not in providers, "unapproved provider"
                    )
                    source, version, digest, h1 = catalog[key]
                    require(
                        spec == {"source": source, "version": "= " + version},
                        "pin approved provider",
                    )
                    providers[key] = "registry.terraform.io/" + source
        for group in doc.get("resource", []):
            for key in group:
                if key != "terraform_data":
                    used.add(key.split("_")[0])
        for group in doc.get("module", []):
            for call in group.values():
                require(
                    call.get("source") in modules and "version" not in call,
                    "vendor and bind module source",
                )
    require(
        versions == ["= 1.14.5"]
        and used <= providers.keys()
        and set(locks) == set(providers.values()),
        "review CLI, providers and lock",
    )
    for key, source in providers.items():
        _, version, digest, h1 = catalog[key]
        require(
            locks[source]
            == dict(version=version, constraints=version, hashes=[h1, "zh:" + digest]),
            "provider checksum mismatch",
        )
    expected = set()
    for path, doc in tests.items():
        require(
            set(doc) <= {"mock_provider", "run", "variables"}, "unsupported test block"
        )
        mocks = [
            k
            for group in doc.get("mock_provider", [])
            for k, body in group.items()
            if body == {}
        ]
        require(
            sorted(mocks) == sorted(providers)
            and len(mocks) == len(doc.get("mock_provider", [])),
            "mock every provider without aliases",
        )
        for group in doc.get("run", []):
            for name, run in group.items():
                require(
                    set(run) <= {"command", "assert", "variables"}
                    and run.get("command") == "${plan}"
                    and run.get("assert"),
                    "explicit mock plan and assertions required",
                )
                expected.add((path, name))
    require(expected, "no tests")
    return expected, providers


def counts(lines, expected):
    seen = set()
    summaries = []
    for line in lines.splitlines():
        event = json.loads(line)
        if event["type"] == "test_run":
            run = event["test_run"]
            if run["progress"] == "complete":
                key = (run["path"], run["run"])
                require(
                    run["status"] == "pass" and key not in seen,
                    "unsuccessful or duplicate run",
                )
                seen.add(key)
        elif event["type"] == "test_summary":
            summaries.append(event["test_summary"])
    require(
        seen
        and seen == expected
        and summaries
        == [dict(status="pass", passed=len(seen), failed=0, errored=0, skipped=0)],
        "incomplete Terraform results",
    )
    return len(seen)
