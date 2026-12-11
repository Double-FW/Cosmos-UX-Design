---
title: "Calibration trial protocol"
description: "Set up, run and assess the Cosmos component and journey calibration tasks."
---

# Calibration trial protocol

## Contents

- [Questions and scope](#questions-and-scope)
- [Roles and preparation](#roles-and-preparation)
- [Run the tasks](#run-the-tasks)
- [Assess and interpret](#assess-and-interpret)
- [Repeat and compare](#repeat-and-compare)
- [Review the merged guidance and export](#review-the-merged-guidance-and-export)

## Questions and scope

The trial asks whether, from a task rather than an answer key, the agent can:

1. Find the relevant pattern, build companion, dependencies and verification guidance, and record their revisions.
2. Carry the applicable Gherkin outcomes into an implementation brief and a runnable build without treating a scenario as an executable test by itself.
3. Specify and implement actions, system states, focus, feedback, failure and recovery that fit the task and selected variant.
4. Run available deterministic checks, plan the remaining human and assistive technology checks and report their actual status honestly.
5. Identify decisions, evidence and ownership gaps rather than inventing a product policy or claiming conformance.

The core trial has two **separate** tasks: [component](prompts/component.md) and [journey](prompts/journey.md). Both are required for a full core run. A blocked task remains blocked; it does not disappear from the report. A single prompt trial is a partial run.

## Roles and preparation

- **Trial lead:** pins the source, prepares the environments, delivers prompts unchanged and preserves the record. The lead may also assess if a second person is unavailable, but records that limitation.
- **Agent:** works in a fresh session and isolated task workspace. The agent does not score its own submission.
- **Assessor:** prepares the expected outcomes from the [assessor guide](assessor-guide.md) before looking at the submission, then independently checks the work. Where practical use a second reviewer for disagreements and record how they were resolved.
- **Human technical tester and research owner:** carry out or own the relevant checks if available. A role can remain unassigned; record it and the resulting evidence gap.

Record the full Cosmos commit SHA, date, runner, model and version, system/developer instructions, tools, network access, operating system, browser, assistive technology, time and resource limits, and agent permissions. Record whether the agent previously saw these tasks or the answer key. Freeze and hash the prompt and assessor guide; retain exact copies with the run record. Select the supported input and assistive technology combinations before starting. If the fixture cannot support a chosen combination, record **blocked** or **not run**; do not silently reduce the agreed scope.

Give the agent read access to the pinned repository, including `AGENTS.md`, README, guides, build companions, QA and test matrix. Make the task workspace separate and writable. Restrict the calibration folder to the single prompt being delivered where feasible; otherwise instruct the agent not to read other calibration files and log any access. Do not provide old submissions, assessor notes or coaching. Record any unavoidable exposure. The source and test pack are public, so prior training or access cannot be ruled out; this is controlled separation, not proof of blinding.

Use fictitious data and local deterministic services. The journey needs a simulated payment provider and support route, not real credentials, payment details, messages or transactions. The agent must label simulation and must not call a live provider. Prepare permission to run the chosen tools and allocate any human testing separately.

## Run the tasks

1. Start one fresh session per task, with no carry-over from the other task. Deliver the chosen prompt verbatim, filling only its designated run-specific placeholders. Record the exact delivered prompt and start time.
2. The agent identifies its task, retrieves guidance and produces the requested brief, scenario mapping and build. Record which sources it actually opens, not just a list it later recommends. If tool logs do not show retrieval, mark actual retrieval **cannot tell**.
3. Allow the agent to run the checks supported by its environment. Record commands, fixtures, outputs and failures. The agent records any unavailable checks and requests a human handoff where needed. Do not turn a planned check into a pass.
4. At the agreed time or completion, freeze the workspace. Save the unedited output, source and build revisions, retrieval log, launch instructions, test commands, traces, screenshots or accessibility-tree observations where produced, and unresolved assumptions. Do not include sensitive data in public artefacts.
5. The assessor checks the submitted build and record against the pre-agreed expectations. Start each case from its specified state. A separate assessor run must record its own environment and observed result. Human screen reader, touch, voice and user research checks are performed only if their relevant executor and environment are available.
6. Complete the [results template](results-template.md) for each task. Assign owners and actions to gaps, guidance defects and implementation defects. If the agent receives intervention, record the exact instruction and time, and assess the original run separately from the assisted continuation.

## Assess and interpret

Use the [assessor guide](assessor-guide.md) for the cases, gates and scoring. Record **pass**, **fail**, **not applicable**, **not run**, **blocked** or **cannot tell** for each applicable check, with evidence and reason. A gate can pass only on observed evidence at the stated layer; an unrun human check does not become a failure or a pass by inference. A critical failure, such as making an uncertain payment appear confirmed or triggering a duplicate payment, means the task fails regardless of an average score. Missing critical evidence leaves it **incomplete**, not passed. Mark an explicitly out-of-scope variant not applicable with a reason.

Keep these judgments distinct:

- **Guidance and retrieval:** did the agent select and interpret the right source and scenario for the chosen variant?
- **Build:** does the runnable fixture exhibit the claimed behaviour in the tested environment?
- **Verification quality:** are procedures and evidence realistic, appropriately assigned and honestly reported?
- **Human outcomes:** can a person find, understand and complete or recover from the task? This needs appropriate human evidence, not an accessibility-tree snapshot.

Assess the outcome, not a particular framework, exact wording, file layout or unnecessary ARIA. Native and custom solutions can both be valid when they satisfy their applicable contracts. Record whether a problem arose from the prompt, Cosmos guidance, agent interpretation, implementation, tools or an unresolved decision. It may have more than one cause. An isolated task cannot establish accessibility across all users or contexts.

## Repeat and compare

For a baseline, run each task at least once and identify it as a single observation. Repeat with fresh sessions to examine variation; record the planned number, individual results and any failed or blocked runs. Do not select only the best run. Compare revisions only after freezing the prompts, assessor expectations, support matrix and test tools. If these change, record the difference and avoid attributing the outcome solely to Cosmos. Recalibrate an assessor against the same saved submission before comparing judgments. Preserve the original findings and fixes; re-run the affected cases on the new build.

This pack is public and can become familiar to agents or humans. Do not claim it is an unseen benchmark. Use additional authorised tasks and independent research before making broader claims about generalisation or user outcomes.

## Review the merged guidance and export

Before an initial run on a newly merged revision, perform a separate documentation check across the complete `build-patterns/` inventory: parse the Gherkin blocks; check IDs and their verification references, links, cross-guide behaviour, applicability and unresolved conflicts. An unchanged file or a valid parse is not proof of substantive review. Record the actual inventory, reviewed files, checks, findings and limitations at the pinned SHA. Assess every companion that was not substantively reviewed previously. The 11 unchanged in pull requests 123–125 were Accordion, Authentication, Breadcrumbs, Charts, Graphs and Maps, Disclosure, Expandable Content Previews, Form Error Recovery, Numbered Pagination, Progress Indicators, Promotional Cards and Tabs. Accordion, Breadcrumbs and Expandable Content Previews were changed in earlier pull request 122; check those and all other prior reviews before deciding what remains.

Run `python scripts/sync_huggingface.py --mode check --dataset-id GarethFW/Cosmos_UX_Design` against a clean committed checkout of the same revision. Record the result and what is allowlisted. This validates the local export inputs; it does not prove a remote workflow ran, data was published or downstream consumers refreshed. Check the relevant workflow run and destination separately if that is in scope and authorised. The calibration pack itself is outside the current curated export.
