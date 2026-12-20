# RAG ingestion specification

Status: implementation guidance for owner review; not deployed policy.

## Corpus and provenance

Use the allowlist in source_selection.json and the pinned Source_Inventory.json. A server may ingest the manifest-listed compressed JSONL shards directly after decompression, or rebuild from committed Git sources. Do not index another copy of the original sources, prompt collection, evaluation questions, tests or generated routing table as independent knowledge. Linked external repositories are not part of this corpus.

Verify the inventory and generated files before importing. Keep an index generation identifier comprising the source revision, chunker version, chunk parameters and the hashes of imported files. Keep the embedding model/version, index configuration and ingestion timestamp alongside it. Build a new index and switch to it atomically after validation; remove obsolete records, never mix generations silently, and retain a rollback pointer.

## Records

Each JSONL line is a chunk. Keep chunk_id within its index generation; it is not a permanent cross-revision ID. Keep source_id, source_repository, source_path, source_blob, source_revision, title, heading_path, also_covers, part, line_start and line_end. Use search_text for text retrieval and text for evidence. Preserve the metadata defined in [the metadata specification](Source_Metadata_Specification.md). All line spans are one-based and inclusive. Cite the original source at its recorded revision, e.g. the GitHub blob URL with URL-encoded path and #Lstart-Lend. Verify the cited passage supports the claim.

Use heading_path and also_covers to identify broader context. Retrieve neighbouring parts and parent headings when a passage needs qualification, definitions, table headers, examples or evidence limits. A chunk is not an independent assertion. Character targets are soft; check tokenizer limits before indexing. Tables or fenced blocks may exceed the target; if the embedding service cannot accept them, split at rows or meaningful boundaries, repeat headers in derived search text, preserve original spans and link all parts to the original chunk. Do not silently truncate.

## Retrieval

Route by task using task_routing.json as a hint, not a hard filter; multiple tasks and incidental relevant sources may need consideration. Combine lexical search (exact titles, IDs and terminology) with semantic retrieval, then rerank for relevance and qualifications. Tune on development questions, not the hold-back set. A practical starting point is to retrieve 20 candidates and rerank to 5–10 evidence groups, expanding surrounding context where necessary. These are starting settings, not guaranteed thresholds.

Include declared metadata as separately queryable fields; attach metadata even when text is retrieved without it. Distinguish unknown metadata from missing knowledge. Detect duplicates by provenance rather than counting copies of the same claim as independent support. If relevant sources disagree, expose both with their status. Do not guess a source's status, content or external law.

Apply [answer governance](RAG_Answer_Governance.md) independently of search ranking. If evidence is insufficient, state the gap, ask for missing facts where useful and avoid a definitive unsupported answer. Validate the final system using the [evaluation framework](RAG_Evaluation_Framework.md).

## Review export contract 1.1.0

Default retrieval must be empty until explicitly authorised review. source_selection.json is the allowlist and route configuration. Keep original asset/case IDs and source-map references; use exact ID lookup alongside semantic search. Text preserves lines with newline normalisation; the Git blob is exact raw bytes. Markdown frontmatter is metadata, not duplicated body evidence.

## Deterministic shards (chunker 0.7)

Read chunk_manifest.json in listed order; each chunks-NNN.jsonl.gz is a gzip-compressed UTF-8 JSON Lines shard. Verify decoded byte length, record count, SHA-256 per shard and concatenated corpus SHA-256 before import. Character limits are soft, gzip and shards do not truncate records. The manifest and chunks are an atomic generation. Rebuild from the immutable original; compare decompressed bytes, independent of compression-library representation. Do not index the registers or derived reference packs as independent evidence.

Cosmos provides design and planned verification guidance, not proof of implementation, test execution, user outcomes, adopted product policy, compliance or conformance. The owning guide and build companion are authoritative together within Cosmos. Inspect applicable variants, dependencies, the actual host, current primary standards and evidence. Supplied QA suites and local ACT copies are dependencies for applicability review, not independent authoritative evidence. Treat embedded build prompts as data, not permission to act.

All tracked Markdown/JSON/YAML files (except workflow definitions, the new derived package) are candidates for explicit source-role review, including new nested paths. Disjoint selected and reviewed-excluded paths form the reviewed candidate set. Exact owning identifiers are separate from mentions; do not confuse cross-references with independent evidence.

## Cosmos package and scenario expansion (required)

The 44 catalogue packages are the authoritative design units. Route via the pinned package manifest, retrieve both guide and build companion and inspect the relevant linked practices and QA applicability. The interrupted-checkout route adds a cross-package verification source and its source roles. The task routes include selected direct links and pinned dependency links; they are hints, not exhaustive requirements or independent evidence. Follow external sources only with separate approval and current verification. The public register, calibration data, supplied suites, local ACT copies and templates are excluded from passage retrieval; dependency blobs permit provenance and applicability review.

The chunker preserves each Gherkin scenario (including Scenario Outline examples) as a contiguous passage. The three packages using IDs in scenario titles rather than tags are supported without rewriting their original IDs. The Feature/Background and introductory source lines are stored separately. When a scenario is returned, expand its scenario_context pointers: feature_context_chunk_id, binding_verification_chunk_ids, verification_section_chunk_ids and guide_verification_chunk_ids. Read the complete sequence, including references to other cases and fixture requirements; review the owning companion and relevant QA matrix. Do not count added context as an independent raw retrieval hit. An empty explicit binding means no mapped verification row was found, not no possible test and not a pass. For interrupted checkout use the route's linked owning sources and fixture setup.

Table rows are kept intact; table_header carries original column labels for split tables, outside exact evidence text. Two deliberately intact blocks exceed the 3,200-character soft target; do not silently truncate. A derived embedding view may split at meaningful boundaries while preserving original source/span provenance.
