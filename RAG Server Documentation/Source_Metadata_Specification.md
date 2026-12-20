# Source metadata specification

Status: proposed ingestion convention; does not approve any source.

## Meaning and precedence

The original committed source is canonical. Preserve its declared YAML frontmatter as flattened declared_metadata (dotted keys). The chunker uses safe YAML parsing and fails on malformed or non-JSON-compatible metadata rather than guessing. Repository-level licensing is recorded separately. Do not infer author, language, approval or authority from a filename, commit date or publisher.

| Field | Meaning |
| --- | --- |
| title | Declared title, otherwise document heading or filename; metadata_gaps still records missing declaration |
| document_type, language | Source-declared values, otherwise unknown |
| status | First declaration of status, revision_status or review.status; status_source_key identifies which |
| approval_status | Explicit review.approval_status, otherwise unknown |
| licence | Source licence or rights declaration, otherwise unknown; licence_source_key gives provenance |
| repository_licence | Separate repository LICENSE label, not evidence that linked third-party material is licensed |
| declared_metadata | Original declared values with nested keys flattened; no promotion to policy |
| metadata_gaps | Missing declarations; unknown is not approved or rejected |

The manifest includes per-source metadata and gaps and the repository licence blob. Use this for ingestion audits; attach the exact source metadata to retrieved evidence. No unknown status is silently filled.

## Publishing new or revised sources

Where applicable declare title, document_type, language, purpose, scope, author or publisher, version, status, review.approval_status, authority, licence and related guidance. Use a YAML mapping; quote dates or values intended as text. Keep labels clear, with changes authorised by the document owner. If no verified value is available, omit the declaration or explicitly mark it unknown. Do not invent dates, owner, approval or licence. Existing source files are unchanged by this specification; metadata gaps are surfaced for the owner to resolve separately.

Editorial approval, publication, adoption by a consuming organisation, legal force and proof of implementation are distinct. Even an approved editorial document remains advisory unless independent evidence establishes a different authority. Preserve source-specific rights and qualifications. Review licences and permissions before distributing an index.

## Review export contract 1.1.0

Authority and selection_role are editorial selection labels, not legal authority or approval. canonical_record_id identifies an original asset, outcome or record where present. structured_pointer is null for these Markdown-only collections. source_map points to a provenance dependency. Schema 1.1.0 scopes chunk IDs to repository and generation. Per-source manifest metadata summarises the first passage; inspect each retrieved passage’s own metadata. Section-level authority is a reviewed classification, not a declared source approval. Document type also accepts explicitly declared artifact_type. Duplicate YAML mapping keys fail closed.

record_ids carries literal identifiers and owned_record_ids. Ownership comes from a tagged Gherkin scenario or a stable ID in a scenario title, never an ID mentioned in a guide, verification table or mapping. structured_pointer remains null for these Markdown sources. No metadata or record establishes actual approval.

source_context contains explicitly reviewed source-selection context (e.g. reference date or attribution), not a source declaration or approval. The selection and pinned original files provide provenance; unknown is not inferred.

Where a source declares status, preserve it without inferring approval or adoption. Do not infer document-specific licence or approval where absent; repository licence is recorded separately.

Cosmos-specific additive fields: gherkin_feature and feature_context identify the separately stored Feature/Background context. scenario_context is present only on owning scenario chunks: package_manifest, feature_context_chunk_id, binding_verification_chunk_ids, verification_section_chunk_ids, guide_path, guide_verification_chunk_ids, status and verification_binding_status. All IDs are generation-local pointers. planned_not_run and missing_explicit_binding are explicit ingestion classifications, not source test outcomes. The original verification sections and guide are still necessary. table_header holds the original column label line for split tables; it is context rather than part of the chunk's cited text. The 44 package manifests, separate route and QA dependencies are pinned, not independently indexed.
