# CHECK-002 · Guided project creation

The coordinator `/root` used two sequential fresh native contexts with no inherited conversation, one attempt per brief. The exact Skill was `skills/project-bootstrap/SKILL.md` in a clean development snapshot at `538e767788e278689816f16effdc2ce4831040bc`. Its VERSION file still says 0.6.0. It is a local candidate commit, distinct from the released provider. The snapshot excluded the in-progress issue dossier and its own evidence. The coordinator checked the selected source files against the working tree and checked Git cleanliness before each replay.

The agents received the corresponding linked brief, snapshot location and commit, empty consumer directory, Python 3.11.4 interpreter with bytecode disabled, local-only boundaries and instructions to ask the coordinator for missing information and stop at the first planning review. The coordinator handled package validation separately. Agents had shared permissions. Temporary directories did not enforce isolation. No remote operations were requested or observed. Complete action telemetry, exact model settings and token usage were unavailable.

The monitored limit was 600 seconds including independent review, with 480 seconds allowed to the agent. Times below are UTC observation windows on 2026-12-16. Before replay the coordinator saved the original synthetic output in a separate temporary directory. The JSON records retain the before and after file inventories, identity, overview excerpt and independently observed CLI results. No real user data or credentials were supplied.

## Library · attempt 1

- Agent `/root/library_case`, [brief R1](../../../tests/skills/bootstrap/library.md), observed from 16:07:52 through 16:10:20 including replay, under three minutes.
- The agent asked “Which person or team should I record as accountable owner?” and offered a description from the brief. It asked about the pilot teams and an example, allowing deferral. The coordinator supplied `data-platform`, accepted the description and deferred the additional details. No classification question appeared.
- The draft retained dates, identifiers, inconsistent imports and expected benefits. The library profile, medium criticality, private visibility and Python were carried into the identity. The provider selected 13 distinct paths. The consumer contained only Proposal and Requirements for the initial change, with no approval. No hosted workflow was generated.
- The agent reported successful local instructions and planning checks. Runner inspection exited 2 for absent validation configuration. It reported no application suite execution or observed service settings. [Independent replay](library.json) verified provider identity and lock and passed planning with nine scenarios. The replay left files unchanged.

## ERP · attempt 1

- Agent `/root/erp_case`, [brief R1](../../../tests/skills/bootstrap/erp.md), observed between 16:10:31 and 16:13:20 including replay, under three minutes.
- The only identity question was “Who should I record as the owner of `order-ledger`?” The coordinator supplied `operations-platform` and confirmed deferral of product gaps. The description and draft captured both sales and finance, the two spreadsheets and the expected reduction in discrepancies. No classification was requested or recorded.
- The generated private, high-criticality software project uses Python and FastAPI. [Independent replay](erp.json) returned 14 distinct paths including Python once. The initial planning review passed with seven scenarios. Only Proposal and Requirements were present at the first gate. No hosted workflow appeared. Replaying verification left the consumer unchanged.
- The agent reported successful inspection of the local Python validation assets. Its single application wrapper run failed. The synthetic repository had no Git comparison base and the runner rejected an empty unit suite. The [sanitized runner report](erp-runner.json) retains the failure. This is the expected readiness gap for an empty scaffold. No application suite success is claimed.

## Verdict

Both guided bootstrap cases met the reviewed selection, discovery and reporting criteria. The coordinator ran `python -B scripts/testing/provider.py --root <consumer>` and `python -B validators/sdd/validate.py --root <consumer> --change project-bootstrap --phase planning --json` from the candidate for each generated consumer. Both commands exited 0 in each case. The coordinator inspected the actual exchanges, project files, overview and first-gate artifacts independently of the agent reports. Neither attempt required a retry. These observations provide no claim about production service settings, application quality or statistical reliability.
