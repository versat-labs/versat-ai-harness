"""Check published Markdown families and reference UI catalogs in a project."""

import argparse
import json
from pathlib import Path
from string import Formatter
import sys
from collections.abc import Iterator

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from validators.testing.validate import safe_path  # noqa: E402

LOCALES = ("en", "es", "pt")


def read_text(root: Path, relative: Path) -> str:
    path = safe_path(root, str(relative))
    if not path.is_file():
        raise ValueError(f"{relative}: missing or not a regular file")
    try:
        value = path.read_text(encoding="utf-8")
    except (UnicodeError, OSError) as exc:
        raise ValueError(f"{relative}: unreadable UTF-8 file") from exc
    if not value.strip():
        raise ValueError(f"{relative}: blank file")
    return value


def canonical(path: Path) -> Path:
    for suffix in (".es.md", ".pt.md"):
        if path.name.endswith(suffix):
            return path.with_name(path.name.removesuffix(suffix) + ".md")
    return path


def discover(root: Path, directory: str | Path) -> Iterator[Path]:
    path = safe_path(root, str(directory))
    if not path.is_dir():
        raise ValueError(f"{directory}: missing publication directory")
    try:
        entries = sorted(path.iterdir())
    except OSError as exc:
        raise ValueError(f"{directory}: unreadable publication directory") from exc
    for entry in entries:
        relative = entry.relative_to(root)
        if entry.is_symlink():
            raise ValueError(f"{relative}: symbolic link in publication directory")
        if entry.is_dir():
            yield from discover(root, relative)
        elif entry.suffix == ".md":
            yield canonical(relative)


def check_docs(args: argparse.Namespace) -> list[str]:
    if not (args.directory or args.document):
        raise ValueError("Declare at least one published directory or English document")
    families = set()
    for name in args.document:
        path = Path(name)
        if path.suffix != ".md" or canonical(path) != path:
            raise ValueError(f"{name}: expected canonical English Markdown path")
        families.add(path)
    for directory in args.directory:
        found = set(discover(args.root, directory))
        if not found:
            raise ValueError(f"{directory}: no published Markdown documents")
        families.update(found)
    findings = []
    for source in sorted(families):
        for locale in LOCALES:
            member = source if locale == "en" else source.with_suffix(f".{locale}.md")
            try:
                read_text(args.root, member)
            except ValueError as exc:
                findings.append(f"{locale}: {exc}")
    return findings


def unique_keys(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise ValueError(f"duplicate key {key!r}")
        result[key] = value
    return result


def message_fields(message: object) -> set[str]:
    if not isinstance(message, str) or not message.strip():
        raise ValueError("expected a nonblank message string")
    fields = set()
    for _, name, spec, conversion in Formatter().parse(message):
        if name is None:
            continue
        if not name.isidentifier() or spec or conversion:
            raise ValueError("only simple named fields such as {name} are supported")
        fields.add(name)
    return fields


def check_ui(args: argparse.Namespace) -> list[str]:
    catalogs = {}
    findings = []
    paths = [Path(getattr(args, locale)) for locale in LOCALES]
    if len(set(paths)) != len(LOCALES):
        raise ValueError("Each locale needs a distinct catalog path")
    for locale, path in zip(LOCALES, paths):
        try:
            text = read_text(args.root, path)
        except ValueError as exc:
            findings.append(f"{locale}: {exc}")
            continue
        try:
            raw = json.loads(text, object_pairs_hook=unique_keys)
            if not isinstance(raw, dict):
                raise ValueError("expected a flat JSON object")
            if locale == "en" and not raw:
                raise ValueError("canonical catalog contains no messages")
            fields = {}
            for key, message in raw.items():
                try:
                    fields[key] = message_fields(message)
                except ValueError as exc:
                    findings.append(f"{locale}: {path}: {key!r}: {exc}")
                    fields[key] = None
            catalogs[locale] = fields
        except ValueError as exc:
            findings.append(f"{locale}: {path}: {exc}")
    for locale in ("es", "pt"):
        if locale not in catalogs:
            continue
        for key, expected in sorted(catalogs.get("en", {}).items()):
            translated = catalogs[locale]
            location = f"{locale}: {getattr(args, locale)}: {key!r}"
            if key not in translated:
                findings.append(f"{location}: missing message")
            elif (
                expected is not None
                and translated[key] is not None
                and translated[key] != expected
            ):
                findings.append(
                    f"{location}: expected fields {sorted(expected)}, found {sorted(translated[key])}"
                )
    return findings


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    subcommands = parser.add_subparsers(dest="surface", required=True)
    docs = subcommands.add_parser("docs")
    docs.add_argument("--directory", action="append", default=[])
    docs.add_argument("--document", action="append", default=[])
    ui = subcommands.add_parser("ui")
    for locale in LOCALES:
        ui.add_argument(f"--{locale}", required=True)
    for command in (docs, ui):
        command.add_argument("--root", type=Path, required=True)
    args = parser.parse_args()
    args.root = args.root.resolve()
    try:
        findings = check_docs(args) if args.surface == "docs" else check_ui(args)
    except (OSError, ValueError) as exc:
        findings = [str(exc)]
    for finding in findings:
        print(f"{args.surface}: {finding}", file=sys.stderr)
    if findings:
        return 1
    print(f"{args.surface}: en/es/pt coverage passed")
    return 0


if __name__ == "__main__":
    sys.exit(main())
