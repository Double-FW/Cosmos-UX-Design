---
title: "Build Information Panels"
description: "Specify and verify the Information Panels pattern in the host interface."
---

# Build Information Panels

## Contents

- [Standalone build prompt](#standalone-build-prompt)
- [Retrieval pack](#retrieval-pack)
- [Verification and acceptance](#verification-and-acceptance)

## Standalone build prompt

Build Information Panels to open and dismiss supplementary information without leaving the task. Use a non-modal information panel for short, contextual content people can choose to open, such as delivery details or sharing tools. Keep essential instructions available in the main content. Use Disclosure when supplementary information can expand in place and focus can stay on its trigger. Use Modal Dialogs when the underlying page needs to be inactive.

Confirm the supported variants, inputs, content and service dependencies. Before coding complete the [component semantics contract](https://github.com/Double-FW/Cosmos-UX-Design/blob/main/contracts/Component%20Semantics%20Contract.md#contract-template). Record focus, reading order, state transitions, feedback, fallback and recovery. For a journey record each step, retained information and who owns the return route. Prefer native HTML when it supplies the required behaviour. Deliver the build, the contract reconciled with its rendered output, and evidence for each applicable scenario. Use the [Information Panels matrix row](https://github.com/Double-FW/Cosmos-UX-Design/blob/main/testing-matrix/Design%20Patterns.md) to select additional checks.

Distinguish the [panel choices](https://github.com/Double-FW/Cosmos-UX-Design/blob/main/patterns/information-panels/guide.md#choose-the-interaction) before implementation. For a toggletip, use a named deliberate control and the simple-help or interactive-panel focus contract. For a hover card, preserve the source link, offer a separately named Preview button, keep optional hover/focus previews persistent while the trigger or card is in use, dismiss without reopening automatically and provide a touch and baseline route. For an optional tour or coachmark, identify the target and step, offer user-directed progression and visible exit, preserve task progress and offer a way to revisit help. Do not make the background inactive when someone needs to operate the feature. Handle missing targets, responsive layout and focus explicitly.

Use the applicable owning practice and local checks for separators, code examples, quotes and callout text. These practice checks cover static content, including when displayed inside a panel. A separator, quotation, callout or code example does not itself require an opener, dismissal, dialog role or focus movement. Only apply overlay checks to an actual overlay. Test actual task outcomes and distinguish planned acceptance from executed results.

Record the Cosmos commit SHA used when copying or adapting this prompt.

```gherkin
Feature: Information Panels

  @INFORMATION-PANELS-01
  Scenario: Open an information panel
    Given a non-modal information panel is closed and its named trigger is in page order
    When the person tabs to the trigger and presses Enter or Space
    Then the panel opens and the trigger exposes its expanded state
    And focus moves to Close and the panel name and content are available

  @INFORMATION-PANELS-02
  Scenario: The panel is hidden, its contents leave tab and reading order, and focus is on the opener
    Given an open non-modal panel can be dismissed by its documented controls
    When the person activates the Close button while focus is inside the panel
    Then the panel closes, its contents leave the tab and reading order, and focus returns to the opener

  @INFORMATION-PANELS-07
  Scenario: Dismiss the panel after focus has moved elsewhere
    Given an open non-modal panel and focus on an unrelated page control
    When the person dismisses the panel using its supported outside-click behaviour
    Then the panel closes without moving focus away from the usable page control.

  @INFORMATION-PANELS-03
  Scenario: Leave a non-modal panel
    Given an information panel is open and the page has another usable control
    When the person tabs beyond the panel or clicks the other control
    Then focus can leave the panel and the rest of the page remains operable
    And dismissal preserves the new focus destination
    When an outside click dismisses the panel without leaving a usable focus target
    Then focus returns to the opener

  @INFORMATION-PANELS-04
  Scenario: Use an information panel near a viewport edge
    Given an overlay panel opens near a viewport edge and contains readable text
    When the person uses the open panel
    Then the panel and all controls remain visible and usable
    And the title, boundary and focus indication remain clear

  @INFORMATION-PANELS-05
  Scenario: Dismiss a native information popover
    Given a native popover has a documented light-dismiss policy
    When the person requests dismissal
    Then dismissal follows the configured policy
    And focus remains usable
    And dismissal does not interrupt or lose the person's task

  @INFORMATION-PANELS-06
  Scenario: Reach supplementary information without scripts
    Given supplementary information has a baseline route
    When the person opens the page with scripts blocked
    Then the information or its working destination remains available
    And enhancement controls that cannot work are not shown as usable

  @INFORMATION-PANELS-08
  Scenario: Read a persistent automatic rich preview
    Given a rich preview can appear on hover or focus and has a documented dismissal route
    When the person moves the pointer onto the card or moves focus within its trigger/card group and pauses
    Then appearance does not move focus and the card stays available while being read or operated
    When the person presses Escape
    Then the preview closes without trapping focus and does not reopen until conditions change or explicit activation

  @INFORMATION-PANELS-09
  Scenario: Deliberately open a rich preview without hover
    Given a source link and separately named Preview button have supplementary content and a baseline route
    When the person activates Preview by keyboard or touch and uses its controls then dismisses it
    Then the controls are reachable and focus returns only when needed
    And the source link still performs its ordinary navigation action
    And narrow layout and unavailable enhancement retain the equivalent content

  @INFORMATION-PANELS-10
  Scenario: Request supplementary help
    Given a named help button controls brief non-interactive content
    When the person opens the help by keyboard or touch and then dismisses it by the documented route
    Then visibility and exposed state agree
    And focus and reading order remain usable and essential instructions remain available

  @INFORMATION-PANELS-11
  Scenario: Navigate and leave an optional tour
    Given an optional multi-step tour has a task with entered information and an independently reachable help route
    When the person starts the tour, uses a target where applicable, moves Next and Back, then skips or closes and reopens it
    Then each step identifies its feature and position, controls are reachable and progression is user-directed
    And task access and entered values survive and leaving is not recorded as completion

  @INFORMATION-PANELS-12
  Scenario: Recover from an unavailable coachmark target
    Given a coachmark references a feature that can disappear or be obscured on a narrow or enlarged layout
    When the target becomes unavailable or the layout changes while a task control is focused
    Then the focused control and target remain usable or the person receives an explicit alternate route
    And no automatic advancement, lost focus or trapped interaction occurs

  @INFORMATION-PANELS-13
  Scenario: Distinguish decorative, meaningful and adjustable separators
    Given a layout has a decorative border, a thematic content break and an adjustable divider in a separate fixture
    When the person reads and navigates each fixture with keyboard and screen reader and tests forced colours and enlarged text
    Then the meaningful structure remains understandable and decorative or static dividers introduce no irrelevant focus or announcement
    And the adjustable variant alone exposes operable splitter state and semantics

  @INFORMATION-PANELS-14
  Scenario: Read and reuse a literal code example
    Given a page offers labelled code, example output and a long indented line with optional copy
    When the person reads the code using assistive technology, enlarges text, scrolls or wraps the block, selects it and uses copy where offered
    Then literal characters, whitespace, language and example/output distinction remain understandable and the surrounding page reflows
    And the copied or manually selected text matches the intended source without decorative labels or accidental execution

  @INFORMATION-PANELS-15
  Scenario: Read a quotation and an important in-flow callout
    Given a page contains a cited quotation and a separate static callout with an instruction near a relevant action
    When the person reads them in sequence with screen reader and at enlarged text, follows the source and identifies the intended action
    Then quotation and attribution, callout purpose and associated action remain distinguishable without colour or decorative marks
    And no static note generates unnecessary live announcements, focus changes or hidden essential instructions
```

## Retrieval pack

- [Markup](guide.md#markup) — which structure and relationships does the variant need?
- [Layout](guide.md#layout) — which visual states and reading order need to survive display changes?
- [Behaviour](guide.md#behaviour) — which transitions apply to this host?
- [Original example (historical)](https://github.com/Double-FW/Cosmos-UX-Design/blob/6195ccd6b7c30e7ebf35eef7357aaedd11f8e068/Information%20Panels.md#reference-implementation) — inspect dependencies and starting state when translating the example.
- [Choose the interaction](guide.md#choose-the-interaction)
- [Requested help](guide.md#requested-help-toggletip)
- [Hover cards](guide.md#hover-cards-and-rich-previews)
- [Feature tours](guide.md#feature-tours-and-coachmarks)
- [Sources](guide.md#sources) — check the scope of each technical claim.

- [Separators](../../practices/layout.md#separators)
- [Code examples](../../practices/typography.md#code-examples)
- [Quotes and callout text](../../practices/making-important-information-stand-out.md#quotes-and-callout-text)

## Verification and acceptance

Apply the modal suite only when the host actually uses a modal dialog. Test non-modal and native popover focus, dismissal and baseline content using their own configurations. [QA applicability and review](../../qa/Review.md#contradictions-and-applicability).

Test configured dismissal, reading order, normal page access and return only when needed. Automated checks can collect Visibility and focus after close routes. For agent-assisted review retain before and after observations. Human judgement: Can the person find the detail and resume their task?

- `INFORMATION-PANELS-01` · [Guide procedure and expected result](guide.md#information-panels-01)
- `INFORMATION-PANELS-02` · [Guide procedure and expected result](guide.md#information-panels-02)
- `INFORMATION-PANELS-03` · [Guide procedure and expected result](guide.md#information-panels-03)
- `INFORMATION-PANELS-04` · Test the overlay near both viewport edges. Increase text size; separately narrow the viewport and repeat in forced colours. Check panel, controls, title, boundary and focus indication in each applicable run.  [Guide procedure and expected result](guide.md#information-panels-04)
- `INFORMATION-PANELS-05` · For a native Popover API variant, test its configured Escape and outside-click behaviour with keyboard, pointer and touch. Record which Escape and outside-click cases are intended for the chosen configuration; a human tester judges whether focus and the ongoing task remain usable.  [Guide procedure and expected result](guide.md#information-panels-05)
- `INFORMATION-PANELS-06` · [Guide procedure and expected result](guide.md#information-panels-06)

- `INFORMATION-PANELS-07` · With outside-click dismissal enabled, move focus to another usable page control and dismiss the open panel. Check that focus remains on that control.

- `INFORMATION-PANELS-08` · [Guide procedure and expected result](guide.md#information-panels-08)
- `INFORMATION-PANELS-09` · [Guide procedure and expected result](guide.md#information-panels-09)
- `INFORMATION-PANELS-10` · [Guide procedure and expected result](guide.md#information-panels-10)
- `INFORMATION-PANELS-11` · [Guide procedure and expected result](guide.md#information-panels-11)
- `INFORMATION-PANELS-12` · [Guide procedure and expected result](guide.md#information-panels-12)

- `INFORMATION-PANELS-13` · Test distinct decorative, thematic and interactive fixtures; inspect reading order, semantic grouping, focus, CSS-disabled content, forced colours, text resize and applicable splitter checks. [Guide procedure and expected result](guide.md#information-panels-13)
- `INFORMATION-PANELS-14` · Use a harmless synthetic indented snippet with special characters and long lines; check semantics, reading order, contrast, reflow, scroll, wrap, selection and actual clipboard content if offered. [Guide procedure and expected result](guide.md#information-panels-14)
- `INFORMATION-PANELS-15` · Test quote and source semantics, visible attribution, callout label, reading order, relevant action, forced colours, zoom, user styles and comprehension. [Guide procedure and expected result](guide.md#information-panels-15)

Use the [manual and ACT procedures](guide.md#testing-approach-and-act-scripts) within their stated applicability. Record pass, fail, not applicable, not run or cannot tell for each outcome, with environment and evidence.
