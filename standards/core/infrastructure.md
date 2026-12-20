# Infrastructure ownership and operational stage

Apply this Standard to every profile. The accountable owner MUST review actual use, deployment target, commitments, managed resources and stage when planning a change and before validation, release or promotion. Record the rationale, deferred controls and reassessment triggers in the living product overview. Never infer a stage from criticality, visibility, database presence, a release tag or the MVP label.

- `development` permits a single development target before operational use. Dedicated test or production environments, orchestration, high availability, uninterrupted rollout and disaster exercises may be deferred with a reason and trigger. Keep security, review, tests, data protection, proportionate backup considerations and explicit commitments.
- `production` includes internal use and live MVPs. Define and verify service health, access boundaries, recovery objectives, retention, rollback and operator runbooks. Require production evidence before first promotion even without a version change.
- `deprecated` retains live protections until verified retirement. Preserve disposal and retention obligations. Reassess before reactivation.

Reassess on changes in use, target, commitments, deprecation or retirement. Missing or conflicting evidence blocks affected readiness pending owner review. A live service cannot downgrade by testing in staging. Apply the resolved security and observability controls at the relevant criticality.

## Ownership

Teams provisioning or managing resources MUST declare Terraform, identify accountable roots and state boundaries, and use reviewed HCL. A CMS and a mailing list can be the entire footprint. Calling another team's endpoint alone requires no Terraform installation. Inventory owners, shared dependencies, provider gaps and retirement decisions. Reconcile discovered changes with the trusted base. Unclassified roots or overlapping ownership prevent a compliance claim.

Apply the Testing Standard for execution location and Git Standard for review. Separate infrastructure approval, deployment, release and service migration authority. Verify provider-specific network exposure, health, costs, migration and recovery assumptions against the target. A mock or another cloud's successful test cannot establish operational readiness. See the [validation guide](../../validators/infrastructure/README.md).
