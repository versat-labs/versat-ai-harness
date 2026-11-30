"""Render the synthetic welcome screen in a selected locale."""

import argparse
import json
from html import escape
from pathlib import Path


def render(locale, name):
    directory = Path(__file__).parent / "messages"
    english = json.loads((directory / "en.json").read_text(encoding="utf-8"))
    localized = json.loads((directory / f"{locale}.json").read_text(encoding="utf-8"))
    messages = english | localized
    title = escape(messages["title"])
    greeting = escape(messages["welcome"].format(name=name))
    return f'<main lang="{locale}"><h1>{title}</h1><p>{greeting}</p></main>'


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("locale", choices=["en", "es", "pt"])
    parser.add_argument("name")
    args = parser.parse_args()
    print(render(args.locale, args.name))
