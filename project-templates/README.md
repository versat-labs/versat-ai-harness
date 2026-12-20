# Project Templates

Templates are composable modules. The bootstrap starts with `base` and adds one or more profile modules.

```text
software       = base + software
agent          = base + agent
hybrid         = base + software + agent
library        = base + library
infrastructure = base + infrastructure
```

The base includes [the product overview template](base/specs/product/overview.md) for all profiles. During bootstrap, populate it through the project-bootstrap Skill's guided discovery. Supporting product documents are created only when the collected content warrants them; profile modules do not copy or redefine the shared overview. Follow the resolved [Documentation Standard](../standards/core/documentation.md) for the reader overview, first-use guidance and ADR references. Create reader material when there is suitable content, and link from the README to existing targets. During maintenance, preserve working equivalent paths and review links and pinned references before adopting a new layout.

The base README's Getting started prompt is conditional. Apply the resolved [Documentation Standard](../standards/core/documentation.md#consumer-documentation-layout) to actual usable behavior: populate the link to existing first-use content or omit the section. Do not copy the authoring prompt into a finished README, generate an empty guide or add guide directories to every profile. Create useful content and its README link together when behavior is available; preserve existing documentation conventions during adoption.

## Composition

Structure manifests describe directories to create. Copy the base files, then overlay the selected modules' content at project-relative paths, including hidden directories. `structure.yaml` and `composition.yaml` are composition metadata, not generated project files. Identical shared directories are allowed; conflicting file destinations must fail rather than overwrite content. Preserve project-specific content during upgrades.

The agent module contributes its directory manifest and `docs/architecture/agent-project.md`. The software and agent modules continue to share `base`; hybrid does not copy or redefine it. Deterministic bootstrap automation is not implemented yet; the bootstrap Skill follows this composition contract.

## Public GitHub security assets

Public GitHub projects additionally follow the conditional [security asset procedure](artifacts/github-public-security/README.md), resolved through the canonical Standards index. Render the assets once over shared base, not separately per profile. Stage and review existing ownership/configuration conflicts rather than overwrite them. Local rendering and structural validation are preparation; actual public readiness requires the version-matched live verifier with complete observations. Existing consumers adopt through an exact reviewed migration.

## Agent artifacts

The [Agent Artifact Standard](../standards/core/agent-artifacts.md), resolved through the index, defines the canonical paths and responsibilities. A composed agent project includes:

```text
AGENTS.md
CLAUDE.md
.versat/project.yaml
.versat/standards.lock
.agents/skills/<skill-name>/SKILL.md
.codex/agents/<agent-name>.toml
workflows/<workflow-name>/workflow.md
docs/architecture/agent-project.md
evals/
tests/
specs/product/
specs/changes/
```

Named files above illustrate destinations; bootstrap creates the artifact directories without installing placeholder Skills, agents or workflows. Use the [authoring templates](artifacts/README.md) to add concrete artifacts. The [supplier-payment workflow](examples/supplier-payment/workflow.md) is a technical example of Gmail intake, Versat ERP registration and Google Drive archival, with dependencies that must be supplied before execution. `artifacts/` and `examples/` are reference material, not profile modules.

For hybrid projects, the software module also supplies `src/` and `infra/`. These application directories retain their runtime responsibilities. Local Skills and workflows may serve business operations or development; their role must be explicit in project architecture.

## Consumer migration

New projects use the shared version 3 identity. Populate the required fields in `.versat/project.yaml` and resolve the version 1 lock against the exact selected provider. Keep business context in the product overview. For an older project, follow the [schema migration procedure](../docs/user-docs/guides/project-maintenance.md#upgrade-to-project-schema-3) before verification.

Adopt a reviewed exact Harness release and record the target version. Do not blindly move every root `skills/` or `agents/` directory:

1. Classify each artifact as local capability, Plugin export, role guidance, application code or operational workflow.
2. Move local Skills to the consumer destination with uppercase `SKILL.md`; update references and verify discovery. Keep installed Plugin dependencies referenced rather than duplicated.
3. Convert applicable role guidance into valid Codex agent TOML and verify loading in the supported Codex release. A Markdown rename is insufficient. Preserve application source and intentional Plugin exports.
4. Organize operational workflows into one directory per workflow and bind their actual Skill dependencies. Document executor, permissions, outputs and recovery before marking them ready.
5. Add `CLAUDE.md` containing only `@AGENTS.md`, as the resolved Agent Artifact Standard requires. If the project already has a `CLAUDE.md` with its own content, surface it as a conflict, move reviewed rules into `AGENTS.md` and only then replace the file; never overwrite it silently. Confirm with `validators/project/instructions.py --root <project>`.
6. Preserve project-specific content, surface destination conflicts, review the diff and run consumer tests/evals and integration checks. Retain a reviewed rollback path and update the exact lockfile only with the migration.

The Harness package keeps root `skills/` and `agents/`, and its SDD lifecycle procedures stay under `sdd/workflows/`. Those package paths are not consumer migration targets.

## Optional project validation

After composing base and the selected profile, adopt [validation assets](artifacts/validation/README.md) only for a usable project execution integration. Follow [project validation](../docs/guides/project-validation.md) to select an exact provider, resolve identity/Standards, preserve custom commands, configure complete required suites and execute them. Include hidden files; a copied CI placeholder or empty tests directory is not readiness. Bootstrap reports these gaps. Maintenance reviews destination conflicts and keeps the prior wrapper/configuration/CI/lockfile together for rollback. Neither flow silently selects a newer Harness release.

Use the [visibility-specific composition procedure](artifacts/validation/README.md#compose-by-visibility) for the shared Python assets and the public workflow overlay.

Confirm `project.lifecycle_stage` with the accountable owner before composing the base. Keep both the previous snapshot and validation assets for rollback. Add the [optional suite](artifacts/validation/terraform/suite.yaml) to the existing validation configuration only for managed infrastructure. Review prior and current roots, state scopes and external service owners. See the [contract](../validators/infrastructure/README.md).
