---
title: "Progress Indicators"
description: "Show whether a task is running, how far it has got when known, and what someone can do next."
---

# Progress Indicators

## Contents

- [Introduction](#introduction)
- [Markup](#markup)
- [Layout](#layout)
- [Behaviour](#behaviour)
- [Build this pattern](#build-this-pattern)
- [Testing Approach and ACT Scripts](#testing-approach-and-act-scripts)
- [Sources](#sources)

## Introduction

Use progress for work that takes time, such as uploading a file. Show a measured value when the total and work done are known. Show an indeterminate state when they are unknown. A short status message can be enough for a brief wait. A list of steps in a journey has a different purpose and needs its own navigation and labels.

<span id="recommended-markup"></span>

## Markup

Use native `progress` for a passive bar and give it a visible associated label. Use `value` and a positive `max` for known progress. Omit `value` when progress is indeterminate. If a host needs a custom progress bar, give it a name and expose its range and value when known. For indeterminate progress omit `aria-valuenow`.

Keep status text and operable controls outside the progress bar. Use separate named buttons for cancel or retry. Choose a status region when the person needs a useful update without moving focus. Keep the progress display available to assistive technology through reading, with ordinary keyboard focus on the actions people can use.

<span id="recommended-layout"></span>

## Layout

Place the progress indicator close to the task it describes. Show the name and any useful amount in text so people can understand it without colour or motion. Keep the task status and available actions visible as text grows or the viewport narrows. Provide an understandable static treatment when the person requests reduced motion.

<span id="recommended-behaviour"></span>

## Behaviour

Keep the task name and stage clear. If the total becomes known, update the display and exposed value together. Announce meaningful changes such as the start, an important milestone, a delay, completion or failure. Avoid speaking every value change. Treat announcements and the current value as separate information.

Use the actual task result to confirm completion. If the work stalls or fails, explain what happened and offer the relevant retry, cancel or support action. Retain recoverable input where practical. If starting a task makes its original button unavailable, leave the person with a usable focus position and a way to find the feedback.

## Build this pattern

[Build Progress Indicators](build-patterns/Progress%20Indicators.md) using the prompt, acceptance scenarios and verification plan. Confirm the host variant and its supported inputs before implementation.

## Testing Approach and ACT Scripts

Use the [supplied Progress Indicator suite](qa/supplied/progress-indicator.md) with the [progress applicability notes](qa/Review.md#contradictions-and-applicability). The imported keyboard focus-stop expectation does not apply to the passive indicator. Test cancel and retry as separate controls.

The following IDs identify Cosmos verification procedures. Record the tested variant, fixture, environment, observed result and evidence.

| Scenario | Check and evidence | Expected outcome |
| --- | --- | --- |
| PROGRESS-01 | Inspect known progress. Browser and screen reader. Record the value, range and label separately from status announcements. | The visible and exposed progress both reflect 2 of 4 and the task name remains available. |
| PROGRESS-02 | Switch from unknown to known progress. Browser and screen reader. Capture accessibility-tree states and observed messages. | The initial state conveys that work is running without a false percentage and the later state exposes the correct value. |
| PROGRESS-03 | Keep focus for operable controls. Keyboard and screen reader. Record reading order and focus targets independently. | The passive indicator adds no Tab stop, its information is discoverable in reading order and Cancel is reachable. |
| PROGRESS-04 | Handle failure and retry. Controlled fixture. Log task status transitions and listen for duplicate announcements. | The feedback reports failure and a useful next action, then reports the actual retry and final outcome. |
| PROGRESS-05 | Read progress with reduced motion. Human technical review. Record each display case and the observable task state. | The status and available actions remain perceivable and no essential information depends on the animation. |

## Sources

- [HTML Living Standard progress element](https://html.spec.whatwg.org/multipage/form-elements.html#the-progress-element)
- [WAI-ARIA progressbar role](https://www.w3.org/TR/wai-aria-1.2/#progressbar)
- [W3C Understanding Status Messages](https://www.w3.org/WAI/WCAG22/Understanding/status-messages.html)
