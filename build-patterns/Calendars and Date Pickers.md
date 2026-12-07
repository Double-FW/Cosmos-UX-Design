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

Confirm the supported variants, inputs, content and service dependencies. Before coding complete the [component semantics contract](https://github.com/Double-FW/Cosmos-UX-Design/blob/6195ccd6b7c30e7ebf35eef7357aaedd11f8e068/Component%20Semantics%20Contract.md#contract-template). Record focus, reading order, state transitions, feedback, fallback and recovery. For a journey record each step, retained information and who owns the return route. Prefer native HTML when it supplies the required behaviour. Deliver the build, the contract reconciled with its rendered output, and evidence for each applicable scenario. Use the [QA matrix row](https://github.com/Double-FW/Cosmos-UX-Design/blob/6195ccd6b7c30e7ebf35eef7357aaedd11f8e068/testing-matrix/Design%20Patterns.md#L26) to select additional checks.

```gherkin
Feature: Calendars and Date Pickers

  @CALENDARS-AND-DATE-PICKERS-01
  Scenario: The format and parts are clear
    Given a date field accepts direct entry and its fixture defines the date format and valid range
    When the tester follows this procedure: Enter a known date directly, then try an incomplete date, 31 April and a valid leap day in a permitted year.
    Then The format and parts are clear. Impossible and incomplete dates get specific errors. Valid dates are retained and the error can be corrected without re-entry.

  @CALENDARS-AND-DATE-PICKERS-02
  Scenario: The input name, format and chosen value are understandable
    Given the host offers text entry and an optional picker in at least two supported locales
    When the tester follows this procedure: On supported desktop and mobile browsers, use a screen reader to enter a date and operate any picker. Repeat with another supported locale.
    Then The input name, format and chosen value are understandable. The submitted date matches the intended day even when the displayed format changes.

  @CALENDARS-AND-DATE-PICKERS-03
  Scenario: Focus starts in a useful place, day and month states are available, and focus returns predictably
    Given a custom calendar dialog can open with a selected date or no value
    When the tester follows this procedure: For a custom dialog, open with a selected date and then with an empty field. Navigate across weeks and months with the documented keys. Select a date, reopen and cancel with Escape.
    Then Focus starts in a useful place, day and month states are available, and focus returns predictably. Cancelling leaves the accepted value intact.

  @CALENDARS-AND-DATE-PICKERS-04
  Scenario: Availability agrees across routes
    Given typed entry and calendar selection share availability data that can change before confirmation
    When the tester follows this procedure: Try an unavailable date through both the picker and direct entry or list. Then make a selected date unavailable before confirmation.
    Then Availability agrees across routes. The service explains the change, preserves other valid entries and offers another choice.

  @CALENDARS-AND-DATE-PICKERS-05
  Scenario: The result follows the stated range rules
    Given a date-range variant defines permitted endpoints and whether a same-day range is allowed
    When the tester follows this procedure: Where a range is supported, test the same day, reversed endpoints and boundary dates.
    Then The result follows the stated range rules. Errors identify the affected field or combination and offer a correction.

  @CALENDARS-AND-DATE-PICKERS-06
  Scenario: Dates, controls and states stay distinguishable
    Given the date task has a usable baseline entry route and an enhanced calendar
    When the tester follows this procedure: Enlarge text, then separately test a narrow viewport, forced colours and blocked scripts.
    Then Dates, controls and states stay distinguishable. A usable route to enter or find dates remains available without the custom calendar.
```

## Retrieval pack

- [Markup](../Calendars%20and%20Date%20Pickers.md#markup) — which structure and relationships does the variant need?
- [Layout](../Calendars%20and%20Date%20Pickers.md#layout) — which visual states and reading order need to survive display changes?
- [Behaviour](../Calendars%20and%20Date%20Pickers.md#behaviour) — which transitions apply to this host?
- [Original example](https://github.com/Double-FW/Cosmos-UX-Design/blob/6195ccd6b7c30e7ebf35eef7357aaedd11f8e068/Calendars%20and%20Date%20Pickers.md#reference-implementation) — inspect dependencies and starting state when translating the example.
- [Sources](../Calendars%20and%20Date%20Pickers.md#sources) — check the scope of each technical claim.

### Variant and interaction decisions

- [Enter and validate a date](../Calendars%20and%20Date%20Pickers.md#enter-and-validate-a-date)
- [Browse and select in a calendar](../Calendars%20and%20Date%20Pickers.md#browse-and-select-in-a-calendar)
- [Keep availability current](../Calendars%20and%20Date%20Pickers.md#keep-availability-current)

## Verification and acceptance

Run the calendar grid keyboard contract only on the custom dialog variant. Verify direct entry, availability and locale separately, and repeat with an availability change before confirmation. [QA applicability and review](../qa/Review.md#contradictions-and-applicability).

Enter a date by typing, navigate the calendar, select, close and recover from an unavailable or invalid date. Automated checks can collect Selected date, focus and validation state. For agent-assisted review retain before and after observations. Human judgement: Can the person recognise the format and choose a valid date through either route?

- `CALENDARS-AND-DATE-PICKERS-01` · [Guide procedure and expected result](https://github.com/Double-FW/Cosmos-UX-Design/blob/6195ccd6b7c30e7ebf35eef7357aaedd11f8e068/Calendars%20and%20Date%20Pickers.md#L108)
- `CALENDARS-AND-DATE-PICKERS-02` · [Guide procedure and expected result](https://github.com/Double-FW/Cosmos-UX-Design/blob/6195ccd6b7c30e7ebf35eef7357aaedd11f8e068/Calendars%20and%20Date%20Pickers.md#L109)
- `CALENDARS-AND-DATE-PICKERS-03` · [Guide procedure and expected result](https://github.com/Double-FW/Cosmos-UX-Design/blob/6195ccd6b7c30e7ebf35eef7357aaedd11f8e068/Calendars%20and%20Date%20Pickers.md#L110)
- `CALENDARS-AND-DATE-PICKERS-04` · [Guide procedure and expected result](https://github.com/Double-FW/Cosmos-UX-Design/blob/6195ccd6b7c30e7ebf35eef7357aaedd11f8e068/Calendars%20and%20Date%20Pickers.md#L111)
- `CALENDARS-AND-DATE-PICKERS-05` · [Guide procedure and expected result](https://github.com/Double-FW/Cosmos-UX-Design/blob/6195ccd6b7c30e7ebf35eef7357aaedd11f8e068/Calendars%20and%20Date%20Pickers.md#L112)
- `CALENDARS-AND-DATE-PICKERS-06` · [Guide procedure and expected result](https://github.com/Double-FW/Cosmos-UX-Design/blob/6195ccd6b7c30e7ebf35eef7357aaedd11f8e068/Calendars%20and%20Date%20Pickers.md#L113)

Use the [manual and ACT procedures](../Calendars%20and%20Date%20Pickers.md#testing-approach-and-act-scripts) within their stated applicability. Record pass, fail, not applicable, not run or cannot tell for each outcome, with environment and evidence.
