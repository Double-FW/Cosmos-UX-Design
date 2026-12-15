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

For adjacent targets in the enhanced header, aim for 44 × 44 CSS pixels. Apply the text and meaningful non-text contrast criteria in [Colour, Contrast and Meaning](https://github.com/Double-FW/Cosmos-UX-Design/blob/main/Colour%2C%20Contrast%20and%20Meaning.md).

Confirm the supported variants, inputs, content and service dependencies. Before coding complete the [component semantics contract](https://github.com/Double-FW/Cosmos-UX-Design/blob/main/Component%20Semantics%20Contract.md#contract-template). Record focus, reading order, state transitions, feedback, fallback and recovery. For a journey record each step, retained information and who owns the return route. Prefer native HTML when it supplies the required behaviour. Deliver the build, the contract reconciled with its rendered output, and evidence for each applicable scenario. Use the [Global Navigation matrix row](https://github.com/Double-FW/Cosmos-UX-Design/blob/main/testing-matrix/Design%20Patterns.md) to select additional checks.

Record the Cosmos commit SHA used when copying or adapting this prompt.

```gherkin
Feature: Global Navigation

  @GLOBAL-NAVIGATION-01
  Scenario: Skip the repeated header
    Given a page begins with a skip link before its repeated header
    When the person tabs to and activates the skip link
    Then they reach the main content
    And the page header and global navigation can be distinguished from other landmarks

  @GLOBAL-NAVIGATION-02
  Scenario: Identify header destinations and account state
    Given the header offers Home, Search and signed-in or signed-out account destinations
    When the person reads or focuses each available destination
    Then its name identifies the destination or action, including when an icon is used alone
    And an unread notification count says what it counts where present

  @GLOBAL-NAVIGATION-03
  Scenario: Open more navigation destinations
    Given an enhanced narrow header has a closed More drawer with at least two destinations
    When the person opens More with Enter or Space
    Then its expanded state is available
    And focus follows the documented variant
    And links are available once and in order

  @GLOBAL-NAVIGATION-04
  Scenario: Close a navigation drawer from inside
    Given a non-modal navigation drawer is open and a link inside it has focus
    When the person explicitly dismisses the drawer
    Then it closes and focus returns to its opener before the focused link is hidden
    And hidden links leave keyboard navigation
    When the person reopens it and tabs onward
    Then focus reaches the intended next destination

  @GLOBAL-NAVIGATION-05
  Scenario: Follow baseline navigation without scripts
    Given the header provides ordinary links to its destinations
    When the person opens the page with scripts blocked and follows a destination by keyboard
    Then the destination remains available through its ordinary link
    And a representative navigation task is operable with switch access where supported

  @GLOBAL-NAVIGATION-06
  Scenario: Resize navigation while a priority link has focus
    Given a priority navigation link is focused at a width where some items fit
    When the person resizes the layout
    Then destinations remain reachable
    And the focused link stays usable

  @GLOBAL-NAVIGATION-07
  Scenario: Open navigation with display preferences
    Given a header uses styled focus indicators, may animate state changes and uses an applicable display preference
    When the person opens the panel
    Then the header, focus and controls remain distinguishable
    And opening remains usable without motion

  @GLOBAL-NAVIGATION-08
  Scenario: Assess the enhanced header's targets and contrast
    Given the enhanced header contains adjacent targets and branded text or state cues
    When the enhanced header is presented
    Then target sizes are assessed against the documented design aim
    And the text contrast criteria are applied
    And the meaningful non-text contrast criteria are applied

  @GLOBAL-NAVIGATION-09
  Scenario: Identify a navigation drawer
    Given a distinct navigation drawer is open
    When the person navigates its links
    Then the drawer is identifiable by its landmark name

  @GLOBAL-NAVIGATION-11
  Scenario: Open a focus-moving drawer by keyboard
    Given a focus-moving navigation drawer is closed
    When the person opens it by keyboard
    Then it opens without animation

  @GLOBAL-NAVIGATION-12
  Scenario: Close a focus-moving drawer by keyboard
    Given a focus-moving navigation drawer is open
    When the person closes it by keyboard
    Then it closes without animation

  @GLOBAL-NAVIGATION-10
  Scenario: Read navigation with no visible priority items
    Given a navigation layout has no priority items visible and its priority list is empty
    When the person reads the navigation
    Then the empty priority list adds no announcement
    And destinations remain reachable
```

## Retrieval pack

- [Markup](../Global%20Navigation.md#markup) — which structure and relationships does the variant need?
- [Layout](../Global%20Navigation.md#layout) — which visual states and reading order need to survive display changes?
- [Behaviour](../Global%20Navigation.md#behaviour) — which transitions apply to this host?
- [Original example (historical)](https://github.com/Double-FW/Cosmos-UX-Design/blob/6195ccd6b7c30e7ebf35eef7357aaedd11f8e068/Global%20Navigation.md#reference-implementation) — inspect dependencies and starting state when translating the example.
- [Sources](../Global%20Navigation.md#sources) — check the scope of each technical claim.

### Variant and interaction decisions

- [Baseline navigation](../Global%20Navigation.md#baseline-navigation)
- [More destinations](../Global%20Navigation.md#more-destinations)

## Verification and acceptance

Use the supplied navigation menu suite only where links expand or collapse. Test the skip link independently and verify the actual supported focus behaviour for the narrow drawer, including keyboard exit and changes in visible links. [QA applicability and review](../qa/Review.md#contradictions-and-applicability).

Check current link, collapsed links, focus on dismissal and bypass across pages. Automated checks can collect Expanded state and hidden focus targets. For agent-assisted review retain before and after observations. Human judgement: Can the person find a primary destination and recognise where they are?

- `GLOBAL-NAVIGATION-01` · [Guide procedure and expected result](../Global%20Navigation.md#global-navigation-01)
- `GLOBAL-NAVIGATION-02` · [Guide procedure and expected result](../Global%20Navigation.md#global-navigation-02)
- `GLOBAL-NAVIGATION-03` · At narrow width, activate More with Enter and Space in separate runs; Tab and Shift+Tab through links. Repeat with pointer if the drawer has separate pointer focus handling. Inspect landmark naming and keyboard animation for the applicable variant.  [Guide procedure and expected result](../Global%20Navigation.md#global-navigation-03)
- `GLOBAL-NAVIGATION-04` · [Guide procedure and expected result](../Global%20Navigation.md#global-navigation-04)
- `GLOBAL-NAVIGATION-05` · [Guide procedure and expected result](../Global%20Navigation.md#global-navigation-05)
- `GLOBAL-NAVIGATION-06` · Increase text size up to 200 per cent; separately test page zoom up to 400 per cent. Resize while a priority link has focus and include a layout with no priority items visible.  [Guide procedure and expected result](../Global%20Navigation.md#global-navigation-06)
- `GLOBAL-NAVIGATION-07` · Apply reduced motion, forced colours and supported user font and colour overrides; operate the panel with the applicable settings. Also test each supported preference separately. Check opening without motion when reduced motion is enabled; forced colours alone need not suppress animation.  [Guide procedure and expected result](../Global%20Navigation.md#global-navigation-07)
- `GLOBAL-NAVIGATION-08` · Measure targets in the enhanced header, aiming for 44 × 44 CSS pixels as a design target. Apply the text and meaningful non-text contrast criteria in the [colour guide](../Colour%2C%20Contrast%20and%20Meaning.md). [Guide procedure and expected result](../Global%20Navigation.md#global-navigation-08)

- `GLOBAL-NAVIGATION-09` · Use the verification sequence for `GLOBAL-NAVIGATION-03` above.

- `GLOBAL-NAVIGATION-10` · Use the verification sequence for `GLOBAL-NAVIGATION-06` above.

- `GLOBAL-NAVIGATION-11` · Use the verification sequence for `GLOBAL-NAVIGATION-03` above.

- `GLOBAL-NAVIGATION-12` · Use the verification sequence for `GLOBAL-NAVIGATION-03` above.

Use the [manual and ACT procedures](../Global%20Navigation.md#testing-approach-and-act-scripts) within their stated applicability. Record pass, fail, not applicable, not run or cannot tell for each outcome, with environment and evidence.
