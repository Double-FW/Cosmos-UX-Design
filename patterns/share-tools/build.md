---
title: "Build Share Tools"
description: "Specify and verify the Share Tools pattern in the host interface."
---

# Build Share Tools

## Contents

- [Standalone build prompt](#standalone-build-prompt)
- [Retrieval pack](#retrieval-pack)
- [Verification and acceptance](#verification-and-acceptance)

## Standalone build prompt

Build Share Tools to let people share a page or copy its link. Help people pass on a page using a service they choose or by copying its link. A long row of sharing controls can slow someone navigating by keyboard, and an icon alone can be hard to identify. Keep the options easy to find and easy to bypass. A selectable page link is enough if people only need the address.

Confirm the supported variants, inputs, content and service dependencies. Before coding complete the [component semantics contract](https://github.com/Double-FW/Cosmos-UX-Design/blob/main/contracts/Component%20Semantics%20Contract.md#contract-template). Record focus, reading order, state transitions, feedback, fallback and recovery. For a journey record each step, retained information and who owns the return route. Prefer native HTML when it supplies the required behaviour. Deliver the build, the contract reconciled with its rendered output, and evidence for each applicable scenario. Use the [Share Tools matrix row](https://github.com/Double-FW/Cosmos-UX-Design/blob/main/testing-matrix/Design%20Patterns.md) to select additional checks.

Apply the applicable specialist contract and local verification for copy control, print. Distinguish observed outcomes from planned acceptance and keep product-specific permissions and dependencies explicit.

Record the Cosmos commit SHA used when copying or adapting this prompt.

```gherkin
Feature: Share Tools

  @SHARE-TOOLS-01
  Scenario: Choose a sharing destination
    Given a sharing group offers links to two distinct services
    When the person reads the group and chooses a service by keyboard, pointer or touch
    Then the group and links have clear names and any new tab is identified before activation
    And the chosen destination receives the intended page address

  @SHARE-TOOLS-02
  Scenario: Skip a sharing group
    Given a sharing group has a skip link and a usable control follows the group
    When the person tabs to Skip sharing and activates it
    Then the link is visible on focus and focus moves past that group
    When the person presses Tab again
    Then focus reaches the next control after the group

  @SHARE-TOOLS-03
  Scenario: Open sharing options
    Given an enhanced sharing panel is closed and its controls are hidden
    When the person activates its button
    Then the panel opens and the button exposes the expanded state

  @SHARE-TOOLS-04
  Scenario: Copy an address manually
    Given a sharing group displays the page address in a selectable field
    When the person focuses the field
    Then the clipboard is unchanged
    When the person selects and copies the field value using a keyboard shortcut or touch selection
    Then the full displayed address is available to paste

  @SHARE-TOOLS-05
  Scenario: Copy an address with the enhanced button
    Given a sharing group has a Copy link button and a manual copy route
    When the person activates Copy link and the clipboard write succeeds
    Then focus stays on the button and a success message confirms the copy
    When clipboard access is blocked and the person tries again
    Then visible and announced instructions explain how to copy the address manually

  @SHARE-TOOLS-06
  Scenario: Share without enhancement
    Given the baseline provides an ordinary service link and the shareable address
    When the person opens the page with scripts blocked
    Then the service link works and the address can be selected and copied manually
    And enhancement controls that cannot work are unavailable

  @SHARE-TOOLS-07
  Scenario: Use sharing tools in a changed layout
    Given the sharing group includes adjacent controls and visible keyboard focus styles
    When the person tabs through the tools
    Then labels, controls and focus remain visible
    And tools wrap without hiding content or changing the tab order

  @SHARE-TOOLS-08
  Scenario: Close sharing options
    Given an enhanced sharing panel is open and focus is inside
    When the person closes it using Close or Escape where supported
    Then focus returns to the opener and its state is collapsed
    And hidden controls leave keyboard and screen reader navigation
    And the person can reopen the panel or continue beyond it

  @SHARE-TOOLS-09
  Scenario: Copy a named value and recover from denied clipboard access
    Given a page has two different selectable non-sensitive values, including a multiline or punctuated value, with named copy controls
    When the person focuses without activation, copies each value and pastes into a test editor, then repeats with clipboard access denied
    Then the intended exact value is copied only on activation and feedback identifies the target after confirmed success
    And focus remains logical, failure is not reported as success and manual selection and copy remain usable

  @SHARE-TOOLS-10
  Scenario: Preview and print the intended content without exposing excluded data
    Given a printable view contains a labelled selected subset, applied filters and excluded content with a native print route or managed queue
    When the person reviews scope, opens print, checks settings and preview, cancels then retries where supported
    Then preview and output retain the intended meaningful content and omit excluded data, with settings and destination available through the supported platform
    And return preserves usable page state and the service does not claim completion without evidence
```

## Retrieval pack

- [Markup](guide.md#markup) — which structure and relationships does the variant need?
- [Layout](guide.md#layout) — which visual states and reading order need to survive display changes?
- [Behaviour](guide.md#behaviour) — which transitions apply to this host?
- [Original example (historical)](https://github.com/Double-FW/Cosmos-UX-Design/blob/6195ccd6b7c30e7ebf35eef7357aaedd11f8e068/Share%20Tools.md#reference-implementation) — inspect dependencies and starting state when translating the example.
- [Sources](guide.md#sources) — check the scope of each technical claim.

### Variant and interaction decisions

- [Bypass the tools](guide.md#bypass-the-tools)
- [Open a service or show more options](guide.md#open-a-service-or-show-more-options)
- [Copy the link](guide.md#copy-the-link)

- [Copy control](guide.md#copy-control)
- [Print](guide.md#print)

## Verification and acceptance

Run clipboard assertions only for the copy enhancement and exercise the ordinary link and manual copy baseline independently. With assistive technology, check that names identify the destination and feedback reports the actual result. [QA applicability and review](../../qa/Review.md#contradictions-and-applicability).

Test share and copy paths including cancelled sharing and blocked clipboard. Automated checks can collect Copied value and simulated clipboard rejection. For agent-assisted review retain before and after observations. Human judgement: Can the person distinguish share destinations and confirm the intended link was copied?

- `SHARE-TOOLS-01` · [Guide procedure and expected result](guide.md#share-tools-01)
- `SHARE-TOOLS-02` · [Guide procedure and expected result](guide.md#share-tools-02)
- `SHARE-TOOLS-03` · Open the panel, then close using Close and Escape in separate runs where supported; reopen and Tab onward.  [Guide procedure and expected result](guide.md#share-tools-03)
- `SHARE-TOOLS-04` · [Guide procedure and expected result](guide.md#share-tools-04)
- `SHARE-TOOLS-05` · [Guide procedure and expected result](guide.md#share-tools-05)
- `SHARE-TOOLS-06` · [Guide procedure and expected result](guide.md#share-tools-06)
- `SHARE-TOOLS-07` · Enable forced colours and Tab through; increase text size, then separately narrow the viewport.  [Guide procedure and expected result](guide.md#share-tools-07)

- `SHARE-TOOLS-08` · Use the verification sequence for `SHARE-TOOLS-03` above.

- `SHARE-TOOLS-09` · Paste synthetic values to verify precise scope, characters and line breaks; deny clipboard access, block scripts, test repeated activation, target change, keyboard, touch and screen reader. [Guide procedure and expected result](guide.md#share-tools-09)
- `SHARE-TOOLS-10` · Use synthetic scoped content including excluded data, test preview and representative output, native dialogue handoff, keyboard and screen reader, page breaks, greyscale, cancellation and unavailable print. [Guide procedure and expected result](guide.md#share-tools-10)

Use the [manual and ACT procedures](guide.md#testing-approach-and-act-scripts) within their stated applicability. Record pass, fail, not applicable, not run or cannot tell for each outcome, with environment and evidence.
