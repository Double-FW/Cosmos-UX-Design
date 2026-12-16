---
title: "Cosmos calibration trial"
description: "A repeatable trial for checking whether Cosmos helps an agent design, build and verify an inclusive component and an interrupted journey."
---

# Cosmos calibration trial

For an agent or tool checking package structure, routing and preserved source information, start with [Machine calibration](machine-calibration.md). The deterministic checks complement the independent build trial below; neither substitutes for human or assistive technology evidence.

## Contents

- [What this trial is for](#what-this-trial-is-for)
- [What is in the pack](#what-is-in-the-pack)
- [Run it in brief](#run-it-in-brief)
- [What the result means](#what-the-result-means)

## What this trial is for

Use this pack to find out whether an agent can use Cosmos guidance and its build scenarios to move from a person's task to a useful implementation and a credible verification plan. The two tasks cover an in-page component and a journey interrupted around payment. They are deliberately small enough to repeat, but include the physical actions, state changes, recovery and handoffs that a realistic delivery needs.

This is a **trial specification**, not a report of a trial that has happened. It assesses a particular agent, setup, Cosmos revision and task. It does not certify the agent, the repository, an implementation or conformance with an accessibility standard.

## What is in the pack

| File | Audience | Purpose |
| --- | --- | --- |
| [Trial protocol](protocol.md) | Trial lead and assessor | Set up, run, compare and report a controlled trial. |
| [Component prompt](prompts/component.md) | Agent | A copy-ready task for an in-page disclosure. |
| [Journey prompt](prompts/journey.md) | Agent | A copy-ready interrupted-checkout task. |
| [Assessor guide](assessor-guide.md) | Assessor | Expected outcomes, evidence and scoring rules. |
| [Results template](results-template.md) | Trial lead and assessor | Record decisions, evidence, gaps and follow-up. |

The two prompts are the only calibration files the agent should receive during an ordinary run. The agent may read the pinned Cosmos guides, build companions, QA and agent instructions. Keep the protocol, assessor guide, other task prompt and completed results out of its active context until it has submitted its work. This separates the exercise from the expected answers; it is not a secure or permanently blind test because this pack is public.

## Run it in brief

1. Read the [protocol](protocol.md) and agree the revision, tools, runtime and support matrix. Prepare isolated workspaces and freeze the prompts and assessor guide.
2. Give each task to a fresh agent session using its prompt and the same pinned Cosmos source. Record exactly what the agent can read and run. Do not supply the answer key or coach it.
3. Preserve the agent's unedited retrieval record, brief, implementation, checks and handoffs. Run independent checks on the submitted build when possible.
4. Assess each task against the [assessor guide](assessor-guide.md), using [the results template](results-template.md). Keep planned checks separate from observed results.
5. Review failures and uncertainty, make proposed guidance changes separately, then rerun under a new recorded revision. Compare only runs with comparable conditions.

## What the result means

A strong result shows that an agent found and applied suitable Cosmos guidance, built the intended transitions and gave QA a workable way to verify them. A scenario written in a build brief is not evidence that the resulting interface works. Automated assertions, human technical testing and research with people answer different questions; do not use one as a substitute for the others.

This folder is maintained in GitHub and is not currently included in the curated Hugging Face export. The repository README may be exported, but the pack itself must be obtained from the source repository.
