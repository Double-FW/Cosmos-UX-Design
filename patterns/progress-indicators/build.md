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

Use progress for work that takes time, such as uploading a file. Show a measured value when the total and work done are known. Show an indeterminate state when they are unknown. A short status message can be enough for a brief wait. A list of steps in a journey has a different purpose and needs its own navigation and labels. A bounded measurement is not task progress. Specify measured or indeterminate progress, loading text, decorative spinner or skeleton depending on the task.

Confirm the relevant variants, host constraints, browsers, input modes and supported assistive technology. Fill in the [Component Semantics Contract](https://github.com/Double-FW/Cosmos-UX-Design/blob/main/contracts/Component%20Semantics%20Contract.md#contract-template) for each variant and attach evidence from the rendered interface.

Use native `progress` for a passive bar and give it a visible associated label. Use `value` and a positive `max` for known progress. Omit `value` when progress is indeterminate. If a host needs a custom progress bar, give it a name and expose its range and value when known. For indeterminate progress omit `aria-valuenow`.

Keep status text and operable controls outside the progress bar. Use separate named buttons for cancel or retry. Choose a status region when the person needs a useful update without moving focus. Keep the progress display available to assistive technology through reading, with ordinary keyboard focus on the actions people can use.

Keep the task name and stage clear. If the total becomes known, update the display and exposed value together. Announce meaningful changes such as the start, an important milestone, a delay, completion or failure. Avoid speaking every value change. Treat announcements and the current value as separate information.

Use the actual task result to confirm completion. If the work stalls or fails, explain what happened and offer the relevant retry, cancel or support action. Retain recoverable input where practical. If starting a task makes its original button unavailable, leave the person with a usable focus position and a way to find the feedback.

For a spinner or skeleton, use visible task-specific loading feedback with a single appropriate status region that exists before updates. Keep decorative shapes out of the accessibility tree and Tab order, never put working controls inside a hidden placeholder, and provide a static alternative under reduced motion. If assembling a region, scope busy state to that region, keep status outside it and clear busy when actual results, empty, failed or cancelled state is ready. Keep headings and valid controls available. Retain existing valid content and focus during refresh where practical, and do not allow stale request results to settle a newer request. Keep input, recovery and truthful status available.

For a step indicator, use the ordered stage and current-step contract rather than passive measured-progress semantics. Verify conditional routes and the distinction between step navigation and display.

Use the applicable local checks for meter. Distinguish passive presentation from interactive controls and apply imported suites only to their actual variants.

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

  @PROGRESS-06
  Scenario: Identify independent loading states
    Given two named independent operations have unknown duration and decorative spinners
    When both start and the person reads their feedback and navigates with the keyboard in normal and reduced motion
    Then each task has truthful identifiable loading feedback
    And neither invents a percentage or adds a focus stop or duplicate announcement

  @PROGRESS-07
  Scenario: Replace a decorative skeleton with real content
    Given a named region uses a skeleton while requesting content and a status outside its busy region
    When the person inspects the loading state by keyboard and screen reader, then the request succeeds
    Then the skeleton is not exposed or focusable and the heading and loading text are available
    And the actual content replaces the skeleton and the scoped busy state clears
    And reduced motion retains the same feedback without requiring animation

  @PROGRESS-08
  Scenario: Retain orientation during overlapping refreshes
    Given an existing populated region has a focused control and supports asynchronous refresh
    When the person requests a refresh and a newer request, then the older result arrives first
    Then valid content and focus remain available where practical or a logical focus alternative is provided
    And the obsolete result cannot settle the newer request or replace its content

  @PROGRESS-09
  Scenario: Settle a loading placeholder on empty, failure, cancellation and retry
    Given a region uses skeleton loading and a controlled fixture can return empty results, fail or be cancelled where available
    When each applicable outcome occurs separately and the person retries after failure
    Then pending visuals and busy state clear on each settled outcome
    And the actual empty, failure and cancellation states are distinct
    And recoverable inputs and available next actions remain accessible
    And retry reports its actual result

  @PROGRESS-10
  Scenario: Identify current stage without unintended navigation
    Given a staged process has a current step and may have unknown total or revisitable steps
    When the person reads the indicator, advances and returns through permitted controls, then changes a branch
    Then current state and labels match the actual route, without fabricated total or percentage
    And passive markers add no Tab stops, permitted links work and orientation remains available at reflow

  @PROGRESS-11
  Scenario: Read a bounded measurement independently of task progress
    Given a labelled meter has known minimum and maximum, current quantity and a meaningful threshold, and a missing reading can be simulated
    When the person reads the measurement, crosses a threshold and encounters unavailable data
    Then the value, scale, units and threshold meaning remain accessible without colour or assuming task completion
    And the passive meter adds no tab stop and missing or stale data is explicitly distinguished from zero
```

## Retrieval pack

- [Owning guide and layout](guide.md#layout)
- [Loading feedback and spinners](guide.md#loading-feedback-and-spinners)
- [Skeleton placeholders](guide.md#skeleton-placeholders)
- [Updating existing content and recovery](guide.md#updating-existing-content-and-recovery)
- [Relevant Cosmos checks](guide.md#testing-approach-and-act-scripts)
- [Notifications and Status Messages](../notifications-and-status-messages/guide.md)
- [Motion and Animation](../../practices/motion-and-animation.md)
- [Dynamic Content status messages](../../practices/dynamic-content.md#status-messages)

- [Step indicators](guide.md#step-indicators)

- [Meter](guide.md#meter)

## Verification and acceptance

Use the [supplied Progress Indicator suite](../../qa/supplied/progress-indicator.md) with the [progress applicability notes](../../qa/Review.md#contradictions-and-applicability). The imported keyboard focus-stop expectation does not apply to the passive indicator. Test cancel and retry as separate controls. The passive progress indicator suite does not apply to step indicators; use the local PROGRESS-10 procedure for that variant.

| Scenario | Verification and evidence |
| --- | --- |
| PROGRESS-01 | Browser and screen reader. Record the value, range and label separately from status announcements. |
| PROGRESS-02 | Browser and screen reader. Capture accessibility-tree states and observed messages. |
| PROGRESS-03 | Keyboard and screen reader. Record reading order and focus targets independently. |
| PROGRESS-04 | Controlled fixture. Log task status transitions and listen for duplicate announcements. |
| PROGRESS-05 | Human technical review. Record each display case and the observable task state. |
| PROGRESS-06 | Browser and screen reader, concurrent controlled operations; record task identity, status announcements, focus and motion settings. |
| PROGRESS-07 | Inspect keyboard order, accessibility tree, visual skeleton, scoped busy state and actual result in normal and reduced motion. |
| PROGRESS-08 | Controlled overlapping request fixture; record result order, content identity, focus before/during/after and current task state. |
| PROGRESS-09 | Controlled empty, failed, cancelled (if supported) and retry fixtures; record distinct feedback, pending/busy state, retained input and recovery action. |
| PROGRESS-10 | Test fixed and conditional sequences, passive and navigable variants, keyboard, screen reader, non-colour cues and reflow. [Guide procedure and expected result](guide.md#progress-10) |
| PROGRESS-11 | Inspect native or custom meter semantics, valid bounds, unit text, threshold and missing data, screen reader, forced colours, reflow and update feedback. [Guide procedure and expected result](guide.md#progress-11) |

For each applicable scenario record the host build, fixture, expected and observed outcome, and evidence. Record exclusions and incomplete checks with a reason.
