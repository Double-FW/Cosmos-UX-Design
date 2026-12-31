---
title: "Progress Indicators"
description: "Show whether work is running, how far it has got when known, and when content is ready, including loading feedback and skeleton placeholders."
---

# Progress Indicators

Also known as **Progress and Loading Indicators**: the shared pattern for measured and indeterminate progress, loading feedback, spinners and skeleton placeholders.

## Contents

- [Introduction](#introduction)
- [Markup](#markup)
- [Layout](#layout)
- [Behaviour](#behaviour)
  - [Meter](#meter)
  - [Step indicators](#step-indicators)
  - [Loading feedback and spinners](#loading-feedback-and-spinners)
  - [Skeleton placeholders](#skeleton-placeholders)
  - [Updating existing content and recovery](#updating-existing-content-and-recovery)
- [Build this pattern](#build-this-pattern)
- [Testing Approach and ACT Scripts](#testing-approach-and-act-scripts)
- [Sources](#sources)

## Introduction

Use progress for work that takes time, such as uploading a file. Show a measured value when the total and work done are known. Show an indeterminate state when they are unknown. A short status message can be enough for a brief wait. A list of steps in a journey has a different purpose and needs its own navigation and labels. A meter or gauge showing a bounded measurement, such as storage used or a quality score, is not progress through a task. A visual gauge used for task completion belongs here; the measurement variant does not.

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

### Loading feedback and spinners

Use visible, task-specific status text, for example ‘Loading search results’. A spinner or other indeterminate motion is an optional visual reinforcement, not a measured value or a second announcement. Follow the [spinner icon guidance](../../practices/icons.md#spinner-icon): hide a decorative spinner from the accessibility tree, make its motion optional and keep the text status available. Do not add a keyboard stop or change a control's accessible name merely to announce loading.

Create the status region before the update (for example, an existing element with `role="status"`). Announce the meaningful transition once, not a stream of animation frames, elapsed seconds or duplicate messages. Do not invent a percentage or time remaining. If an accurate value becomes known, switch to measured progress without losing the task identity. Where several tasks run simultaneously, associate feedback with the relevant task rather than presenting an unlabelled global spinner. Never present a successful result until the operation has actually succeeded.

### Skeleton placeholders

Use a skeleton when it helps people understand that the layout of a region is being prepared. It is a visual representation of structure, not actual content, progress completion or an interactive control. Use non-interactive decorative shapes with `aria-hidden="true"` on their decorative container. Do not include focusable controls, dummy headings, placeholder links or meaningful content inside that hidden container. Keep the real region's heading and independently usable controls outside it. Use the [visibility guidance](../../practices/visually-hidden-content.md#hide-content-from-assistive-technology-only) to distinguish decorative placeholders from meaningful text that must remain available to assistive technology.

Provide visible loading text and a single appropriate status region outside the skeleton and outside the busy content region. Where a region is being assembled or replaced as a group, set `aria-busy="true"` on that region while the update is incomplete and clear it once the real content or an error/empty state is ready. Do not mark the entire page busy if only one region is updating. Busy state is not a substitute for the loading message and must not indefinitely suppress important feedback.

Keep placeholders static when reduced motion is requested; do not require shimmering or motion to convey that content is loading. Size the placeholders to minimise avoidable layout movement but do not conceal text or imply that the final content is already present. Replace the skeleton with the actual content as soon as it is ready, or with the real empty or failure state. Never leave an indefinite skeleton without a recovery route when the operation has stalled or failed.

The following is an illustrative initial loading state. The host must replace the decorative shapes with actual results and set the busy region to false when the operation settles, then update the status once. It does not simulate a request or imply that completion has occurred.

```html
<section aria-labelledby="results-title">
  <h2 id="results-title">Search results</h2>
  <p id="results-status" role="status">Loading search results…</p>
  <div id="results" aria-busy="true">
    <div class="skeleton" aria-hidden="true">
      <div class="placeholder-row"></div>
      <div class="placeholder-row"></div>
    </div>
  </div>
</section>
```

### Updating existing content and recovery

When refreshing a populated region, retain content and operable controls that are still valid where practical. Clearly identify stale content if it is still shown. Do not overlay real focusable content with a hidden skeleton or remove a focused element without a logical alternative. If a replacement is necessary, manage focus deliberately and announce the meaningful change without automatically moving focus on every update. If multiple requests overlap, only the result for the current request should settle its status, busy state and displayed content.

On completion, show actual results or a distinct truthful empty state. On failure or cancellation, remove the pending indicator, clear busy state, retain recoverable inputs and explain the available next action. If retry starts another request, restore the appropriate loading state and report its actual outcome. Use [persistent inline feedback](../notifications-and-status-messages/guide.md#persistent-inline-feedback) for information someone must be able to return to. Do not announce the same outcome separately from every decorative or component-level indicator.

### Step indicators

Use a step indicator to orient someone within an ordered process; it represents the current stage, not an operation's measured completion. Use meaningful step labels and an ordered list for known sequences. Identify the current step visibly and with an appropriate programmatic state, such as `aria-current="step"` on the current list item or link. Distinguish completed, current and upcoming or blocked steps through text and not colour, icons or position alone. When an accurate count is useful, show the current step and total in text; if branching makes the total unknown, show the actual current stage without an invented number or percentage. Keep the current view's main heading clear regardless of the indicator.

A passive indicator has no additional Tab stops and is not a progressbar, tablist or set of buttons. If revisiting steps is permitted, use named links for real destinations or appropriate controls for in-place actions, preserve valid answers and clearly distinguish which stages are actionable. Do not link to unreachable steps. Provide primary Continue and Back actions independently of the indicator. After route or branch changes update labels and current state together, make the new view identifiable and avoid redundant announcements. At narrow width or large text size, a concise current-stage description may complement or replace the visual track while retaining essential orientation and navigation. Follow [Multi-step journeys](../../journeys/saving-and-resuming-a-task/guide.md#multi-step-journeys) for the task contract and [Task lists](../../journeys/saving-and-resuming-a-task/guide.md#task-lists) for distinct, independently completed tasks.

### Meter

A meter shows a scalar measurement within a meaningful bounded scale, such as storage used out of capacity. It is not progress towards task completion, a rating input or an adjustable control. Prefer a labelled native HTML meter with a valid minimum, maximum and current value; for a custom passive meter expose an equivalent meter role, name, valid range and current value, with readable value text including units when needed. Use visible text stating the value, units and scale (for example “60 of 100 GB used”); do not infer a percentage or progress state from a visual gauge alone. If thresholds or optimum regions matter, explain their domain meaning in text and use non-colour cues. Do not rely on the implementation to expose threshold semantics consistently; inspect the actual rendered result.

Do not add a tab stop to passive measurement. Distinguish an unavailable or stale reading from zero, and do not clamp an out-of-range datum into a misleading value. Explain invalid or unavailable readings and offer the appropriate recovery or source details. If updates matter to a task, provide scoped, meaningful feedback using [Notifications and Status Messages](../notifications-and-status-messages/guide.md); do not announce every sampling tick. Test scale bounds, measurement units, threshold meaning, unavailable and stale data, reflow and forced colours, alongside real screen-reader reading. If people need to set the value, use the relevant input contract rather than a meter.

## Build this pattern

[Build Progress Indicators](build.md) using the prompt, acceptance scenarios and verification plan. Confirm the host variant and its supported inputs before implementation.

## Testing Approach and ACT Scripts

Use the [supplied Progress Indicator suite](../../qa/supplied/progress-indicator.md) with the [progress applicability notes](../../qa/Review.md#contradictions-and-applicability). The imported keyboard focus-stop expectation does not apply to the passive indicator. Test cancel and retry as separate controls. The passive progress indicator suite does not apply to step indicators; use the local PROGRESS-10 procedure for that variant.

The following IDs identify Cosmos verification procedures. Record the tested variant, fixture, environment, observed result and evidence.

| Scenario | Check and evidence | Expected outcome |
| --- | --- | --- |
| PROGRESS-01 | Inspect known progress. Browser and screen reader. Record the value, range and label separately from status announcements. | The visible and exposed progress both reflect 2 of 4 and the task name remains available. |
| PROGRESS-02 | Switch from unknown to known progress. Browser and screen reader. Capture accessibility-tree states and observed messages. | The initial state conveys that work is running without a false percentage and the later state exposes the correct value. |
| PROGRESS-03 | Keep focus for operable controls. Keyboard and screen reader. Record reading order and focus targets independently. | The passive indicator adds no Tab stop, its information is discoverable in reading order and Cancel is reachable. |
| PROGRESS-04 | Handle failure and retry. Controlled fixture. Log task status transitions and listen for duplicate announcements. | The feedback reports failure and a useful next action, then reports the actual retry and final outcome. |
| PROGRESS-05 | Read progress with reduced motion. Human technical review. Record each display case and the observable task state. | The status and available actions remain perceivable and no essential information depends on the animation. |
| PROGRESS-06 | Start two independent unknown-duration operations; observe visible status, accessibility tree, focus and announcements with and without motion. | Each task has identifiable truthful feedback, a decorative spinner adds no focus stop or duplicate announcement, and neither invents a percentage. |
| PROGRESS-07 | Load a region with a skeleton; inspect its accessibility tree and keyboard order, then complete the request; repeat with reduced motion. | Placeholder shapes are decorative and not focusable, the heading and loading text are available, busy is scoped to the region and clears when real content appears; static shapes convey the same state. |
| PROGRESS-08 | Refresh a populated region with focus inside it, then issue a newer overlapping request and complete the older one first. | Valid content and focus are retained where practical or a logical alternative is provided; the obsolete result cannot settle the newer request or replace its content. |
| PROGRESS-09 | Load skeleton-backed content, then separately trigger empty results, a failure, cancellation where available and retry. | Pending visuals and busy state clear on each settled outcome, actual empty/failure/cancel states remain distinct, useful next actions and recoverable inputs remain available, and retry reports its actual result. |
| <span id="progress-10"></span> PROGRESS-10 | Test fixed and conditional sequences, passive and navigable variants, keyboard, screen reader, non-colour cues and reflow. | The current step is exposed and accurate; the indicator never masquerades as measured progress or replaces usable navigation. |

### Meter checks

The supplied progress suite does not apply to passive bounded measurements.

| Method and action | Expected result |
| --- | --- |
| <span id="progress-11"></span> Inspect native or custom meter semantics, valid bounds, unit text, threshold and missing data, screen reader, forced colours, reflow and update feedback. | The measurement and its interpretation are available without misleading progress, colour-only thresholds or invented values. |

## Sources

- [W3C APG: Meter](https://www.w3.org/WAI/ARIA/apg/patterns/meter/) (informative)

- [USWDS: Step indicator](https://designsystem.digital.gov/components/step-indicator/)

- [HTML Living Standard progress element](https://html.spec.whatwg.org/multipage/form-elements.html#the-progress-element)
- [WAI-ARIA aria-busy state](https://www.w3.org/TR/wai-aria-1.2/#aria-busy)
- [WAI-ARIA progressbar role](https://www.w3.org/TR/wai-aria-1.2/#progressbar)
- [W3C Understanding Status Messages](https://www.w3.org/WAI/WCAG22/Understanding/status-messages.html)
