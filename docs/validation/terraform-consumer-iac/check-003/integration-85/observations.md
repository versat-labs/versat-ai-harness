# CHECK-003 — Terraform reference

Rechecked on 2026-12-20 after integrating PR #85 into PR #86. Source `655e991d3002e1e7f13ea07e906a3fc4c7d5ff19` on Darwin arm64 with Python 3.11.4. The local input digest was `5477d8f7ea9ad3b11cf28d8edbaab1e26c83cff2d56bef9d2a190f8a42d27639` both before and after the check. [Earlier evidence](../observations.md) remains historical.

Ran `python tests/execution/check_terraform_reference.py` with the reviewed Linux arm64 Terraform 1.14.5 and TFLint 0.60.0 tools in offline Docker. Used the [catalog](../../../../../scripts/infrastructure/providers.json), [adapter](../../../../../scripts/infrastructure/native.py) and the following SHA-256 inputs. Format, backend-disabled initialization with read-only lock, validation, built-in lint and one mock plan passed for each of MVP, Azure, Google Cloud, AWS and Supabase. No live backend, credentials, apply or cloud access.

```text
7bccc8801a9f69ba56fbe1cd4a7bbdd9392b901bdac600299a4ccb15811709dc  scripts/infrastructure/providers.json
3806f2c3f52a3003d40a575c4d96940a3d3fad9ac1d11b89183661f807dc237a  scripts/infrastructure/native.py
c9cbabe170686f3983cdcd2fd76adcebc963eb92a186ebddaa072b9d42f653b4  tests/fixtures/infrastructure/mvp/.terraform.lock.hcl
461dcd49eb6ff50ed71d6b6dedc07ba2dbe3ca5edf5fc19f50be3f52b169c71e  tests/fixtures/infrastructure/production/aws/.terraform.lock.hcl
e527f735785fa12e5712cc78e00fb4f8260a533b476f359bce5c146879560fb5  tests/fixtures/infrastructure/production/azure/.terraform.lock.hcl
c57534aac4b7cdd99b9d279754d185ab1114399c2bbed446aea2881aa66835c2  tests/fixtures/infrastructure/production/google/.terraform.lock.hcl
f80b8f182390d8d03ce5e98b88d861be8c722f50de2020265573b842eb93ac4a  tests/fixtures/infrastructure/supabase/.terraform.lock.hcl
288cee1f5cc6d6c189c523427976f753e526b69ea2dfc016bd1de8a9fa8e2ad3  bin/terraform
3265635aa3832d84f7718d2315947a51cccb0b31634421776e9ac405c74c1923  bin/tflint
```

Both full wrappers passed before mutation. The two deliberate failures were an explicit apply in development and public data in the Azure fixture. Unit-only success grants no readiness. Additional negative controls confirmed the missing tool exit and marker redaction.

```text
mock plans 1
development full 0
development ('--suite', 'unit') 0
development full 1
mock plans 4
production full 0
production full 1
provider rejected
alias rejected
lock rejected
mock rejected
override rejected
empty rejected
implicit rejected
module rejected
action rejected
plugin rejected
tools missing rejected 2
malformed HCL rejected and marker absent
block changed stage
block changed use
block changed target
block changed commitments
removed inventory rejected
```
