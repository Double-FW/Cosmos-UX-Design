# Cosmos public pattern register

This review-draft reference catalogues public design-system patterns, variants and examples with their source evidence. It supports discovery and comparison; it is not the owning Cosmos implementation guidance, a conformance statement or proof that a pattern has been tested.

- [Public pattern register](Public_Pattern_Register.md) — browse the canonical pattern IDs and source coverage.
- [Machine-readable pattern register](Public_Pattern_Register.json) — full source evidence and variant trail.
- [Public pattern risk register](Public_Pattern_Risk_Register.md) — conditional risks and inclusive alternatives.
- [Cosmos guide index](../README.md#guide-index) — owning design guidance, build companions and verification routes.

Preserve each register's review status, evidence context and existing identifiers. Do not treat variants or overlapping source examples as independent evidence.

## Maintain the guidance coverage

The register JSON is the source of truth for the coverage assessment, separate from the source evidence catalogue. Every canonical pattern has a `guidance_coverage` object with a `status`, `references` and a task-specific `note`. The top-level `guidance_coverage_review` records the review date, source revision, scope and vocabulary.

- **Covered:** substantive guidance for the core user task.
- **Partially covered:** relevant guidance exists but some behaviour or variants need to be specified.
- **Guidance gap:** no substantive internal guidance was identified; any links are dependencies only.
- **Scope requires review:** the platform or guidance owner is unresolved.

References use repository-relative Markdown paths, descriptive titles, a role and, where helpful, a verified fragment. A guidance reference may identify an owning package or shared practice. Partial guidance is not a complete contract. Dependencies are not coverage. Register-local review drafts, including the Button review guide and QA plan, are not approved indexed packages or evidence of test execution. Use the owning package's guide and build companion together when available.

Update coverage in the JSON, not in the generated Markdown coverage cells or summary. From the repository root:

```bash
python3 Public_Pattern_Register/sync_guidance_coverage.py --write
python3 Public_Pattern_Register/sync_guidance_coverage.py
```

The check verifies unique IDs and JSON-to-Markdown coverage parity, allowed statuses and reference roles, and the existence of local guidance paths and specified fragments. The writer retains the original source evidence and variant columns. Review a changed assessment against the actual guidance, not just the existence of a link. Coverage is an editorial judgement about the core task; it does not establish all variant coverage, implementation, QA results or conformance.

The register remains a review-only discovery aid, outside the curated RAG and Hugging Face source selections. Keep source evidence, variant records, risk associations, existing stable IDs and existing scenario IDs intact when editing coverage. Alias and family reconciliation are separate work.
