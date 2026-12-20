# SDD with Codex

[English](sdd-with-codex.md) | [Português](sdd-with-codex.pt.md) | [Español](sdd-with-codex.es.md)

Use this route to turn a story into reviewed specifications and resume work across chats. Start with a prepared repository, its instructions, a real issue when available and the selected Harness version.

## Try it

Example request; replace the change ID or supply the actual project inputs:

```text
Use $versat-sdd to inspect change <change-id> and report its current phase, approvals, blockers and next permitted action. Do not change files.
```

## Expected result

The report identifies the same change dossier and the evidence behind each approval. For new planning, expect Proposal/Requirements first, then Design and Tasks after their respective approvals. After reviewing Tasks, explicitly request implementation. To request fixes as well as validation, say so in the request.

## Recovery and limits

If review evidence is missing, review the presented revision rather than recreating approvals. A changed requirement reopens the affected gates. Keep the same change ID when resuming; never infer delivery from archive location.

## Plan the first useful action

Try “Plan saved filters for billing operators. Export has moved. Show how new and returning users complete their work.” Review the discovery point, benefit, first result and recovery alongside the quickstart.

In an empty view, offer **Save filter** to reuse the current search. If setup is incomplete, link to setup. Introduce the feature once per user and keep help reachable. Let people open and dismiss an optional date hint by keyboard, tap or pointer and return focus to its trigger. At the old export location point to the new command. Show “All accounts” before every full export and a download link afterward. Skip tours and routine banners. Remove an urgent outage banner when service returns.

On Home, let two users start from one optional checklist with real actions. Have one hide it and sign in again after an item is added. Only that user's list stays hidden. Restore it from Settings and check that completed items remain complete. A CLI can show a help example instead.

A useful new filter and a significant time saving in the same change need one preparation task. For example, “Prepare the pilot message, confirm availability with Billing and link the release notes.” A mandatory reconnection also qualifies independently. A minor label correction needs no announcement. Keep actual delivery in the [rollout instructions](product-release.md), outside the pre-merge checklist.

## References

- [SDD (English)](../../../sdd/README.md)
- [Process (English)](../../../sdd/process.md)
- [Metadata (English)](../../../sdd/metadata.md)

[Quickstart](../quickstart.md) · [Harness](../../../README.md)

## Operating stage

A site that manages a CMS and a mailing list declares `terraform` even without a database. Record ownership and deferred checks with reasons and triggers. One development environment can suffice. Calling another team's service alone requires no Terraform. Reassess on changes to use, target or commitments.

Publication alone leaves the stage unchanged. Before the first production target or real use, confirm the transition and require production evidence, even without a new tag. A staging test does not relax live obligations. Deployment requires separate authorization.
