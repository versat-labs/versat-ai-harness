# CHECK-004 · Migration and documentation review

Compared the four original Standards at `0e8c64ffa1897aa1142f74fb769edd802872a90a` using `git show <commit>:standards/domains/<name>.md` with the integrated provider at `7e02dbc3addd1acc2ec0d81066ede32eb60c0622`. Each source has three rules. The corresponding row in each localized guide covers all three.

- [English migration steps](../../../user-docs/guides/project-maintenance.md#upgrade-to-project-schema-2)
- [Portuguese migration steps](../../../user-docs/guides/project-maintenance.pt.md#atualizar-para-o-esquema-2-do-projeto)
- [Spanish migration steps](../../../user-docs/guides/project-maintenance.es.md#actualizar-al-esquema-2-del-proyecto)

| Source file | Destination in all three guides | First obligation | Second obligation | Third obligation |
| --- | --- | --- | --- | --- |
| finance.md | Finance / Finanças / Finanzas | Reproducible calculations with independent review | Human approval of material transactions and external submissions | Retain inputs, rules, actor and outcome according to policy |
| marketing.md | Marketing | Approved sources for claims and brand assets | Publication destination, audience, owner and rollback or correction path | Consent and retention of personal data |
| sales.md | Sales / Vendas / Ventas | Customer and opportunity data origin, owner and access classification | Outreach approval, consent and rate limits | Commitment traceability to approved terms |
| customer-success.md | Customer success / Sucesso do cliente / Éxito del cliente | Limit access and retention of customer context | Automated response escalation criteria and accountable owners | Traceable customer commitments |

All three guides keep existing pins valid. Step 1 requires an applicability review, a record of where applicable obligations are covered and resolution of gaps before adoption. Steps 2 and 3 change the provider and manifest together, preserve visibility and other settings and regenerate the exact format 1 lock and references. Step 4 distinguishes the two exit 2 diagnostics, calls for full validation and restores the previous files and provider together on rollback. The [migration exercise](migration.json) reproduced both diagnostics. The verified selection went from 14 paths to 13, the control stayed unchanged and rollback restored the original bytes and selection.

## Integration review

- The [architecture example](../../../architecture/overview.md#context-model) passed validation against the current project schema. The shared base and maintained bootstrap examples have no classification field. The Standards and validator references agree on core, profile, technologies and criticality, exact provenance and the lock format.
- The [ADR index](../../../decisions/README.md) and [ADR-0003](../../../decisions/0003-declarative-context-resolution.md) point to [ADR-0026](../../../decisions/0026-remove-business-domains.md). ADR-0025 and the release scripts and validators match the integrated main revision `e55cc15`. The bootstrap Skill retains optional release adoption for established products. [Unreleased](../../../../CHANGELOG.md#unreleased) includes both the breaking change and release feature.
- Checked 154 relative link destinations across 15 documents, including eight references to localized migration headings. All targets existed and the migration anchors matched. Reviewed the six bootstrap and maintenance guides alongside architecture, decision index, ADR-0026, project validation, template composition, Standards, Standards validation, changelog and bootstrap Skill.
- The shared provider fixture includes `scripts/release` and the security fixture includes `validators/release`. The [package run](package.txt) passed 234 validator tests, 63 execution tests including the product release regressions, 15 SIFEN tests and 13 issue creation tests.
- The [two supervised cases](bootstrap.md) matched the three bootstrap guides. Each reused a purpose, profile, technologies, private visibility, criticality and an exact provider, collected the missing owner, retained context in the product overview and produced a schema 2 manifest with a format 1 lock. Neither needed a business classification.

The documentation review passed. The provider snapshots are development inputs. Publication still requires an independently reviewed release, exact adoption and separate confirmation of repository controls. No release or public readiness is asserted.
