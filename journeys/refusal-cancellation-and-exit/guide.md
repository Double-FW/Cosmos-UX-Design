---
title: "Refusal, Cancellation and Exit"
description: "Help people decline optional choices, leave a task or cancel an ongoing service."
---

# Refusal, Cancellation and Exit

## Contents

- [Introduction](#introduction)
- [Markup](#markup)
- [Layout](#layout)
- [Behaviour](#behaviour)
  - [Exit this page quickly](#exit-this-page-quickly)
  - [Review and withdraw choices](#review-and-withdraw-choices)
- [Build this pattern](#build-this-pattern)
- [Testing Approach and ACT Scripts](#testing-approach-and-act-scripts)
- [Sources](#sources)

## Introduction

Give people a way to decline an optional invitation, leave an unfinished task and cancel an ongoing service. Use wording that distinguishes these outcomes. ‘Leave application’ can mean saving a draft, while ‘Cancel subscription’ changes an ongoing arrangement.

Follow [Saving and Resuming a Task](../saving-and-resuming-a-task/guide.md) for draft states, resumption and recovery after an interruption.

<span id="recommended-markup"></span>

## Markup

Use links for exit destinations and buttons for actions such as confirming cancellation. Name each action so the person can tell what it affects.

<span id="recommended-layout"></span>

## Layout

Keep exit and cancellation routes visible near the task controls. Put any explanation of lost work or access near the action.

<span id="recommended-behaviour"></span>

## Behaviour

### Show the route and the result

Put the exit or cancellation route where people manage the task or service. Explain what will happen, when it takes effect and what the person can still access. If leaving may lose unsaved work, explain that consequence and offer a way to return to the task. Use a confirmation step when the consequence warrants one. Explain how to go back and keep a clear keyboard exit from any dialog. See [Modal Dialogs](../../patterns/modal-dialogs/guide.md) and [Call to Action](../../patterns/call-to-action/guide.md).

After cancellation, show what changed and when. Keep a confirmation or reference available to revisit. If cancellation fails or remains pending, say so and give a way to retry or get help. See [Notifications and Status Messages](../../patterns/notifications-and-status-messages/guide.md).

### Compare the effort

Compare starting and ending the service from equivalent starting points. Record screens, repeated decisions, waits, verification and channel changes. Keep necessary safeguards proportionate and explain them in context. If a channel change is necessary, provide an accessible route and explain who takes the request forward. See [Support, Escalation and Handoffs](../support-escalation-and-handoffs/guide.md).

### Respect a refusal

When someone declines an optional invitation, carry that decision forward while it applies. Keep any optional alternative offer easy to pass so it does not interrupt the exit. If circumstances change and a new decision is genuinely needed, explain the change before asking again.

### Exit this page quickly

Use a rapid exit for a sensitive service where someone may need to stop displaying the current content immediately, such as a person using a shared device who cannot safely remain on the page. This is not ordinary task cancellation or a guarantee of personal safety. Agree the destination, access paths, retention and limitations with the responsible safeguarding and privacy owners and people with relevant lived experience. Use a neutral, low-risk destination appropriate to the service; avoid destination URLs or page titles that disclose the sensitive task.

Provide a prominent, consistently located, clearly named Exit this page link that is reachable with the keyboard, screen reader and touch, including at high zoom, during form completion and when overlays are open on the sensitive route. Use a real link with a usable destination without scripts. Do not put a confirmation, data-saving request, sign-in, animation, analytics call or network-dependent intermediary ahead of navigation. Leave the current view in the same browsing context; opening a new tab alone leaves sensitive content on display. Any optional discreet shortcut must be documented, tested for conflicts with assistive technology and never the only route. Do not unexpectedly activate it during typing or keyboard navigation.

Agree the behaviour of history, browser cache, session restoration, drafts, notifications and shared devices. Where technically supported, reduce exposure of sensitive views and restore only authorised and appropriate content; do not claim to erase the browser history, network records, downloads, monitoring or all traces. A rapid exit must not secretly imply that a task has been cancelled, an account signed out, data deleted or an agent stopped. Make these distinct actions available where appropriate. Avoid exposing sensitive draft or exit details in telemetry, previews or notifications. Explain limitations in a discreet, accessible way before the person needs to leave, not in a blocking prompt on exit. Test the actual destination, browser Back and history restoration, degraded connectivity, scripts blocked and overlays with synthetic content only. Evaluate safety and residual exposure with the accountable owner separately.

### Review and withdraw choices

Apply the separate owning contracts for [Consent and cookie preferences](../../practices/informed-choice-and-preferences.md#consent-and-cookie-preferences), [Contact preferences](../../practices/informed-choice-and-preferences.md#contact-preferences) and [Permission requests](../../practices/informed-choice-and-preferences.md#permission-requests). Test refusal, revision and actual effects separately; these decisions neither cancel an account nor authorise agent actions. Use local checks 05–07.

<span id="reference-implementation"></span>

## Build this pattern

[Build Refusal, Cancellation and Exit from the prompt and acceptance scenarios](build.md).


### Worked example

A customer opens their subscription, chooses ‘Cancel subscription’ and reads when access will end. They can confirm or return to the subscription details. After confirmation, the subscription page shows the end date and a reference. Any offer to stay can be passed without losing the cancellation route.

## Testing Approach and ACT Scripts

Test the supported variants. Record the method, browser and assistive technology where relevant, and compare the observed result with the expected behaviour.

<span id="checkpoints-for-the-tester"></span>

| Method and action | Expected result |
| --- | --- |
| <span id="refusal-cancellation-and-exit-01"></span> Start where a customer manages the service and follow the cancellation route by keyboard and screen reader. Compare it with the route for starting the service. | The cancellation route is findable and operable. Any additional effort has a clear purpose and a usable route through it. |
| <span id="refusal-cancellation-and-exit-02"></span> Decline an optional offer, revisit the task, and cancel or go back from any confirmation dialog. | The refusal stays in effect while applicable. Going back preserves the task state and restores focus to a usable location. |
| <span id="refusal-cancellation-and-exit-03"></span> Complete cancellation, then test a failed or pending request. | The result and effective date are clear when confirmed. A failure or pending request is distinguishable and provides the next step. |
| <span id="refusal-cancellation-and-exit-04"></span> Use fictitious sensitive content. Test discoverability, overlay, zoom, no-script, degraded connectivity, destination, Back, restored session and unintended telemetry; review limitations with safeguarding owner. | The available exit leaves the sensitive view without unnecessary steps; residual exposure is documented, not assumed absent. |
| <span id="refusal-cancellation-and-exit-05"></span> Inspect actual storage and requests in a synthetic fixture before choice, accept/refuse, purpose settings, reload, withdrawal, failed save, reflow and keyboard/screen reader. | The shown choice and actual processing agree, including refusal and withdrawal; no consent inferred from dismissal. |
| <span id="refusal-cancellation-and-exit-06"></span> Use synthetic delivery logs; test purpose and channel combinations, changed address, unsubscribe, timing, partial or failed update, accessible alternative and retention. | Actual contact delivery matches the confirmed preferences, and optional choices remain independently revisitable. |
| <span id="refusal-cancellation-and-exit-07"></span> Test contextual prompting, native platform denial, dismissal, limited grant, expiry/revocation, settings return, actual resource calls and alternative route. | Only authorised access occurs, the applied state matches the platform, and refusal or withdrawal does not obstruct unrelated tasks. |

See [Alternatives to Deceptive Patterns](../../practices/alternatives-to-deceptive-patterns.md) for related journey checks.

### Related W3C ACT rules

Apply these proposed rules where their applicability conditions are met. Use the pattern checks above to verify behaviour and outcomes beyond their scope.

- [Button has non-empty accessible name (97a4e1)](../../qa/w3c-act/97a4e1.md)
- [Link has non-empty accessible name (c487ae)](../../qa/w3c-act/c487ae.md)

## Sources

- [GOV.UK: Exit this page](https://design-system.service.gov.uk/components/exit-this-page/) (safeguarding design example; not a guarantee of safety)

- [Cosmos: Alternatives to Deceptive Patterns](../../practices/alternatives-to-deceptive-patterns.md)
- [Cosmos: Saving and Resuming a Task](../saving-and-resuming-a-task/guide.md)
- [Button has non-empty accessible name (97a4e1)](https://www.w3.org/WAI/standards-guidelines/act/rules/97a4e1/proposed/)
- [Link has non-empty accessible name (c487ae)](https://www.w3.org/WAI/standards-guidelines/act/rules/c487ae/proposed/)
