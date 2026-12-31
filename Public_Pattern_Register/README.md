# Cosmos public pattern register

This review-draft reference catalogues public design-system patterns, variants and examples with their source evidence. It supports discovery and comparison; it is not the owning Cosmos implementation guidance, a conformance statement or proof that a pattern has been tested.

- [Public pattern register](Public_Pattern_Register.md) — browse retained pattern IDs and source coverage.
- [Pattern families and terminology](Public_Pattern_Taxonomy.md) — consolidated discovery groups, reviewed aliases, variants, capabilities, related records and ambiguous terminology.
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
- **Specialist scope (external):** the native platform/product owner is the appropriate authority for the surface; Cosmos links are integration dependencies only. This is an explicit scope decision, not a claim of external guidance completeness, named ownership or host implementation.

Coverage schema 1.1 adds the specialist status and its `scope_disposition`: responsible role, authority, traceable source evidence IDs, integration boundary and reopening condition. Clients consuming schema 1.0 should recognise the new status rather than interpreting it as covered or a guidance gap. Count only covered + partial + gap as in-scope records; report unresolved scope and specialist counts separately. Do not claim closure if scope remains unresolved. The original review revision/date are retained separately from the final reviewed baseline.

## Final scope disposition

The editorial assessment resolves all 182 canonical records: 175 in-scope patterns have substantive core guidance, and seven native operating-system surfaces have specialist scope. The latter retain their IDs, source links, variants and discovery family. The source evidence is Apple Human Interface Guidelines; use the applicable target-platform vendor guidance and native product team's review for actual implementation. A responsible role is specified for each record but a named owner must be assigned by the delivery team. Reopen a decision when its specific native implementation enters the agreed product or Cosmos scope. Do not treat a native system notification as a web live region, a native window as a modal or a system widget as a web card.

The assessment retains the initial review's 39 source records, 3,822 evidence records, 2,048 variants, 197 unmapped evidence IDs and 31 conditional risk entries without changing canonical identity, task wording or evidence associations. The 38-family taxonomy retains 129 reviewed terms and 20 ambiguity routes. The validation workflow checks JSON/Markdown parity, taxonomy, scope ownership evidence, dependency fragments and repository links. Update the explicit closure regression count/ID set only when an intentional, reviewed scope or register change requires it.

The current review has no partial guidance, gaps or unreviewed scope records. This is coverage of the core in-scope user tasks, not a completeness, conformance or implementation guarantee. The register remains review draft.

References use repository-relative Markdown paths, descriptive titles, a role and, where helpful, a verified fragment. A guidance reference may identify an owning package or shared practice. Partial guidance is not a complete contract. Dependencies are not coverage. Register-local review drafts, including the Button review guide and QA plan, are not approved indexed packages or evidence of test execution. Use the owning package's guide and build companion together when available.

Update coverage in the JSON, not in the generated Markdown coverage cells or summary. From the repository root:

```bash
python3 Public_Pattern_Register/sync_guidance_coverage.py --write
python3 Public_Pattern_Register/sync_guidance_coverage.py
```

The check verifies unique IDs and JSON-to-Markdown coverage parity, allowed statuses and reference roles, and the existence of local guidance paths and specified fragments. The writer retains the original source evidence and variant columns. Review a changed assessment against the actual guidance, not just the existence of a link. Coverage is an editorial judgement about the core task; it does not establish all variant coverage, implementation, QA results or conformance.

The register remains a review-only discovery aid, outside the curated RAG and Hugging Face source selections. Keep source evidence, variant records, risk associations, existing stable IDs and existing scenario IDs intact when editing coverage. Coverage is independent of the discovery taxonomy below.

## Maintain the pattern taxonomy

The family view consolidates discovery and potential guidance ownership without erasing distinct user tasks or existing identifiers. The 182 historical pattern IDs remain stable record IDs. The 38 family IDs are discovery groups, not a claim of 38 interchangeable interaction contracts. No records are deprecated or redirected by this review.

Each pattern's `taxonomy` contains one primary `family_id`, a `record_kind`, reviewed `terms` and reciprocal `related_pattern_ids`. The top-level `pattern_families` defines family task scope and contract boundaries. `taxonomy_review` defines the classification, term vocabulary and ambiguity routes. A synonym is supported by named evidence for the same record; a narrower term is a source-specific or contextual variant, not a blanket equivalence. Named examples and unmapped evidence are not automatically promoted to aliases. Keep the existing evidence and variant trails, conditional risks and Phase 1 coverage separate.

For example, media player controls is the family; video and audio player controls retain distinct records and media accessibility controls is a capability. Core audio-only playback and independent transcript access are now covered in the shared Video Controls package; specialist media production remains outside this pattern. A slider is not interchangeable with a carousel, and a menu of commands is not the same as site navigation.

Update taxonomy data in the JSON, then regenerate its human-readable view and the public register links. From the repository root:

```bash
python3 Public_Pattern_Register/sync_pattern_taxonomy.py --write
python3 Public_Pattern_Register/sync_pattern_taxonomy.py
python3 Public_Pattern_Register/sync_guidance_coverage.py
python3 -m unittest discover -s Public_Pattern_Register -p 'test_pattern_taxonomy.py'
```

For deterministic retrieval, use the exact ID, reviewed name or term:

```bash
python3 Public_Pattern_Register/sync_pattern_taxonomy.py --resolve "media player controls"
python3 Public_Pattern_Register/sync_pattern_taxonomy.py --resolve pat-audio-player-controls
python3 Public_Pattern_Register/sync_pattern_taxonomy.py --resolve "snackbar"
python3 Public_Pattern_Register/sync_pattern_taxonomy.py --resolve "slider"
```

A family match returns member IDs and boundaries; a record match includes its existing guidance coverage. A narrower-term match also identifies its supporting evidence. Ambiguous terms return candidates with a decision note, never an arbitrary first result. An unrecognised term returns `not_found`; do not infer that a similar label is equivalent. The lookup is a local review aid, not a hosted MCP service, production RAG corpus or implementation guarantee.
