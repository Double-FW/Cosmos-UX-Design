---
title: "Build Badge"
description: "Specify and verify the Badge pattern in the host interface."
---

# Build Badge

## Contents

- [Standalone build prompt](#standalone-build-prompt)
- [Retrieval pack](#retrieval-pack)
- [Verification and acceptance](#verification-and-acceptance)

## Standalone build prompt

Build Badge to show a status, category or count alongside the item it describes. Use a badge to help people identify a status, category or count at a glance. Place it with the item it describes so the relationship also makes sense when someone reads the page with a screen reader. Use a link or button when the person needs to act, such as applying a filter.

Confirm the supported variants, inputs, content and service dependencies. Before coding complete the [component semantics contract](https://github.com/Double-FW/Cosmos-UX-Design/blob/main/contracts/Component%20Semantics%20Contract.md#contract-template). Record focus, reading order, state transitions, feedback, fallback and recovery. For a journey record each step, retained information and who owns the return route. Prefer native HTML when it supplies the required behaviour. Deliver the build, the contract reconciled with its rendered output, and evidence for each applicable scenario. Use the [Badge matrix row](https://github.com/Double-FW/Cosmos-UX-Design/blob/main/testing-matrix/Design%20Patterns.md) to select additional checks.

Use the applicable local checks for avatar; tag or chip; counter. Distinguish passive presentation from interactive controls and apply imported suites only to their actual variants.

Record the Cosmos commit SHA used when copying or adapting this prompt.

```gherkin
Feature: Badge

  @BADGE-01
  Scenario: Read a badge with its item
    Given a card or list item has an informational badge and a named action
    When the person reads the item
    Then the badge meaning is associated with its item

  @BADGE-02
  Scenario: Understand a badge without its decorative treatment
    Given a badge shows a status using words and a decorative icon or dot
    When the person reads it in forced colours or without relying on colour
    Then the visible wording still conveys the status
    And assistive technology exposes the wording and skips the decorative graphic

  @BADGE-03
  Scenario: Read a group of badges
    Given a group contains several badges with distinct names
    When the person reads the badge group in order
    Then the group retains its list semantics
    And the reading order follows the visible sequence

  @BADGE-04
  Scenario: Read an enlarged badge label
    Given a badge has a long or translated label beside other text
    When the person enlarges text to 200 per cent
    Then labels wrap without clipping or overlap
    And badge groups stay readable
    And nearby controls remain usable

  @BADGE-05
  Scenario: Read a badge across supported surfaces
    Given a badge uses supported surfaces and themes
    When the badge is displayed
    Then each applicable text contrast pair meets the colour guide thresholds
    And each applicable meaningful graphic contrast pair meets the colour guide thresholds

  @BADGE-06
  Scenario: Read an initial unread count
    Given an unread count is present on the initial page and can update after a person's action
    When the person reads the count
    Then its wording identifies what is counted
    And there is no unsolicited announcement

  @BADGE-07
  Scenario: Notice a changed or removed badge
    Given a badge can change category or disappear while its item remains on the page
    When its category changes
    Then the new category is available in reading order
    When the badge disappears and that change matters
    Then the new state is clear in the page content and is announced when it is a status message

  @BADGE-08
  Scenario: Read initial badge information without enhancement
    Given a page provides initial badge labels and values in its baseline content
    When the person opens it with scripts blocked
    Then the labels and values remain readable
    And any enhanced update has the fallback provided by the host feature

  @BADGE-09
  Scenario: Navigate to an action beside a badge
    Given a card or list item has an informational badge and a named action
    When the person tabs through the item
    Then the badge adds no separate tab stop
    And the badge meaning is associated with its item when the action receives focus
    And any supplementary description is available on focus

  @BADGE-10
  Scenario: Find a badged link in a link list
    Given a card or list item's named link includes informational badge text in its name
    When the person reads that link in a list of links
    Then the badge text follows the destination label
    And the badge text is available in the list of links

  @BADGE-11
  Scenario: Read badges with text spacing changed
    Given a badge has a long or translated label beside other text
    When the person applies the text spacing overrides
    Then labels wrap without clipping or overlap
    And badge groups stay readable
    And nearby controls remain usable

  @BADGE-12
  Scenario: Read badges at a narrow width
    Given a badge has a long or translated label beside other text
    When the person uses vertically scrolling content at 320 CSS pixels wide
    Then badge content and controls fit without introducing horizontal scrolling
    And labels wrap without clipping or overlap
    And badge groups stay readable
    And nearby controls remain usable

  @BADGE-13
  Scenario: Focus a control containing a badge
    Given a badge is inside a focusable parent control in a supported theme
    When the person tabs to the parent control
    Then keyboard focus remains visible even if the badge background disappears

  @BADGE-14
  Scenario: Receive a confirmed unread count update
    Given an unread count is present on the initial page and can update after a person's action
    When the action produces a confirmed new count
    Then displayed value and wording agree
    And the outcome is announced with context when it is a status message
    And focus remains where the person left it
    And duplicate or intermediate announcements are avoided

  @BADGE-15
  Scenario: Identify a person or group when the avatar is unavailable
    Given individual avatars and an abbreviated group have known permitted names and one image can fail
    When the person reads identities without images, opens a permitted profile or member list where offered and checks the count
    Then identity, purpose and group count remain available without relying on appearance or duplicated speech
    And decorative images add no focus stops and any action has an independent meaningful name

  @BADGE-16
  Scenario: Select and remove a tag while retaining context
    Given a fixture contains static category labels, selectable filter chips and separately removable selected items
    When the person reads labels, toggles a filter, removes an item and attempts a failed removal
    Then the respective static, selected and removable semantics agree with visible state and actual applied values
    And focus returns to a logical surviving control, success or failure is conveyed once and other selections remain intact

  @BADGE-17
  Scenario: Read confirmed counts during changes
    Given a visible labelled count can report zero, one, many, unknown or capped values and responds to user actions
    When the person reads the initial state, changes the quantity and observes rapid updates and a failed request
    Then the count and underlying data agree, unknown and zero are distinguishable, and any approximation is labelled
    And the meaningful outcome is conveyed once, focus is retained and failure does not falsely report a new confirmed count
```

## Retrieval pack

- [Markup](guide.md#markup) — which structure and relationships does the variant need?
- [Layout](guide.md#layout) — which visual states and reading order need to survive display changes?
- [Behaviour](guide.md#behaviour) — which transitions apply to this host?
- [Original example (historical)](https://github.com/Double-FW/Cosmos-UX-Design/blob/6195ccd6b7c30e7ebf35eef7357aaedd11f8e068/Badge.md#reference-implementation) — inspect dependencies and starting state when translating the example.
- [Sources](guide.md#sources) — check the scope of each technical claim.

- [Avatar](../../practices/functional-alternative-text.md#avatar)
- [Tag or chip](guide.md#tag-or-chip)
- [Counter](guide.md#counter)

## Verification and acceptance

Apply live announcement checks only to user-relevant changes that need feedback. Verify the initial badge and what it describes separately. Use the count fixture to check that the same update is not announced twice. [QA applicability and review](../../qa/Review.md#contradictions-and-applicability).

Inspect badge meaning and association by colour, text and accessibility tree and test announcements only if it changes and matters. Automated checks can collect Badge text and owning item association. For agent-assisted review retain before and after observations. Human judgement: Can the person tell what the badge describes and whether action is needed?

- `BADGE-01` · Use a supported screen reader to read the item, Tab through all its stops and inspect the list of links. Use a fixture with a supplementary description where the variant supplies one; test the link-name condition only when the badge text is included in the link name. Add verification entries for BADGE-09 and BADGE-10.  [Guide procedure and expected result](guide.md#badge-01)
- `BADGE-02` · [Guide procedure and expected result](guide.md#badge-02)
- `BADGE-03` · Navigate the group in reading order, with list markers visible and suppressed by CSS in separate runs.  [Guide procedure and expected result](guide.md#badge-03)
- `BADGE-04` · Use the same representative badge fixture and run 200 per cent text size, text spacing overrides and 320 CSS pixels as separate display checks. Cover a long or translated label and adjacent text; include badge groups and nearby controls. Add verification entries for BADGE-11 and BADGE-12.  [Guide procedure and expected result](guide.md#badge-04)
- `BADGE-05` · Measure text and any meaningful graphic contrast for all badge variants and surfaces in use, including inverse treatments. Check the parent control's focus in each supported theme and in forced colours. Add a verification entry for BADGE-13.  [Guide procedure and expected result](guide.md#badge-05)
- `BADGE-06` · With a supported screen reader inspect the initial count, then trigger a confirmed update in the same fixture. Check the absence of an unsolicited initial announcement. Apply the contextual-announcement expectation when the outcome is a status message. Check supported zero, one and multiple counts, rapid updates and existing confirmation against the guide. Add a verification entry for BADGE-14.  [Guide procedure and expected result](guide.md#badge-06)
- `BADGE-07` · [Guide procedure and expected result](guide.md#badge-07)
- `BADGE-08` · [Guide procedure and expected result](guide.md#badge-08)

- `BADGE-09` · See the associated Badge verification notes and [guide procedure](guide.md#testing-approach-and-act-scripts).

- `BADGE-10` · See the associated Badge verification notes and [guide procedure](guide.md#testing-approach-and-act-scripts).

- `BADGE-11` · See the associated Badge verification notes and [guide procedure](guide.md#testing-approach-and-act-scripts).

- `BADGE-12` · See the associated Badge verification notes and [guide procedure](guide.md#testing-approach-and-act-scripts).

- `BADGE-13` · See the associated Badge verification notes and [guide procedure](guide.md#testing-approach-and-act-scripts).

- `BADGE-14` · See the associated Badge verification notes and [guide procedure](guide.md#testing-approach-and-act-scripts).

- `BADGE-15` · Inspect image alternatives, adjacent names, failed images, initials, unknown identities, group overflow, permitted member disclosure, focus, screen reader and zoom. [Guide procedure and expected result](guide.md#badge-15)
- `BADGE-16` · Test static, link, filter and removable variants separately, accessible names and state, keyboard, single tap, reflow, removal of last item and failed removal. [Guide procedure and expected result](guide.md#badge-16)
- `BADGE-17` · Review zero, singular/plural, capped and unknown cases; trigger successful, rapid and failed updates; compare data, visible wording, screen reader and focus. [Guide procedure and expected result](guide.md#badge-17)

Use the [manual and ACT procedures](guide.md#testing-approach-and-act-scripts) within their stated applicability. Record pass, fail, not applicable, not run or cannot tell for each outcome, with environment and evidence.
