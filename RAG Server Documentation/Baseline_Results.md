# Baseline results — Cosmos UX Design

Source pin: 1996e543314d428d57a0761ef6e5b8005f71b9c6. Corpus: 127 selected documents, 1,992 passages, 73 routes, 94 pinned dependency files; default production retrieval empty. All 390 tagged IDs in the package manifests, 33 IDs in scenario titles and five interrupted-checkout IDs are retained as distinct scenarios. There are 428 scenario owners; 427 have an explicit verification binding. TABS-HISTORY-11 has no explicit row in the current verification plan: preserve the scenario, expose the gap and inspect the full verification section. No source test result is asserted.

## Offline retrieval (frozen authored questions)

30 development questions (28 evidence-bearing), 12 published challenges (10 evidence-bearing). Four unavailable cases test dataset construction, not model refusal. Raw top-five retrieval, with no companion expansion or model generation:

| Engine | Development hit@5 | Development complete@5 | Challenge hit@5 | Challenge complete@5 |
| --- | ---: | ---: | ---: | ---: |
| BM25 | 85.71% | 82.14% | 80% | 60% |
| Fielded lexical | 78.57% | 71.43% | 70% | 50% |
| Lexical fusion | 85.71% | 82.14% | 70% | 50% |

BM25 is the strongest of these tested challenge configurations. The exact-ID path is useful for deterministic lookup but is not a general improvement over BM25. Keep measured development floors rather than claiming production acceptance. See eval_v2_results.json for breakdowns and failure diagnostics. No tuning on challenge results. Test context expansion separately; do not count injected companions as raw retrieval hits. Future work: independently judged unseen holdout, semantic models, dependency-aware reranking, runtime answer/abstention and actual human outcomes.

## Existing repository limitations

Before the RAG change, the historical architecture calibration against 793c086 reported 119 errors because 118 compatibility paths had been deleted (plus a resultant scenario count comparison error). The historical migration-link check reported one changed link from the Baskets and Checkout guide to Design Thinking. The baseline Markdown link scan reported 18 missing legacy targets in the Public Pattern Register. These existing migration issues are not repaired in this review-only change. The new tests validate all current packages, scenario provenance and routes independently of deleted historical files. The existing Hugging Face export check is run without publishing; the new RAG directory is not exported. No live service, model, implementation or human outcome has been evaluated.
