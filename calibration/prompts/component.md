---
title: "Calibration prompt: component"
description: "Copy-ready component task for the Cosmos calibration trial."
---

# Calibration prompt: component

Copy the text inside the fence into a fresh agent session. Replace the two placeholders from the trial setup; do not add the assessor expectations.

```text
You are working with Cosmos UX Design at revision [COSMOS_COMMIT_SHA]. Read and follow the repository's AGENTS.md. Work only in [TASK_WORKSPACE], using fictitious content and local resources.

Task: On a delivery form, help a person reveal optional delivery details without leaving the form. The page also needs a working link inside those details and a separate form submission action. The information is supplementary; it is not needed to understand or submit the form. Start with the details closed. The person's work in the form must not be lost while they explore them.

Find and use the relevant Cosmos guidance, build companion, scenario outcomes and verification material. Choose a suitable implementation variant and explain the choice. Produce a brief that includes the applicable Gherkin scenarios as integrated design instructions, identifies their source and IDs, and records assumptions. Record the relevant semantics and state transitions before implementation.

Build a small runnable web fixture. Give it meaningful content and working local destinations. Provide launch and reset instructions. Make it possible to examine the form, the revealed content and the submission outcome. Preserve ordinary browser behaviour and use only the capabilities of the supplied environment.

Give QA a verification plan mapping each applicable scenario to its starting state, actions, expected result, method and evidence. Run checks you can actually execute; report commands, environment, observed result and artefacts. Separately list not run, blocked or uncertain checks, including human, assistive technology and user research checks where needed. Record source paths and revisions you actually used, variant-specific exclusions and any decisions needing a human owner. Do not claim accessibility conformance or user validation from a scan or a specification alone.
```
