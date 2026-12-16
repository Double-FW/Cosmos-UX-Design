# Component contract for agents

Use the [component semantics contract](Component%20Semantics%20Contract.md) as the authority for fields, applicability, sources and evidence boundaries. The [JSON template](component-contract.template.json) represents the same top-level fields in a machine-readable starting record; it is not a completed contract or a new source of design requirements.

Copy the template into the host's authorised work area and create a separate record for each materially different variant. Replace `null` only when the information is established. Explain unresolved values in `review_notes`; use an empty list only when a list was reviewed and has no applicable items. Populate `elements`, `states`, `transitions` and `checks` using the shapes and explanations in the authoritative contract.

Keep expected behaviour distinct from observed evidence. Record the source revision, supported environments, actual result and executor. Use pass, fail, not applicable, not run, blocked or cannot tell for results, with evidence or a reason. Do not infer a pass from a populated template. Involve the responsible person when a product decision, human technical assessment or user evidence is needed.
