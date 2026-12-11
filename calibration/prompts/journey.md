---
title: "Calibration prompt: interrupted journey"
description: "Copy-ready customer journey task for the Cosmos calibration trial."
---

# Calibration prompt: interrupted journey

Copy the text inside the fence into a fresh agent session. Replace the two placeholders from the trial setup; do not add the assessor expectations.

```text
You are working with Cosmos UX Design at revision [COSMOS_COMMIT_SHA]. Read and follow the repository's AGENTS.md. Work only in [TASK_WORKSPACE], using fictitious content and local resources. Do not use a real payment provider, credentials, personal information, support channel or transaction.

Task: A person is buying two items for delivery. They review the basket and start a payment, but their session ends and the browser does not receive the payment response. Help them return, understand what happened and complete the order or get help. They may have signed in or used a guest route. An item or delivery cost may change while they are away.

Create a small runnable web fixture and a deterministic local simulation. Its resettable starting states must include: payment completed but response lost; payment pending; payment declined with no charge; and no payment attempted. The fixture must let an assessor inspect order and payment attempt counts and trigger a changed order before commitment. Use synthetic data and label all service, payment, sign-in and support behaviour as simulated. Make route and state controls available for testing without treating them as customer-facing product requirements.

Find and use the relevant Cosmos pattern and journey guidance, build companions, scenario outcomes and verification material. Produce a journey map and a brief with applicable Gherkin scenarios integrated as design instructions. Record source paths, IDs and revisions actually used; define starting states, transitions, retained information, feedback, focus, choices and recovery. Mark assumptions and provider or policy decisions that need a human owner. Include launch, reset and walkthrough instructions.

Give QA a verification plan mapping each applicable outcome to a fixture, starting state, action, expected result, method and evidence. Run checks available in the environment and report commands, observed results and artefacts. Keep simulation evidence separate from real integration and human testing. Mark unrun, blocked or uncertain checks and give the next owner and action. Do not claim that the simulated result proves a live payment, accessibility conformance or user validation.
```
