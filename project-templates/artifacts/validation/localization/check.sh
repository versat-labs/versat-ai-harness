#!/usr/bin/env bash
# Worked example for the guides/ and messages/ directories in the synthetic project.
set -eu
python="$1"
validator="$2/validators/localization/validate.py"
status=0
"$python" "$validator" docs --root . --directory guides || status=1
case "${3:-}" in
  --docs-only) echo 'ui: inapplicable (project has no product UI)' ;;
  '') "$python" "$validator" ui --root . --en messages/en.json --es messages/es.json --pt messages/pt.json || status=1 ;;
  *) echo "Unknown scope: $3" >&2; exit 2 ;;
esac
exit "$status"
