---
title: "Build Progress Indicators"
description: "Specify and verify Progress Indicators in the host interface."
---

# Build Progress Indicators

## Contents

- [Standalone build prompt](#standalone-build-prompt)
- [Retrieval pack](#retrieval-pack)
- [Verification and acceptance](#verification-and-acceptance)

## Standalone build prompt

Use progress for work that takes time, such as uploading a file. Show a measured value when the total and work done are known. Show an indeterminate state when they are unknown. A short status message can be enough for a brief wait. A list of steps in a journey has a different purpose and needs its own navigation and labels.

Confirm the relevant variants, host constraints, browsers, input modes and supported assistive technology. Fill in the [Component Semantics Contract](https://github.com/Double-FW/Cosmos-UX-Design/blob/main/Component%20Semantics%20Contract.md#contract-template) for each variant and attach evidence from the rendered interface.

Use native `progress` for a passive bar and give it a visible associated label. Use `value` and a positive `max` for known progress. Omit `value` when progress is indeterminate. If a host needs a custom progress bar, give it a name and expose its range and value when known. For indeterminate progress omit `aria-valuenow`.

Keep status text and operable controls outside the progress bar. Use separate named buttons for cancel or retry. Choose a status region when the person needs a useful update without moving focus. Keep the progress display available to assistive technology through reading, with ordinary keyboard focus on the actions people can use.

Keep the task name and stage clear. If the total becomes known, update the display and exposed value together. Announce meaningful changes such as the start, an important milestone, a delay, completion or failure. Avoid speaking every value change. Treat announcements and the current value as separate information.

Use the actual task result to confirm completion. If the work stalls or fails, explain what happened and offer the relevant retry, cancel or support action. Retain recoverable input where practical. If starting a task makes its original button unavailable, leave the person with a usable focus position and a way to find the feedback.

Record the Cosmos commit SHA used when copying or adapting this prompt.

```gherkin
Feature: Progress Indicators

  @PROGRESS-01
  Scenario: Inspect known progress
    Given a named upload has a known total of 4 items and has finished 1
    When the task completes one more item and the person reads the indicator with a screen reader
    Then the visible and exposed progress both reflect 2 of 4 and the task name remains available

  @PROGRESS-02
  Scenario: Switch from unknown to known progress
    Given an upload starts with an unknown total and later reports a total
    When the person reads before and after the total becomes known
    Then the initial state conveys that work is running without a false percentage and the later state exposes the correct value

  @PROGRESS-03
  Scenario: Keep focus for operable controls
    Given an upload is running and offers a separate Cancel button
    When the person navigates by Tab and then browses the indicator with a screen reader
    Then the passive indicator adds no Tab stop, its information is discoverable in reading order and Cancel is reachable

  @PROGRESS-04
  Scenario: Handle failure and retry
    Given a controlled upload can stop after an intermediate update and can be retried
    When the person observes the failure and activates Retry
    Then the feedback reports failure and a useful next action, then reports the actual retry and final outcome

  @PROGRESS-05
  Scenario: Read progress with reduced motion
    Given a waiting state uses optional animation and available text status
    When the person enables reduced motion, enlarges text and checks forced colours in separate runs
    Then the status and available actions remain perceivable and no essential information depends on the animation
```

## Retrieval pack

- [Owning guide and layout](../Progress%20Indicators.md#layout)
- [Relevant Cosmos checks](../Progress%20Indicators.md#testing-approach-and-act-scripts)
- [Notifications and Status Messages](../Notifications%20and%20Status%20Messages.md)
- [Motion and Animation](../Motion%20and%20Animation.md)
- [Dynamic Content status messages](../Dynamic%20Content.md#status-messages)

## Verification and acceptance

Use the [supplied Progress Indicator suite](../qa/supplied/progress-indicator.md) with the [progress applicability notes](../qa/Review.md#contradictions-and-applicability). The imported keyboard focus-stop expectation does not apply to the passive indicator. Test cancel and retry as separate controls.

| Scenario | Verification and evidence |
| --- | --- |
| PROGRESS-01 | Browser and screen reader. Record the value, range and label separately from status announcements. |
| PROGRESS-02 | Browser and screen reader. Capture accessibility-tree states and observed messages. |
| PROGRESS-03 | Keyboard and screen reader. Record reading order and focus targets independently. |
| PROGRESS-04 | Controlled fixture. Log task status transitions and listen for duplicate announcements. |
| PROGRESS-05 | Human technical review. Record each display case and the observable task state. |

For each applicable scenario record the host build, fixture, expected and observed outcome, and evidence. Record exclusions and incomplete checks with a reason.
