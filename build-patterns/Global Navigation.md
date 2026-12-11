---
title: "Build Global Navigation"
description: "Specify and verify the Global Navigation pattern in the host interface."
---

# Build Global Navigation

## Contents

- [Standalone build prompt](#standalone-build-prompt)
- [Retrieval pack](#retrieval-pack)
- [Verification and acceptance](#verification-and-acceptance)

## Standalone build prompt

Build Global Navigation to help people reach main destinations and shared services from the header. Use global navigation for destinations people need across a service. When the header changes at a narrow width or higher zoom, keep every destination available. A link that is visually clipped but still receives focus can leave keyboard users unable to see where they are.

Confirm the supported variants, inputs, content and service dependencies. Before coding complete the [component semantics contract](https://github.com/Double-FW/Cosmos-UX-Design/blob/6195ccd6b7c30e7ebf35eef7357aaedd11f8e068/Component%20Semantics%20Contract.md#contract-template). Record focus, reading order, state transitions, feedback, fallback and recovery. For a journey record each step, retained information and who owns the return route. Prefer native HTML when it supplies the required behaviour. Deliver the build, the contract reconciled with its rendered output, and evidence for each applicable scenario. Use the [QA matrix row](https://github.com/Double-FW/Cosmos-UX-Design/blob/6195ccd6b7c30e7ebf35eef7357aaedd11f8e068/testing-matrix/Design%20Patterns.md#L9) to select additional checks.

```gherkin
Feature: Global Navigation

  @GLOBAL-NAVIGATION-01
  Scenario: The skip link reaches the main content
    Given a page starts with a skip link before a repeated header
    When the tester follows this procedure: Tab from the beginning of the page and activate the skip link. Then navigate by landmarks with a screen reader.
    Then The skip link reaches the main content. The page header and global navigation can be identified and distinguished from other regions.

  @GLOBAL-NAVIGATION-02
  Scenario: Each destination or action has a clear name
    Given the header offers sign-in and account variants and may expose an unread notification count
    When the tester follows this procedure: Check Home, Search and the signed-in and signed-out account variants. Where notifications show a count, read the link or control with a screen reader.
    Then Each destination or action has a clear name. The count includes what it counts. Icon-only presentations retain their accessible names.

  @GLOBAL-NAVIGATION-03
  Scenario: The expanded state is available
    Given the enhanced narrow header has a closed More drawer with at least two destinations
    When the tester follows this procedure: At a narrow width, open More with Enter and Space in separate runs. Tab and Shift+Tab through its links. Repeat with a pointer if the drawer uses separate focus handling.
    Then The expanded state is available. Focus follows the documented variant. Links are available once and in order. A distinct navigation drawer is identifiable by its landmark name. A drawer that moves focus opens and closes without animation when operated by keyboard.

  @GLOBAL-NAVIGATION-04
  Scenario: Explicit dismissal restores focus when the focused item would be hidden
    Given the non-modal drawer is open and focus is on an internal link
    When the tester follows this procedure: Dismiss the drawer from inside it, then reopen it and Tab onward.
    Then Explicit dismissal restores focus when the focused item would be hidden. Tabbing onward reaches the intended destination. Hidden links are skipped.

  @GLOBAL-NAVIGATION-05
  Scenario: The baseline destinations still work through ordinary links
    Given the header exposes ordinary destinations through its baseline markup
    When the tester follows this procedure: Block scripts and reload. Use the keyboard to follow each type of destination. Where switch access is supported, repeat a representative navigation task using switches.
    Then The baseline destinations still work through ordinary links.

  @GLOBAL-NAVIGATION-06
  Scenario: Destinations remain reachable, focused links stay usable and the empty priority list adds no announcement
    Given a priority navigation link is focused at a width where some items fit
    When the tester follows this procedure: Increase text size up to 200%. In a separate run, test page zoom up to 400%. Resize while a priority link has focus and include a layout with no priority items visible.
    Then Destinations remain reachable, focused links stay usable and the empty priority list adds no announcement.

  @GLOBAL-NAVIGATION-07
  Scenario: The header, focus and controls remain distinguishable
    Given the header uses styled focus indicators and may animate state changes
    When the tester follows this procedure: Apply reduced motion, forced colours and supported user font and colour overrides.
    Then The header, focus and controls remain distinguishable. Opening the panel remains usable without motion.

  @GLOBAL-NAVIGATION-08
  Scenario: For the enhanced header’s design target, aim for 44 × 44 CSS pixels
    Given the enhanced header contains adjacent targets and branded text or state cues
    When the tester follows this procedure: Measure target sizes and contrast in the enhanced header.
    Then For the enhanced header’s design target, aim for 44 × 44 CSS pixels. Apply the text and meaningful non-text contrast criteria in the colour guide.
```

## Retrieval pack

- [Markup](../Global%20Navigation.md#markup) — which structure and relationships does the variant need?
- [Layout](../Global%20Navigation.md#layout) — which visual states and reading order need to survive display changes?
- [Behaviour](../Global%20Navigation.md#behaviour) — which transitions apply to this host?
- [Original example](https://github.com/Double-FW/Cosmos-UX-Design/blob/6195ccd6b7c30e7ebf35eef7357aaedd11f8e068/Global%20Navigation.md#reference-implementation) — inspect dependencies and starting state when translating the example.
- [Sources](../Global%20Navigation.md#sources) — check the scope of each technical claim.

### Variant and interaction decisions

- [Baseline navigation](../Global%20Navigation.md#baseline-navigation)
- [More destinations](../Global%20Navigation.md#more-destinations)

## Verification and acceptance

Use the supplied navigation menu suite only where links expand or collapse. Test the skip link independently and verify the actual supported focus behaviour for the narrow drawer, including keyboard exit and changes in visible links. [QA applicability and review](../qa/Review.md#contradictions-and-applicability).

Check current link, collapsed links, focus on dismissal and bypass across pages. Automated checks can collect Expanded state and hidden focus targets. For agent-assisted review retain before and after observations. Human judgement: Can the person find a primary destination and recognise where they are?

- `GLOBAL-NAVIGATION-01` · [Guide procedure and expected result](https://github.com/Double-FW/Cosmos-UX-Design/blob/6195ccd6b7c30e7ebf35eef7357aaedd11f8e068/Global%20Navigation.md#L94)
- `GLOBAL-NAVIGATION-02` · [Guide procedure and expected result](https://github.com/Double-FW/Cosmos-UX-Design/blob/6195ccd6b7c30e7ebf35eef7357aaedd11f8e068/Global%20Navigation.md#L95)
- `GLOBAL-NAVIGATION-03` · [Guide procedure and expected result](https://github.com/Double-FW/Cosmos-UX-Design/blob/6195ccd6b7c30e7ebf35eef7357aaedd11f8e068/Global%20Navigation.md#L96)
- `GLOBAL-NAVIGATION-04` · [Guide procedure and expected result](https://github.com/Double-FW/Cosmos-UX-Design/blob/6195ccd6b7c30e7ebf35eef7357aaedd11f8e068/Global%20Navigation.md#L97)
- `GLOBAL-NAVIGATION-05` · [Guide procedure and expected result](https://github.com/Double-FW/Cosmos-UX-Design/blob/6195ccd6b7c30e7ebf35eef7357aaedd11f8e068/Global%20Navigation.md#L98)
- `GLOBAL-NAVIGATION-06` · [Guide procedure and expected result](https://github.com/Double-FW/Cosmos-UX-Design/blob/6195ccd6b7c30e7ebf35eef7357aaedd11f8e068/Global%20Navigation.md#L99)
- `GLOBAL-NAVIGATION-07` · [Guide procedure and expected result](https://github.com/Double-FW/Cosmos-UX-Design/blob/6195ccd6b7c30e7ebf35eef7357aaedd11f8e068/Global%20Navigation.md#L100)
- `GLOBAL-NAVIGATION-08` · [Guide procedure and expected result](https://github.com/Double-FW/Cosmos-UX-Design/blob/6195ccd6b7c30e7ebf35eef7357aaedd11f8e068/Global%20Navigation.md#L101)

Use the [manual and ACT procedures](../Global%20Navigation.md#testing-approach-and-act-scripts) within their stated applicability. Record pass, fail, not applicable, not run or cannot tell for each outcome, with environment and evidence.
