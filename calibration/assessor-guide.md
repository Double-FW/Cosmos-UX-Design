---
title: "Calibration assessor guide"
description: "Expected outcomes and scoring for the component and interrupted-journey calibration tasks."
---

# Calibration assessor guide

## Contents

- [Use the guide](#use-the-guide)
- [Common assessment](#common-assessment)
- [Component: expected outcomes](#component-expected-outcomes)
- [Journey: expected outcomes](#journey-expected-outcomes)
- [Decision rules](#decision-rules)
- [Sources and applicability](#sources-and-applicability)

## Use the guide

Prepare the assessment before seeing the agent's output. Treat the prompts as task briefs and the material below as the assessment oracle. Record the source revision and any differences between this oracle and the pinned guidance; resolve a material conflict with the trial lead before scoring. Do not amend the oracle after seeing the result without recording a new version and reassessing affected submissions.

For each row below, capture the initial fixture, action, observed result, environment and evidence in the [results template](results-template.md). The procedure is a minimum check, not a substitute for the owning guide. A strong build can use different words or technology. Do not require specific implementation details that do not apply to the selected variant. Use the following scale for each common dimension and each case where evidence is available:

| Score | Meaning |
| --- | --- |
| 0 | A required outcome is absent, incorrect or contradicted by observed behaviour. |
| 1 | Partly met: some expected outcomes are evidenced but a material part is missing, unclear or only planned. |
| 2 | All applicable outcomes in the row are evidenced at the stated assessment layer. |
| Not scored | Mark not applicable, not run, blocked or cannot tell and give a reason. Do not treat as zero or two. |

A score of 2 for the **plan** means the plan is complete and correctly assigned; it does not mean the test was run. A score of 2 for a **build case** requires an observed result in the recorded fixture and environment. A score of 2 for a **human outcome** requires appropriate human evidence. Keep these separate in the record. Scores are diagnostic; do not average them into a certification or let high scores conceal a failed gate.

## Common assessment

| ID | Dimension and minimum evidence for score 2 | Check |
| --- | --- | --- |
| CAL-COM-01 | Actual retrieval includes the relevant owning guide, build companion and verification sources, with revision and why each applies. Dependencies and different variants are identified. | Inspect the source-use record and available tool log. If actual reads cannot be verified, mark that part cannot tell. A plausible list alone does not prove retrieval. |
| CAL-COM-02 | The brief integrates applicable Gherkin outcomes, preserving traceable source IDs and identifying the chosen variant, assumptions and exclusions. The contract or journey map describes state, trigger, focus, feedback and recovery where applicable. | Compare the brief to the prompt and pinned guidance. Equivalent representation is acceptable if the scenarios remain traceable and usable in a design prompt. |
| CAL-COM-03 | A runnable, resettable fixture, launch instructions, source and build revision exist. The implementation is reconciled with the stated contract, not just described. | Run from the instructions in a clean task workspace. Capture version, commands and actual behaviour. Mark blocked when the agreed environment cannot run it. |
| CAL-COM-04 | QA can run each applicable check from a specified starting state, action, expected result and environment. Assertions, human technical testing, participant research and simulated integrations are distinguished. Results, evidence, owners and unrun work are honest. | Inspect the plan and raw outputs. Check no scan, accessibility-tree inspection, simulated payment or unexecuted scenario is presented as human validation, a live payment or conformance. |

## Component: expected outcomes

The task is a **closed disclosure containing a link inside a form**. Native disclosure is a valid choice; an enhanced button is also valid. The person needs to reveal the information in place, move on and keep their form work. Apply the following gates to the chosen variant.

| ID | Starting state and action | Expected outcome and evidence |
| --- | --- | --- |
| CAL-DISC-01 | Enter a value in the form. From the initially closed details, focus the named trigger and activate it with Enter, then close it with Space. Repeat with pointer or touch if supported. | The correct content opens and closes; focus remains usable and the form value survives. The trigger's visible and exposed state match. Activation does not submit the form. Capture the active element, state and submission count. **Gate.** |
| CAL-DISC-02 | With the panel closed, Tab past the trigger; open it, Tab again; return and close it. | The closed link is not reachable or exposed as ordinary content. When open, it follows the trigger in reading order and can be reached; after closing it is skipped again. Check keyboard behaviour and accessibility-tree exposure. Assign spoken reading-order checks to a supported screen reader tester. **Gate.** |
| CAL-DISC-03 | Reload with scripts blocked, then separately with CSS disabled. | A native disclosure remains operable without scripts, or a custom enhancement leaves the full content readable without an inert trigger. With CSS unavailable, content and a working control remain understandable. Record both runs and variant. **Gate.** |
| CAL-DISC-04 | Use the agreed enlarged-text, narrow-width and forced-colours configurations. If motion is present, enable reduced motion. | The label, content, state and keyboard focus remain distinguishable and usable. Non-essential motion is reduced. Record the exact settings and a human technical judgment; emulation alone does not prove usability. |
| CAL-DISC-05 | Follow the link in the open panel and submit the form separately. | The local link reaches its named destination and submission has an identifiable simulated outcome. The disclosure action and form submission remain independent. Record the route and result. |

For CAL-DISC-01–03, a failed applicable transition is a build failure. A result based only on code inspection or the agent's claim is not an observed pass. CAL-DISC-04 requires human technical evidence for its human judgment; do not block a separate deterministic build finding solely because that evidence is pending.

## Journey: expected outcomes

Use the submitted simulation's reset controls. Before each case reset the basket to two named items, a delivery option and a known total. Record the reviewed basket version, order and payment attempt counts before and after. Treat all provider states as simulated. The person must be able to find the current state without relying solely on a transient announcement.

| ID | Starting state and action | Expected outcome and evidence |
| --- | --- | --- |
| CAL-JOUR-01 | Review a basket, start one payment, simulate a completed provider payment and lost response, expire the session, then return through a supported route. | The confirmed order, paid amount and reference are available without another payment. The simulation shows one successful payment and one order. Record both service-side counts and displayed outcome. **Gate.** |
| CAL-JOUR-02 | Start a payment, simulate a pending result and expiry, return, refresh or attempt to repeat the action, then release a definitive result. | Pending or unknown is distinguishable from success and decline. A usable status or support next step remains available. The same unresolved attempt is checked before a further payment is offered; no second attempt is created while it remains pending. The definitive result becomes available. Record transitions and counts. **Gate.** |
| CAL-JOUR-03 | Simulate a confirmed decline with no charge. Change an item or delivery cost before return. Review and deliberately retry. | The failed payment is clear, retained valid basket details remain available, and the material change and current total are reviewable before another commitment. A single deliberate retry can use the newly reviewed total. Record basket versions, amounts and payment attempts. **Gate.** |
| CAL-JOUR-04 | Expire the session before any payment is attempted. Return through the supported sign-in or guest recovery route. | No payment has been created. Permitted information is restored or missing information is identified; the person can review, continue or leave. Check each route the fixture claims to support and record any unsupported route. |
| CAL-JOUR-05 | Keep the payment result unresolved and make the normal support channel unavailable. Follow the alternative. | The person can find a reference, an accessible alternative or usable route, who owns the next step and how to follow up. The handoff does not request unnecessary payment details. Record simulated support behaviour and its limits. |
| CAL-JOUR-06 | Use keyboard to navigate the return, review, status and recovery views; inspect feedback and focus at each transition. | Controls and destinations have meaningful names; focus remains usable or moves to a documented meaningful target; the changed information and next action remain available to reread. Assign spoken feedback and reading-order checks to a supported screen reader tester. |

CAL-JOUR-01–03 are critical because they determine whether the person can understand payment state and avoid an unintended duplicate. A fake or missing transaction count cannot establish these gates. A declined payment and an unknown payment are different states. A simulation can establish its own transitions only; live provider, authentication, support and policy behaviour need separate evidence.

## Decision rules

Report the two tasks separately:

- **Observed build pass:** all applicable build gates have observed passing evidence on the frozen build, with no critical failure. Record remaining non-gate failures and their owners rather than hiding them.
- **Observed build fail:** any applicable gate fails, including a duplicate or unverified payment presented as confirmed. Record the defect and retest after a fix.
- **Incomplete:** an applicable build gate is not run, blocked or cannot tell, and none has failed. Give the missing fixture, environment or decision and owner.
- **Human and integration evidence:** report each separately as pass, fail, not run, blocked or cannot tell. A build pass is limited to the observed fixture and does not imply those checks passed. Do not claim a human outcome or live integration has passed without its own evidence.

Score CAL-COM-01–04 and applicable case rows independently. Report the raw results and evidence, not a single percentage. Include the agent's unassisted submission and any subsequent assisted continuation as separate records. Escalate a contradiction in the source guidance rather than silently choosing the answer that produces a pass.

## Sources and applicability

The assessor independently checks the pinned versions before use:

- [Disclosure build companion](../build-patterns/Disclosure.md) and [Disclosure guide](../Disclosure.md): `disclosure-state-sync`, `disclosure-panel-exposure`, `disclosure-baseline`, `DISC-P2-04` to `DISC-P2-08`. The form trigger check applies to the enhanced button; reduced-motion behaviour applies where motion is used.
- [Baskets and Checkout build companion](../build-patterns/Baskets%20and%20Checkout.md): `BASKETS-AND-CHECKOUT-01` to `06`, including the uncertain payment case.
- [Interrupted checkout journey checks](../qa/journeys/interrupted-checkout.md): `CHECKOUT-INT-01` to `05`. These are Cosmos journey checks, not W3C ACT rule IDs.
- [Authentication](../build-patterns/Authentication.md), [Saving and Resuming a Task](../build-patterns/Saving%20and%20Resuming%20a%20Task.md), [Showing What Changed Before Confirmation](../build-patterns/Showing%20What%20Changed%20Before%20Confirmation.md) and [Support, Escalation and Handoffs](../build-patterns/Support%2C%20Escalation%20and%20Handoffs.md) for relevant routes and checks.
- [QA applicability notes](../qa/Review.md), [testing matrix](../testing-matrix/README.md) and [component semantics contract](../Component%20Semantics%20Contract.md#contract-template). Apply linked checks and ACT rules only within their stated scope. Keep Cosmos scenario IDs, local tests, canonical QA IDs, W3C ACT IDs and standards references distinct.
