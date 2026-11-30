#!/usr/bin/env bash
set -euo pipefail
root="$(cd "$(dirname "${BASH_SOURCE[0]}")/../.." && pwd)"
echo "ui: inapplicable (Harness has no product UI)"
exec "${PYTHON:-python3}" "$root/validators/localization/validate.py" docs --root "$root" \
  --directory docs/user-docs --directory docs/product \
  --document README.md --document CONTRIBUTING.md --document SECURITY.md \
  --document docs/releases/0.4.0-candidate.md
