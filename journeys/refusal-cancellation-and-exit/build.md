---
title: "Build Refusal, Cancellation and Exit"
description: "Specify and verify the Refusal, Cancellation and Exit pattern in the host interface."
---

# Build Refusal, Cancellation and Exit

## Contents

- [Standalone build prompt](#standalone-build-prompt)
- [Retrieval pack](#retrieval-pack)
- [Verification and acceptance](#verification-and-acceptance)

## Standalone build prompt

Build Refusal, Cancellation and Exit to let people decline an offer, leave a task or cancel a service. Give people a way to decline an optional invitation, leave an unfinished task and cancel an ongoing service. Use wording that distinguishes these outcomes. ‘Leave application’ can mean saving a draft, while ‘Cancel subscription’ changes an ongoing arrangement.

Confirm the supported variants, inputs, content and service dependencies. Before coding complete the [component semantics contract](https://github.com/Double-FW/Cosmos-UX-Design/blob/main/contracts/Component%20Semantics%20Contract.md#contract-template). Record focus, reading order, state transitions, feedback, fallback and recovery. For a journey record each step, retained information and who owns the return route. Prefer native HTML when it supplies the required behaviour. Deliver the build, the contract reconciled with its rendered output, and evidence for each applicable scenario. Use the [Refusal, Cancellation and Exit matrix row](https://github.com/Double-FW/Cosmos-UX-Design/blob/main/testing-matrix/Design%20Patterns.md) to select additional checks.

For exit this page quickly, consent and cookie preferences, contact preferences, permission requests, apply the corresponding owning guidance and local checks. Verify the actual service state with synthetic fixtures and assess accessible decision and recovery outcomes; do not infer authority, permission or successful completion from a UI state.

Record the Cosmos commit SHA used when copying or adapting this prompt.

```gherkin
Feature: Refusal, Cancellation and Exit

  @REFUSAL-CANCELLATION-AND-EXIT-01
  Scenario: Find and use cancellation
    Given a customer can manage an existing service
    When the person follows the cancellation route using a keyboard or screen reader
    Then the route is findable and operable
    And any additional effort has a clear purpose and a usable route through it

  @REFUSAL-CANCELLATION-AND-EXIT-02
  Scenario: Respect refusal and return to the task
    Given an optional offer can be declined and the journey may show a confirmation dialog
    When the person declines the offer and returns to the task
    Then the refusal stays in effect while it applies
    When the person cancels or goes back from a confirmation dialog
    Then the task state is preserved and focus returns to a usable location

  @REFUSAL-CANCELLATION-AND-EXIT-03
  Scenario: Understand the outcome of cancellation
    Given a cancellation request can succeed, remain pending or fail
    When the service confirms cancellation
    Then the result and effective date are clear and confirmation remains available to revisit
    When the request fails or remains pending
    Then that state is distinguishable from success and the next step is available

  @REFUSAL-CANCELLATION-AND-EXIT-04
  Scenario: Leave sensitive content immediately
    Given a sensitive page offers a rapid exit and a neutral destination, with a partially completed form and an open overlay in separate runs
    When the person activates the exit by keyboard and separately touch, then repeats with scripts blocked and checks Back and restoration
    Then the current sensitive view is left without a blocking confirmation or save request and the destination is appropriate
    And actual residual history and session behaviour are recorded; no claim of erased traces, sign-out or completed cancellation is inferred

  @REFUSAL-CANCELLATION-AND-EXIT-05
  Scenario: Choose and withdraw optional storage preferences
    Given a service offers optional storage or processing choices and a settings route
    When the person refuses, reloads, selects a specific optional purpose, withdraws it and tries a failed save
    Then the notice and settings reflect the applied choice and the person can continue with the intended task
    And optional processing requiring permission does not occur without that permission and withdrawal has its stated effect

  @REFUSAL-CANCELLATION-AND-EXIT-06
  Scenario: Control contact purpose and channel
    Given a service has essential communications and optional messages by more than one channel
    When the person opts out of marketing, changes an accessible channel preference, unsubscribes and encounters a failed update
    Then the applied settings and synthetic delivery match the stated purpose and channel scope
    And essential messages are separate and verification or another consent does not silently opt the person into marketing

  @REFUSAL-CANCELLATION-AND-EXIT-07
  Scenario: Grant, refuse and revoke a scoped permission
    Given a feature offers an optional resource permission and a lower-access alternative
    When the person declines, uses the alternative, later grants limited access, revokes it in settings and returns
    Then the interface reflects the actual grant and its limitations, and unrelated work remains available
    And new resource access requiring permission is blocked after revocation and remaining effects are explained
```

## Retrieval pack

- [Markup](guide.md#markup) — which structure and relationships does the variant need?
- [Layout](guide.md#layout) — which visual states and reading order need to survive display changes?
- [Behaviour](guide.md#behaviour) — which transitions apply to this host?
- [Original example (historical)](https://github.com/Double-FW/Cosmos-UX-Design/blob/6195ccd6b7c30e7ebf35eef7357aaedd11f8e068/Refusal%2C%20Cancellation%20and%20Exit.md#reference-implementation) — inspect dependencies and starting state when translating the example.
- [Sources](guide.md#sources) — check the scope of each technical claim.

### Variant and interaction decisions

- [Show the route and the result](guide.md#show-the-route-and-the-result)
- [Compare the effort](guide.md#compare-the-effort)
- [Respect a refusal](guide.md#respect-a-refusal)

- [Exit this page quickly](guide.md#exit-this-page-quickly)
- [Consent and cookie preferences](../../practices/informed-choice-and-preferences.md#consent-and-cookie-preferences)
- [Contact preferences](../../practices/informed-choice-and-preferences.md#contact-preferences)
- [Permission requests](../../practices/informed-choice-and-preferences.md#permission-requests)

## Verification and acceptance

Verify optional refusal, stopping before commitment and stopping a service separately. Use a fixture that can return pending, failed and complete states and check whether the person can prove the outcome or recover. [QA applicability and review](../../qa/Review.md#contradictions-and-applicability).

Decline, cancel or leave without confirmation side effects and verify cancellation state and return. Automated checks can collect Cancellation state and destination. For agent-assisted review retain before and after observations. Human judgement: Can the person find and complete refusal as readily as acceptance?

- `REFUSAL-CANCELLATION-AND-EXIT-01` · [Guide procedure and expected result](guide.md#refusal-cancellation-and-exit-01)
- `REFUSAL-CANCELLATION-AND-EXIT-02` · [Guide procedure and expected result](guide.md#refusal-cancellation-and-exit-02)
- `REFUSAL-CANCELLATION-AND-EXIT-03` · [Guide procedure and expected result](guide.md#refusal-cancellation-and-exit-03)

- `REFUSAL-CANCELLATION-AND-EXIT-04` · Use fictitious sensitive content. Test discoverability, overlay, zoom, no-script, degraded connectivity, destination, Back, restored session and unintended telemetry; review limitations with safeguarding owner. [Guide procedure and expected result](guide.md#refusal-cancellation-and-exit-04)
- `REFUSAL-CANCELLATION-AND-EXIT-05` · Inspect actual storage and requests in a synthetic fixture before choice, accept/refuse, purpose settings, reload, withdrawal, failed save, reflow and keyboard/screen reader. [Guide procedure and expected result](guide.md#refusal-cancellation-and-exit-05)
- `REFUSAL-CANCELLATION-AND-EXIT-06` · Use synthetic delivery logs; test purpose and channel combinations, changed address, unsubscribe, timing, partial or failed update, accessible alternative and retention. [Guide procedure and expected result](guide.md#refusal-cancellation-and-exit-06)
- `REFUSAL-CANCELLATION-AND-EXIT-07` · Test contextual prompting, native platform denial, dismissal, limited grant, expiry/revocation, settings return, actual resource calls and alternative route. [Guide procedure and expected result](guide.md#refusal-cancellation-and-exit-07)

Use the [manual and ACT procedures](guide.md#testing-approach-and-act-scripts) within their stated applicability. Record pass, fail, not applicable, not run or cannot tell for each outcome, with environment and evidence.
