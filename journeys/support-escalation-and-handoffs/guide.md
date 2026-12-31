---
title: "Support, Escalation and Handoffs"
description: "Help people reach support, know who owns the next step and recover if a transfer fails."
---

# Support, Escalation and Handoffs

## Contents

- [Introduction](#introduction)
- [Markup](#markup)
- [Layout](#layout)
- [Behaviour](#behaviour)
  - [Task delegation](#task-delegation)
  - [Care signposting](#care-signposting)
- [Build this pattern](#build-this-pattern)
- [Testing Approach and ACT Scripts](#testing-approach-and-act-scripts)
- [Sources](#sources)

## Introduction

Give people a way to ask for help without repeating the barrier that stopped them. A link to support is only the first step. Check whether the person can reach a usable channel, explain the problem and get a response.

<span id="recommended-markup"></span>

## Markup

Use descriptive links for support destinations and labelled buttons for in-place actions. Put the request reference and next step in text.

<span id="recommended-layout"></span>

## Layout

### Make support findable and usable

Provide a clear support entry in a consistent place and a relevant link where a task can fail. Explain what each channel can help with, what information is needed and when people can expect a response. Where a usual channel is inaccessible or unavailable, provide an alternative people can use for the same issue. For example, provide a written route for someone who cannot use a phone. See [Global Navigation](../../patterns/global-navigation/guide.md) and [Forms](../../practices/forms.md).

<span id="recommended-behaviour"></span>

## Behaviour

### Carry the task across a handoff

Before transferring someone to a different team, system or channel, say who will handle it, what will happen next and how they can check progress. Carry forward relevant information already provided where appropriate. Explain what will be shared and give the person a reference they can use if they need to follow up.

Track whether the receiving team or service took ownership. If a transfer fails, keep the original request available and show a way to retry or continue. For an asynchronous handoff, keep the status and next step available in the task or in a [notification centre](../../patterns/notifications-and-status-messages/guide.md#notification-centre).

### Provide an escalation path

Show how to follow up when the issue remains unresolved. Let the person use their existing reference and provide a route that remains usable if the original channel or account is unavailable. Escalation works when a named team can act on the request and the person can tell where responsibility sits.

### Care signposting

Use care signposting when a healthcare service needs to communicate a clinically approved action, how quickly it is needed and where or whom to contact. This is a presentation and handoff contract, not a clinical decision rule. The responsible healthcare owner must approve and maintain the actual urgency categories, symptoms, timeframes, local contact details and escalation instructions. Use the [NHS care cards pattern](https://service-manual.nhs.uk/design-system/patterns/help-users-decide-when-and-where-to-get-care) as a specialist example in its own service context; do not copy its decision rules to other regions or services.

Provide a clear heading and prominent, readable instruction with the urgency, recommended action and contact or destination stated in words. Do not rely on colour, icon, shape, position or animation to communicate urgency. Keep the action and time-sensitive information next to each other, before secondary content, and available in reading order and at high zoom. Use descriptive links or named actions that lead to a verified, appropriate care route. Where the clinically approved route requires another channel, explain how to use it and offer clinically appropriate accessible alternatives where available; do not imply that a slower route is equivalent unless confirmed by the healthcare owner.

Do not insert unnecessary authentication, lengthy questionnaires, promotion, disclosure or agent conversation ahead of urgent instructions. For a tool that cannot establish a recommendation, clearly communicate the uncertainty and provide the approved safe fallback rather than guessing, falsely reassuring or claiming a clinical assessment. An agent must not independently change the approved urgency, suppress a material instruction or invent suitable alternatives. Distinguish signposting from a confirmed transfer or booking; indicate the actual outcome and recovery route if the service fails. Check all content, urgency and destinations with the accountable clinical owner before release and test comprehension and ability to act with the relevant users without relying only on visual inspection.

### Task delegation

Use task delegation when a person intentionally asks an agent or other authorised service to carry out bounded work on their behalf, including background work and transfers between agents. It is distinct from asking for information or handing a support request to another team. Before delegation, show the intended outcome, accountable service and named human owner, permitted actions and resources, data and sharing scope, duration or expiry, material costs and limits, what requires a further decision, and the available non-agent or human-supported route. Explain what will be retained or reused and how applicable saved information can be inspected, corrected or deleted. Let the person review, amend or decline the scope; do not derive authority from a generic permission, disclosure acknowledgement, inferred preference or the agent's own proposal.

Enforce the actual approved boundaries in the service before every action and across delegated services or agents. Check current authority, expiry and changes in scope, respect access and communication preferences and consider people affected who are not using the service. Require a valid specific approval or explicit standing authority covering protected actions such as external communication, sharing personal information, spending or deletion. For significant actions requiring approval, follow [Review before delegated action](../showing-what-changed-before-confirmation/guide.md#review-before-delegated-action); give adequate accessible time, identify the intended recipient and effects, and require a fresh decision after a material change. Do not let untrusted content expand authority. Keep a meaningful reference, current owner, known actions, pending decisions, estimates, accepted results, errors and uncertainty available in accessible persistent state. Show how to review progress and relevant evidence; do not invent completion.

Provide a discoverable, promptly operable Stop or revoke control; acknowledge the request separately from verified stopping. Prevent new actions within the agreed stop limit, reconcile work already under way, and identify what was completed, stopped, failed or remains uncertain. Explain actual undo, compensating action, handover and recovery limits; do not imply stopping reverses committed actions. Transfer the minimum appropriate context with authority, retain recoverable work and verify the receiving owner accepted it; allow an accessible route to take back control or use human support without repeating avoidable steps. Apply [LGIR+S criteria LGIRS-1.7, 1.8, 2.6–2.9](https://github.com/Double-FW/LGIR-S-Agentic-Experience-Principles/blob/main/SPECIFICATION.md#lgirs-2-6) as draft guidance. Test synthetic boundary, expired or revoked permission, changed target, delayed and partial operations, untrusted instructions, nested delegation and failure, including a seeded erroneous approval preview and relevant user evaluation. Record actual effects and human decisions; this is not evidence of agent conformance.

<span id="reference-implementation"></span>

## Build this pattern

[Build Support, Escalation and Handoffs from the prompt and acceptance scenarios](build.md).


### Worked example

A customer cannot complete an identity check. They use a written support form and receive a reference. Support transfers the request to the verification team and explains when the customer can expect an update. If the transfer fails, the support record stays available and the customer can follow up with the same reference.

## Testing Approach and ACT Scripts

Test the supported variants. Record the method, browser and assistive technology where relevant, and compare the observed result with the expected behaviour.

<span id="checkpoints-for-the-tester"></span>

| Method and action | Expected result |
| --- | --- |
| <span id="support-escalation-and-handoffs-01"></span> Start from a failed task and try to reach support with the available keyboard and screen reader routes. Repeat with the usual channel unavailable. | An accessible route can handle the same problem. The person can find any requirements and know what to expect. |
| <span id="support-escalation-and-handoffs-02"></span> Follow a request across a team or channel transfer. | The person knows who owns the next step and can use an existing reference. Relevant information carries forward where appropriate. |
| <span id="support-escalation-and-handoffs-03"></span> Simulate a failed transfer or no response within the stated time. Follow the retry or escalation route. | The original request remains available. The person can tell who to contact and can continue without starting the original task again. |
| <span id="support-escalation-and-handoffs-04"></span> Use synthetic clinically approved fixtures; test urgency text, reading order, alternative access and failed handoff. Clinical owner separately verifies rules, destinations and safe fallback. | The person can understand and act on the approved advice without relying on colour; clinical validity is not inferred from UI checks. |
| <span id="support-escalation-and-handoffs-05"></span> Use synthetic actions and event traces; test within/outside scope, expiry, stale approval, seeded wrong target, nested delegation, stop and partial effects, handoff, accessible decision time and comparable non-agent route. | Authority and actual effects agree; the person can inspect, decide, stop and recover without misleading success. |

See [Alternatives to Deceptive Patterns](../../practices/alternatives-to-deceptive-patterns.md) for related journey checks.

### Related W3C ACT rules

Apply these proposed rules where their applicability conditions are met. Use the pattern checks above to verify behaviour and outcomes beyond their scope.

- [Link has non-empty accessible name (c487ae)](../../qa/w3c-act/c487ae.md)
- [Form field has non-empty accessible name (e086e5)](../../qa/w3c-act/e086e5.md)

## Sources

- [Double-FW: LGIR+S Agentic Experience Principles](https://github.com/Double-FW/LGIR-S-Agentic-Experience-Principles/blob/main/SPECIFICATION.md) (candidate criteria)

- [NHS: Decide when and where to get care](https://service-manual.nhs.uk/design-system/patterns/help-users-decide-when-and-where-to-get-care)

- [Cosmos: Alternatives to Deceptive Patterns](../../practices/alternatives-to-deceptive-patterns.md)
- [Cosmos: Notification centre](../../patterns/notifications-and-status-messages/guide.md#notification-centre)
- [Link has non-empty accessible name (c487ae)](https://www.w3.org/WAI/standards-guidelines/act/rules/c487ae/proposed/)
- [Form field has non-empty accessible name (e086e5)](https://www.w3.org/WAI/standards-guidelines/act/rules/e086e5/proposed/)
