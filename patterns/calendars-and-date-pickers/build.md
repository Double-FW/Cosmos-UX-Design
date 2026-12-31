---
title: "Build Calendars and Date Pickers"
description: "Specify and verify the Calendars and Date Pickers pattern in the host interface."
---

# Build Calendars and Date Pickers

## Contents

- [Standalone build prompt](#standalone-build-prompt)
- [Retrieval pack](#retrieval-pack)
- [Verification and acceptance](#verification-and-acceptance)

## Standalone build prompt

Build Calendars and Date Pickers to date entry, calendar selection and availability. Choose a date input based on what the person knows. Someone entering their date of birth should be able to type it directly. Someone booking an appointment may need to compare dates, see availability and understand which dates are unavailable.

Confirm the supported variants, inputs, content and service dependencies. Before coding complete the [component semantics contract](https://github.com/Double-FW/Cosmos-UX-Design/blob/main/contracts/Component%20Semantics%20Contract.md#contract-template). Record focus, reading order, state transitions, feedback, fallback and recovery. For a journey record each step, retained information and who owns the return route. Prefer native HTML when it supplies the required behaviour. Deliver the build, the contract reconciled with its rendered output, and evidence for each applicable scenario. Use the [Calendars and Date Pickers matrix row](https://github.com/Double-FW/Cosmos-UX-Design/blob/main/testing-matrix/Design%20Patterns.md) to select additional checks.

For time or combined date and time variants, use the equivalent entry or list route, state the applicable time zone and validate the recorded choice and changed availability before commitment.

Record the Cosmos commit SHA used when copying or adapting this prompt.

```gherkin
Feature: Calendars and Date Pickers

  @CALENDARS-AND-DATE-PICKERS-01
  Scenario: Enter and correct a date
    Given a date field explains its expected format and permitted range
    When the person types an incomplete date or an impossible date such as 31 April
    Then feedback identifies the problem and how to correct it without discarding the entered value
    When the person enters a valid leap day in a permitted year
    Then the date is retained and can be submitted

  @CALENDARS-AND-DATE-PICKERS-02
  Scenario: Enter a date in a supported locale
    Given the host offers direct date entry and an optional picker in supported locales
    When the person enters or selects a date using a supported browser and screen reader
    Then the input name, expected format and chosen value are understandable
    And the submitted date matches the intended day when the displayed format changes

  @CALENDARS-AND-DATE-PICKERS-03
  Scenario: Open a calendar for an accepted date
    Given a date field has an accepted value and its calendar dialog is closed
    When the person opens the calendar using its button
    Then focus moves to the selected date in the named dialog
    And the date's state is available

  @CALENDARS-AND-DATE-PICKERS-04
  Scenario: Recover when a date becomes unavailable
    Given direct entry and the calendar use the same availability rules
    When the person tries an unavailable date through either route
    Then the service identifies that the date is unavailable and offers another choice
    When an already selected date becomes unavailable before confirmation
    Then the change is explained and other valid entries are preserved

  @CALENDARS-AND-DATE-PICKERS-05
  Scenario: Correct an invalid date range
    Given a date-range task states its permitted endpoints and whether a same-day range is allowed
    When the person enters a same-day, reversed or boundary range
    Then the service applies the stated rules
    And an invalid range identifies the affected field or combination and explains how to correct it

  @CALENDARS-AND-DATE-PICKERS-06
  Scenario: Enter a date without the enhanced calendar
    Given the date task has a baseline entry route and an enhanced calendar
    When the person uses the task at enlarged text, narrow width or in forced colours
    Then dates, controls and states remain distinguishable
    When scripts are blocked
    Then a usable route to enter or find dates remains available

  @CALENDARS-AND-DATE-PICKERS-07
  Scenario: Navigate to another month
    Given a person is using the custom calendar dialog
    When the person navigates to another month
    Then the meaningful month change is available through a concise announcement
    And the entire grid is not announced

  @CALENDARS-AND-DATE-PICKERS-08
  Scenario: Cancel a calendar date change
    Given a calendar is open with an accepted field value and a different date navigated to
    When the person presses Escape
    Then the dialog closes without changing the accepted field value
    And focus returns to the calendar opener

  @CALENDARS-AND-DATE-PICKERS-09
  Scenario: Choose and correct a time
    Given the service offers a known time entry route or a list of available slots with format and zone explained
    When the person types or selects a time, corrects an invalid value and cancels any supported picker
    Then the intended time is available to review and invalid or unavailable times have distinct recovery
    And the equivalent route works without the enhancement and cancellation preserves the accepted value

  @CALENDARS-AND-DATE-PICKERS-10
  Scenario: Review a combined date and time
    Given the service has a time-zone-aware date and time task with changing availability
    When the person changes the date, selects a time and reviews the choice before confirmation
    Then the visible date, time, zone and stored intended value agree, and any newly unavailable time is explained
    And the service rechecks the selection, resolves ambiguous or invalid local times where applicable and preserves other valid entries
```

## Retrieval pack

- [Markup](guide.md#markup) — which structure and relationships does the variant need?
- [Layout](guide.md#layout) — which visual states and reading order need to survive display changes?
- [Behaviour](guide.md#behaviour) — which transitions apply to this host?
- [Original example (historical)](https://github.com/Double-FW/Cosmos-UX-Design/blob/6195ccd6b7c30e7ebf35eef7357aaedd11f8e068/Calendars%20and%20Date%20Pickers.md#reference-implementation) — inspect dependencies and starting state when translating the example.
- [Sources](guide.md#sources) — check the scope of each technical claim.

### Variant and interaction decisions

- [Enter and validate a date](guide.md#enter-and-validate-a-date)
- [Browse and select in a calendar](guide.md#browse-and-select-in-a-calendar)
- [Keep availability current](guide.md#keep-availability-current)
- [Time entry and time pickers](guide.md#time-entry-and-time-pickers)
- [Combined date and time selection](guide.md#combined-date-and-time-selection)

## Verification and acceptance

Run the calendar grid keyboard contract only on the custom dialog variant. Verify direct entry, availability and locale separately, and repeat with an availability change before confirmation. [QA applicability and review](../../qa/Review.md#contradictions-and-applicability).

Enter a date by typing, navigate the calendar, select, close and recover from an unavailable or invalid date. Automated checks can collect Selected date, focus and validation state. For agent-assisted review retain before and after observations. Human judgement: Can the person recognise the format and choose a valid date through either route?

- `CALENDARS-AND-DATE-PICKERS-01` · [Guide procedure and expected result](guide.md#calendars-and-date-pickers-01)
- `CALENDARS-AND-DATE-PICKERS-02` · [Guide procedure and expected result](guide.md#calendars-and-date-pickers-02)
- `CALENDARS-AND-DATE-PICKERS-03` · Open the selected date, navigate to a different date and press Escape in the same fixture. Record focus, state and field value.  [Guide procedure and expected result](guide.md#calendars-and-date-pickers-03)
- `CALENDARS-AND-DATE-PICKERS-04` · [Guide procedure and expected result](guide.md#calendars-and-date-pickers-04)
- `CALENDARS-AND-DATE-PICKERS-05` · [Guide procedure and expected result](guide.md#calendars-and-date-pickers-05)
- `CALENDARS-AND-DATE-PICKERS-06` · [Guide procedure and expected result](guide.md#calendars-and-date-pickers-06)
- `CALENDARS-AND-DATE-PICKERS-07` · With a supported screen reader, navigate across a month boundary and listen for the month change. Check that the whole grid is not announced. [Browse and select in a calendar](guide.md#browse-and-select-in-a-calendar)

- `CALENDARS-AND-DATE-PICKERS-08` · Use the verification sequence for `CALENDARS-AND-DATE-PICKERS-03` above.

Use the [manual and ACT procedures](guide.md#testing-approach-and-act-scripts) within their stated applicability. Record pass, fail, not applicable, not run or cannot tell for each outcome, with environment and evidence.

- `CALENDARS-AND-DATE-PICKERS-09` · Test known times, format, available and unavailable slots, keyboard and fallback, and cancel any picker. [Guide procedure and expected result](guide.md#calendars-and-date-pickers-09)
- `CALENDARS-AND-DATE-PICKERS-10` · Use changing availability, boundary dates, skipped and repeated local times where relevant; compare chosen and stored values. [Guide procedure and expected result](guide.md#calendars-and-date-pickers-10)
