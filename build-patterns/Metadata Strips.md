---
title: "Build Metadata Strips"
description: "Specify and verify the Metadata Strips pattern in the host interface."
---

# Build Metadata Strips

## Contents

- [Standalone build prompt](#standalone-build-prompt)
- [Retrieval pack](#retrieval-pack)
- [Verification and acceptance](#verification-and-acceptance)

## Standalone build prompt

Build Metadata Strips to show supporting details such as source, publication time and duration. A metadata strip, also called a **content metadata row** or **supporting details**, groups short facts that help people decide whether to open or use an item. For example, a reader might use the publication date to judge whether an article is still relevant, or the duration to decide whether they have time to listen. Use the strip alongside the content it describes, such as a Promotional Card.

Confirm the supported variants, inputs, content and service dependencies. Before coding complete the [component semantics contract](https://github.com/Double-FW/Cosmos-UX-Design/blob/6195ccd6b7c30e7ebf35eef7357aaedd11f8e068/Component%20Semantics%20Contract.md#contract-template). Record focus, reading order, state transitions, feedback, fallback and recovery. For a journey record each step, retained information and who owns the return route. Prefer native HTML when it supplies the required behaviour. Deliver the build, the contract reconciled with its rendered output, and evidence for each applicable scenario. Use the [QA matrix row](https://github.com/Double-FW/Cosmos-UX-Design/blob/6195ccd6b7c30e7ebf35eef7357aaedd11f8e068/testing-matrix/Design%20Patterns.md#L19) to select additional checks.

```gherkin
Feature: Metadata Strips

  @METADATA-STRIPS-01
  Scenario: Understand time and duration
    Given a metadata strip shows a publication time and a duration beside its item
    When the person reads the strip visually or with a screen reader
    Then each value is available once with its meaning and units
    And decorative icons and separators add no extra speech

  @METADATA-STRIPS-02
  Scenario: Match values to their labels
    Given a metadata strip groups related values in a list or term–value pairs
    When the person reads the strip or navigates its list
    Then each value can be matched to its label and the item it describes
    And any list relationship remains available when visual list markers are suppressed

  @METADATA-STRIPS-03
  Scenario: Follow a linked metadata value
    Given a metadata strip has links and may include a link that opens a new tab
    When the person tabs to and activates a linked value
    Then the link name identifies its destination and its focus indicator is visible
    And link styling does not depend on colour alone and any new tab is indicated before activation

  @METADATA-STRIPS-04
  Scenario: Entries can wrap without clipping or overlap, and the details, links and focus remain clear
    Given a strip includes a long metadata value and uses visible grouping cues
    When Increase text size, then narrow the viewport in a separate run. Check a long value and repeat with forced colours.
    Then Entries can wrap without clipping or overlap, and the details, links and focus remain clear.
```

## Retrieval pack

- [Markup](../Metadata%20Strips.md#markup) — which structure and relationships does the variant need?
- [Layout](../Metadata%20Strips.md#layout) — which visual states and reading order need to survive display changes?
- [Behaviour](../Metadata%20Strips.md#behaviour) — which transitions apply to this host?
- [Original example](https://github.com/Double-FW/Cosmos-UX-Design/blob/6195ccd6b7c30e7ebf35eef7357aaedd11f8e068/Metadata%20Strips.md#reference-implementation) — inspect dependencies and starting state when translating the example.
- [Sources](../Metadata%20Strips.md#sources) — check the scope of each technical claim.

## Verification and acceptance

Use canonical name and relationship checks for linked values. Inspect dates and durations against the visible content and ask a technical tester to verify that values are identifiable in context. [QA applicability and review](../qa/Review.md#contradictions-and-applicability).

Inspect metadata reading order and equivalents, wrap labels and activate any link. Automated checks can collect Metadata DOM order and link name. For agent-assisted review retain before and after observations. Human judgement: Can the person tell what time, source or duration refers to?

- `METADATA-STRIPS-01` · [Guide procedure and expected result](https://github.com/Double-FW/Cosmos-UX-Design/blob/6195ccd6b7c30e7ebf35eef7357aaedd11f8e068/Metadata%20Strips.md#L77)
- `METADATA-STRIPS-02` · [Guide procedure and expected result](https://github.com/Double-FW/Cosmos-UX-Design/blob/6195ccd6b7c30e7ebf35eef7357aaedd11f8e068/Metadata%20Strips.md#L78)
- `METADATA-STRIPS-03` · [Guide procedure and expected result](https://github.com/Double-FW/Cosmos-UX-Design/blob/6195ccd6b7c30e7ebf35eef7357aaedd11f8e068/Metadata%20Strips.md#L79)
- `METADATA-STRIPS-04` · [Guide procedure and expected result](https://github.com/Double-FW/Cosmos-UX-Design/blob/6195ccd6b7c30e7ebf35eef7357aaedd11f8e068/Metadata%20Strips.md#L80)

Use the [manual and ACT procedures](../Metadata%20Strips.md#testing-approach-and-act-scripts) within their stated applicability. Record pass, fail, not applicable, not run or cannot tell for each outcome, with environment and evidence.
