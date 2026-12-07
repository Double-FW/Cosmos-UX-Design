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

Confirm the supported variants, inputs, content and service dependencies. Before coding complete the [component semantics contract](https://github.com/Double-FW/Cosmos-UX-Design/blob/6195ccd6b7c30e7ebf35eef7357aaedd11f8e068/Component%20Semantics%20Contract.md#contract-template). Record focus, reading order, state transitions, feedback, fallback and recovery. For a journey record each step, retained information and who owns the return route. Prefer native HTML when it supplies the required behaviour. Deliver the build, the contract reconciled with its rendered output, and evidence for each applicable scenario. Use the [QA matrix row](https://github.com/Double-FW/Cosmos-UX-Design/blob/6195ccd6b7c30e7ebf35eef7357aaedd11f8e068/testing-matrix/Design%20Patterns.md#L18) to select additional checks.

```gherkin
Feature: Expandable Content Previews

  @EXPANDABLE-CONTENT-PREVIEWS-01
  Scenario: The hidden content is skipped in both reading and tab order
    Given a collapsed preview ends in a visible link and contains additional hidden links
    When the tester follows this procedure: Start collapsed. Read through the preview with a screen reader. Tab from the final visible link.
    Then The hidden content is skipped in both reading and tab order. Focus reaches the expansion button, whose name and collapsed state identify what can be opened.

  @EXPANDABLE-CONTENT-PREVIEWS-02
  Scenario: Focus moves to the visible continuation marker immediately before the revealed content
    Given a collapsed preview has a defined continuation target immediately after its visible content
    When the tester follows this procedure: Activate the expansion button. Read forward from the focus target, then press Tab.
    Then Focus moves to the visible continuation marker immediately before the revealed content. Reading continues at the boundary and Tab reaches the next link or control.

  @EXPANDABLE-CONTENT-PREVIEWS-03
  Scenario: Focus stays on the control
    Given a preview is expanded and its Collapse control is reachable
    When the tester follows this procedure: Reach the collapse control and activate it.
    Then Focus stays on the control. Its name and state reflect the collapsed preview. The remainder leaves visual, reading and focus order.

  @EXPANDABLE-CONTENT-PREVIEWS-04
  Scenario: No text or controls are partly hidden
    Given a responsive preview can change its visible cutoff near a focusable link
    When the tester follows this procedure: Increase text size, then test a narrow viewport separately. If the boundary adapts, resize while a link near it has focus.
    Then No text or controls are partly hidden. Resizing leaves focus on usable content. The button, boundary and continuation focus indicator remain clear in forced colours.

  @EXPANDABLE-CONTENT-PREVIEWS-05
  Scenario: With scripts blocked the full content is readable
    Given the baseline exposes the full content or a working onward route
    When the tester follows this procedure: Block scripts and reload. Then enable scripts and disable CSS in a separate run.
    Then With scripts blocked the full content is readable. With CSS disabled, the working control and reading order remain available.
```

## Retrieval pack

- [Markup](../Expandable%20Content%20Previews.md#markup) — which structure and relationships does the variant need?
- [Layout](../Expandable%20Content%20Previews.md#layout) — which visual states and reading order need to survive display changes?
- [Behaviour](../Expandable%20Content%20Previews.md#behaviour) — which transitions apply to this host?
- [Original example](https://github.com/Double-FW/Cosmos-UX-Design/blob/6195ccd6b7c30e7ebf35eef7357aaedd11f8e068/Expandable%20Content%20Previews.md#reference-implementation) — inspect dependencies and starting state when translating the example.
- [Sources](../Expandable%20Content%20Previews.md#sources) — check the scope of each technical claim.

## Verification and acceptance

Reuse the disclosure state and exposure checks where both patterns agree. For a preview that moves focus, check the continuation target and collapse return separately. Use a screen reader to confirm where reading resumes. [QA applicability and review](../qa/Review.md#contradictions-and-applicability).

Expand with focus on the trigger and verify continuation target and next Tab. Automated checks can collect Continuation target and next Tab destination. For agent-assisted review retain before and after observations. Human judgement: Can the person resume at the first new content?

- `EXPANDABLE-CONTENT-PREVIEWS-01` · [Guide procedure and expected result](https://github.com/Double-FW/Cosmos-UX-Design/blob/6195ccd6b7c30e7ebf35eef7357aaedd11f8e068/Expandable%20Content%20Previews.md#L121)
- `EXPANDABLE-CONTENT-PREVIEWS-02` · [Guide procedure and expected result](https://github.com/Double-FW/Cosmos-UX-Design/blob/6195ccd6b7c30e7ebf35eef7357aaedd11f8e068/Expandable%20Content%20Previews.md#L122)
- `EXPANDABLE-CONTENT-PREVIEWS-03` · [Guide procedure and expected result](https://github.com/Double-FW/Cosmos-UX-Design/blob/6195ccd6b7c30e7ebf35eef7357aaedd11f8e068/Expandable%20Content%20Previews.md#L123)
- `EXPANDABLE-CONTENT-PREVIEWS-04` · [Guide procedure and expected result](https://github.com/Double-FW/Cosmos-UX-Design/blob/6195ccd6b7c30e7ebf35eef7357aaedd11f8e068/Expandable%20Content%20Previews.md#L124)
- `EXPANDABLE-CONTENT-PREVIEWS-05` · [Guide procedure and expected result](https://github.com/Double-FW/Cosmos-UX-Design/blob/6195ccd6b7c30e7ebf35eef7357aaedd11f8e068/Expandable%20Content%20Previews.md#L125)

Use the [manual and ACT procedures](../Expandable%20Content%20Previews.md#testing-approach-and-act-scripts) within their stated applicability. Record pass, fail, not applicable, not run or cannot tell for each outcome, with environment and evidence.
