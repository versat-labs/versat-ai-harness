# Translate a screen and a user guide

[English](translation-coverage.md) | [Português](translation-coverage.pt.md) | [Español](translation-coverage.es.md)

Start at the root of a Harness checkout containing this validator, with Python 3.11 and the packages in `requirements-validation.txt` installed in the active virtual environment. Copy the example to a temporary directory. The commands below operate on that copy.

## Check and repair the example

```bash
provider="$(pwd)"
sample="$(mktemp -d)"
cp -R "$provider/tests/fixtures/localization/." "$sample/"
cd "$sample"
docs() { python "$provider/validators/localization/validate.py" docs --root . --directory guides; }
ui() { python "$provider/validators/localization/validate.py" ui --root . --en messages/en.json --es messages/es.json --pt messages/pt.json; }
for locale in en es pt; do python screen.py "$locale" Ada; done
docs
ui
```

The screen displays a title and a greeting for Ada in the selected language. The two coverage checks should pass. Now remove the Spanish document from the publication area and the Portuguese greeting from the catalog. Run each check separately.

```bash
mv guides/start.es.md start.es.backup
python -c 'import json, pathlib; p = pathlib.Path("messages/pt.json"); data = json.loads(p.read_text()); del data["welcome"]; p.write_text(json.dumps(data))'
docs
ui
python screen.py pt Ada
```

Expect two failures. The first identifies `es` and `guides/start.es.md`. The second identifies `pt`, `messages/pt.json` and `welcome`. Switching to Portuguese still renders an English greeting through fallback. Restore the translations and repeat both checks.

```bash
mv start.es.backup guides/start.es.md
cp "$provider/tests/fixtures/localization/messages/pt.json" messages/pt.json
docs
ui
cd "$provider"
```

## Use it in a project

Declare directories and individual Markdown documents by audience. A published user guide gets English, `.es.md` and `.pt.md` versions. Internal PR templates and SDD records keep their assigned languages. Update the scope when introducing a new publication area. For new screens inspect visible text, accessible labels, errors and validation messages. A literal such as `<button>Save</button>` bypasses the catalog and needs a localization key.

When the English meaning changes, compare both translations, links, parameters and expected actions. If a Portuguese phrase still conveys the new intent, explain that decision in the PR and review Spanish independently. The automatic checks verify coverage. Reviewers judge meaning.

[Consumer adoption (English)](../../../project-templates/artifacts/validation/README.md#translation-checks) · [Language Standard (English)](../../../standards/core/language.md) · [Quickstart](../quickstart.md)
