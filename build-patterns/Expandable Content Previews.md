---
title: "Build Expandable Content Previews"
description: "Specify and verify the Expandable Content Previews pattern in the host interface."
---

# Build Expandable Content Previews

## Contents

- [Standalone build prompt](#standalone-build-prompt)
- [Retrieval pack](#retrieval-pack)
- [Verification and acceptance](#verification-and-acceptance)

## Standalone build prompt

Build Expandable Content Previews to let people reveal more content and resume reading where the preview ended. Use an expandable preview when a short opening section helps people decide whether to read the rest of a long article. Place the preview in the main landmark so people can reach it using the page’s skip link. Keep essential instructions visible. Use Disclosure for supplementary information within a section, or Load More when the service fetches additional results on demand.

Confirm the supported variants, inputs, content and service dependencies. Before coding complete the [component semantics contract](https://github.com/Double-FW/Cosmos-UX-Design/blob/main/Component%20Semantics%20Contract.md#contract-template). Record focus, reading order, state transitions, feedback, fallback and recovery. For a journey record each step, retained information and who owns the return route. Prefer native HTML when it supplies the required behaviour. Deliver the build, the contract reconciled with its rendered output, and evidence for each applicable scenario. Use the [Expandable Content Previews matrix row](https://github.com/Double-FW/Cosmos-UX-Design/blob/main/testing-matrix/Design%20Patterns.md) to select additional checks.

Record the Cosmos commit SHA used when copying or adapting this prompt.

```gherkin
Feature: Expandable Content Previews

  @EXPANDABLE-CONTENT-PREVIEWS-01
  Scenario: Navigate a collapsed preview
    Given an enhanced preview is collapsed and has a visible link before its expansion button and a link in the hidden remainder
    When the person reads or tabs forward from the visible link
    Then the hidden remainder and its link are skipped
    And the expansion button identifies the content and exposes its collapsed state

  @EXPANDABLE-CONTENT-PREVIEWS-02
  Scenario: Reveal the rest of a preview
    Given an enhanced preview is collapsed with a continuation marker before the hidden remainder
    When the person activates its expansion button
    Then the remainder becomes visible and available to assistive technology
    And the button exposes its expanded state
    And focus moves to the visible continuation marker

  @EXPANDABLE-CONTENT-PREVIEWS-03
  Scenario: Collapse after reading
    Given the enhanced preview is expanded and its collapse button follows the revealed content
    When the person activates the collapse button
    Then focus remains on that button, whose name and state reflect the collapsed preview
    And the marker and remainder leave visual, reading and keyboard focus order

  @EXPANDABLE-CONTENT-PREVIEWS-04
  Scenario: Resize a focused preview boundary
    Given an enhanced preview uses a responsive cutoff and a link near it has focus
    When the person enlarges text or narrows the viewport
    Then the cutoff stays at a complete block without partly hiding text or controls
    And focused content stays visible until the person moves on
    And the expansion control and boundary remain usable

  @EXPANDABLE-CONTENT-PREVIEWS-05
  Scenario: Read the article when enhancement is unavailable
    Given the full article is available before the preview enhancement starts
    When the person opens the page with scripts blocked or the enhancement cannot initialise reliably
    Then the full article remains readable and no unusable expansion control is shown

  @EXPANDABLE-CONTENT-PREVIEWS-06
  Scenario: Continue reading after a preview
    Given an expanded preview has focus on its visible continuation marker
    When the person reads forward
    Then reading continues into the revealed content

  @EXPANDABLE-CONTENT-PREVIEWS-07
  Scenario: Tab from the continuation marker
    Given an expanded preview has focus on its visible continuation marker
    When the person presses Tab
    Then focus reaches its next interactive element or the collapse control
```

## Retrieval pack

- [Markup](../Expandable%20Content%20Previews.md#markup) — which structure and relationships does the variant need?
- [Layout](../Expandable%20Content%20Previews.md#layout) — which visual states and reading order need to survive display changes?
- [Behaviour](../Expandable%20Content%20Previews.md#behaviour) — which transitions apply to this host?
- [Original example (historical)](https://github.com/Double-FW/Cosmos-UX-Design/blob/6195ccd6b7c30e7ebf35eef7357aaedd11f8e068/Expandable%20Content%20Previews.md#reference-implementation) — inspect dependencies and starting state when translating the example.
- [Sources](../Expandable%20Content%20Previews.md#sources) — check the scope of each technical claim.

## Verification and acceptance

Reuse the disclosure state and exposure checks where both patterns agree. For a preview that moves focus, check the continuation target and collapse return separately. Use a screen reader to confirm where reading resumes. [QA applicability and review](../qa/Review.md#contradictions-and-applicability).

Start with a link on each side of the preview boundary. Check the collapsed reading and tab order, expand, inspect focus at the continuation marker, then collapse. Repeat with the supported screen reader. Resize while a link near a responsive boundary has focus; check forced colours and a separate run with CSS disabled. Block scripts and check the complete article remains available. Ask a reviewer whether the continuation marker makes the reading position clear.

- `EXPANDABLE-CONTENT-PREVIEWS-01` · [Guide procedure and expected result](../Expandable%20Content%20Previews.md#expandable-content-previews-01)
- `EXPANDABLE-CONTENT-PREVIEWS-02` · Activate the button, read forward from the continuation marker and then press Tab in the same fixture. Check that this subsequent Tab reaches the next interactive element or collapse control.  [Guide procedure and expected result](../Expandable%20Content%20Previews.md#expandable-content-previews-02)
- `EXPANDABLE-CONTENT-PREVIEWS-03` · [Guide procedure and expected result](../Expandable%20Content%20Previews.md#expandable-content-previews-03)
- `EXPANDABLE-CONTENT-PREVIEWS-04` · Enlarge text and narrow the viewport in separate runs with a link focused near the responsive boundary. Record the focused element and whether the control remains usable.  [Guide procedure and expected result](../Expandable%20Content%20Previews.md#expandable-content-previews-04)
- `EXPANDABLE-CONTENT-PREVIEWS-05` · [Guide procedure and expected result](../Expandable%20Content%20Previews.md#expandable-content-previews-05)

- `EXPANDABLE-CONTENT-PREVIEWS-06` · Use the verification sequence for `EXPANDABLE-CONTENT-PREVIEWS-02` above.

- `EXPANDABLE-CONTENT-PREVIEWS-07` · Use the verification sequence for `EXPANDABLE-CONTENT-PREVIEWS-02` above.

Use the [manual and ACT procedures](../Expandable%20Content%20Previews.md#testing-approach-and-act-scripts) within their stated applicability. Record pass, fail, not applicable, not run or cannot tell for each outcome, with environment and evidence.
