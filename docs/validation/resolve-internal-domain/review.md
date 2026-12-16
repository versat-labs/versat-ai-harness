# CHECK-004 · Migration and documentation review

Reviewed the working tree against commit `0e8c64ffa1897aa1142f74fb769edd802872a90a`. Read all four former `standards/domains/*.md` files from that commit. The twelve obligations below have corresponding review instructions in the [English](../../user-docs/guides/project-maintenance.md#upgrade-to-project-schema-2), [Portuguese](../../user-docs/guides/project-maintenance.pt.md#atualizar-para-o-esquema-2-do-projeto) and [Spanish](../../user-docs/guides/project-maintenance.es.md#actualizar-al-esquema-2-del-proyecto) guides.

| Previous file | Rule 1 | Rule 2 | Rule 3 |
| --- | --- | --- | --- |
| finance.md | Reproducible calculations and independent review | Human approval for material transactions and external submissions | Retention of inputs, rules, actor and outcome |
| marketing.md | Approved claim and brand sources | Destination, audience, owner and correction or rollback | Consent and retention |
| sales.md | Data source, owner and classification | Outreach approvals, consent and frequency | Traceability to approved terms |
| customer-success.md | Access and limited retention | Escalation criteria and response owners | Traceable commitments |

Each guide asks maintainers to review applicability and record the destination of obligations before migrating. Existing exact pins can stay in use. The [migration exercise](migration.json) reproduced the expected sequence in all three versions of the instructions. The obsolete field failed first, a stale path failed independently and the corrected four-layer lock passed. The old control and restored project both verified with the old checkout. Only synthetic files were used.

The three bootstrap guides request visibility and preserve product discovery. They distinguish project format 2 from lock format 1 and link to the corresponding recovery section. Checked these links and headings, the template and validation guides, the Standards and validator references, the ADR index and successor links, and the breaking-change entry. The architecture YAML example passes the revised schema. The index and active package no longer publish the four domain documents. Historical ADR-0003 still describes its original decision with a superseded status.

The package command checked localization and the Unreleased entry. Ruff also passed explicitly on both new, untracked Python helpers. This review assesses guidance and local examples only. It cannot establish adoption, compliance by a real consumer, remote approval or release availability.
