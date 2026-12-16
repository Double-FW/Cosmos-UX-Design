# Machine calibration of Cosmos information

This guide is for agents or tools checking how Cosmos information is packaged, retrieved and carried into design work. A calibration run is evidence about the tested revision, configuration and task. It is not proof of product accessibility, user validation or conformance.

## Run deterministic checks

From the repository root, run:

```bash
python3 -B calibration/calibrate_architecture.py --baseline-ref 793c086e438804931e0a379816cbf7cacbf30aa0
python3 -B calibration/check_migrated_links.py --baseline-ref 793c086e438804931e0a379816cbf7cacbf30aa0
```

The baseline must be present in the local Git history. If it is unavailable, report **blocked** and obtain the pinned revision; do not substitute a different tree. The command checks mapped source text apart from migrated Markdown link targets, old bookmark anchors, package sections, existing scenario tags, and the retrieval cases. It reports actual failures and does not decide semantic equivalence. The baseline's deliberately retired community experiment is recorded separately in the path map and is not represented as preserved content.

The link comparison checks that migrated Markdown destinations and fragments still identify the same mapped source, with one documented exception for the retired community experiment. It does not assess whether the original link was correct or whether the referenced guidance is suitable for a particular task.

The retrieval cases check that selected tasks return expected package sections and scenario IDs. They do not establish that a model understood them or that the routing is complete. Record the command, revision, output, environment and any failures. Use **not run**, **blocked** or **cannot tell** where applicable; never turn planned work into a pass.

## Compare agent use

Use the [calibration trial protocol](protocol.md), separate fresh builders and an independent assessor. Give the current and proposed retrieval routes the same task, pinned source, time, tools and host. Record actual retrieval, the supplied package, build, scenario mapping, verification, uncertainty and human handoffs. Do not give the assessor's expectations to the builder where feasible.

The repository includes the existing Disclosure and interrupted-checkout prompts. The machine cases cover Accordion, Search and the interrupted-checkout route as deterministic retrieval checks; the Accordion and Search cases are not substitutes for agreed build prompts or real usability tasks.

Assess meaningful conditions, variants, source relationships and changes in wording independently. Check where a scenario is split that the original sequence is retained in binding verification. Agent judgment is assisted review; real assistive technology, live services and user research need their own evidence and owners. Compare matched runs only and record limitations.

## Community trial material

The earlier community experiment at the baseline revision used isolated builders, matched settings, task-specific retrieval, anonymous build IDs and independent evaluation. It distinguished actual assistive technology and participant feedback from scripted assertions and simulated authentication from live recovery. The experiment reported results as pending. Those methodological safeguards are retained in the trial protocol and results template; no community results are asserted here.
