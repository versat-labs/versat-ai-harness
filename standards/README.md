# Enterprise Standards

Normative Versat AI Harness documents.

## Layers

[Database migrations](core/database-migrations.md) applies by service ownership across engines. The [history validator](../validators/migrations/README.md) compares committed records. Consumers retain their migration tools and deployment authority.

The [version 2 index](index.yaml) selects core rules, the project profile, all declared technologies and the criticality level. A path selected by multiple layers appears once in the lock. Record applicable business obligations in project specifications or governing policies. See the [migration guide](../docs/user-docs/guides/project-maintenance.md#upgrade-to-project-schema-2).

Use MUST, SHOULD and MAY to distinguish obligations, recommendations and permissions. Skills must consult these files and never maintain copies of the policies.
