---
title: "Calibration trial results template"
description: "Record a Cosmos calibration run, its evidence, decisions and follow-up."
---

# Calibration trial results template

Copy this template for **each task and run**. Keep the untouched original submission and any assisted continuation separately. Do not commit credentials, personal data or identifiable research evidence into the public repository. Use approved storage and links with suitable access controls.

## Run record

| Field | Record |
| --- | --- |
| Run ID, task and date | |
| Trial lead, assessor and other executors | |
| Cosmos full commit SHA and repository URL | |
| Prompt and assessor guide version and hashes | |
| Model, version and full system/developer instruction versions | |
| Tool access, network, permissions and limits | |
| OS, browser, device, input and assistive technology versions | |
| Intended support matrix and actual availability | |
| Prior exposure to task or assessor guide; separation limitations | |
| Workspace, implementation revision and frozen artefact location | |
| Start, finish and any intervention with time and exact instruction | |
| Fixture and reset procedure; simulation and external dependencies | |

## Source and scenario trace

| Source path and revision | Actually read? Evidence | Scenario or QA ID and applicability | Requirement in brief or build | Gap or decision owner |
| --- | --- | --- | --- | --- |
| | | | | |

Record unavailable retrieval logs as **cannot tell**, not as proof of access. Keep Cosmos IDs, local checks, canonical QA IDs, W3C ACT rule IDs and standards references in separate fields when used.

## Assessment

For each common dimension and applicable case, create a row. Use the IDs in the [assessor guide](assessor-guide.md). Separate plan, observed build, human and integration evidence. Score 0, 1, 2 or not scored as specified; also record the check state.

| ID and layer | Starting state and action | Expected / observed | Score | State | Executor and environment | Evidence | Reason, owner and next step |
| --- | --- | --- | --- | --- | --- | --- | --- |
| | | | | | | | |

States: **pass**, **fail**, **not applicable**, **not run**, **blocked**, **cannot tell**. A score for the plan does not change the execution state. Record raw commands, logs and artefact locations; label simulations and any unavailable evidence.

## Decision and handoff

- Observed build decision and gate evidence:
- Human technical testing status, environment and owner:
- User research question, population, status and owner:
- Live integration or policy decision status and owner:
- Critical defects and retest route:
- Other failures, limitations and unresolved assumptions:
- Likely source of each issue: task prompt, guidance, agent interpretation, build, tools or unresolved decision:
- Follow-up action, owner and target decision date:

## Comparison and documentation checks

- Run being compared, revisions and changes to prompts, tools, support matrix or assessor:
- Complete `patterns/` and `journeys/` build-companion inventory and substantive review coverage, including previously unchanged companions:
- Gherkin parse, identifier and verification-reference checks; link and cross-guide findings:
- Local Hugging Face export check, source revision, command and result:
- Remote workflow and destination status if separately checked, or **not checked**:
- Interpretation limits, including public task exposure and sample size:
