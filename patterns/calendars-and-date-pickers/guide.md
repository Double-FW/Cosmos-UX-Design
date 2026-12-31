---
title: "Calendars and Date Pickers"
description: "Help people enter known dates, find available dates and review the dates they choose."
---

# Calendars and Date Pickers

## Contents

- [Introduction](#introduction)
- [Markup](#markup)
- [Layout](#layout)
- [Behaviour](#behaviour)
  - [Time entry and time pickers](#time-entry-and-time-pickers)
  - [Combined date and time selection](#combined-date-and-time-selection)
- [Build this pattern](#build-this-pattern)
- [Testing Approach and ACT Scripts](#testing-approach-and-act-scripts)
- [Sources](#sources)

## Introduction

Choose a date input based on what the person knows. Someone entering their date of birth should be able to type it directly. Someone booking an appointment may need to compare dates, see availability and understand which dates are unavailable.

| User task | Pattern |
| --- | --- |
| Enter a known date, such as a date of birth | Offer direct entry with labelled day, month and year fields, or a tested date input that supports direct entry. |
| Select from a short set of available dates | Use a dated list of links or choices. Include relevant times and locations. |
| Compare many dates or choose by weekday | Consider a calendar picker alongside an entry or availability-list route that supports the same task. |
| Read upcoming events | Use a chronological agenda. If you also show a calendar, keep both views in sync and make event details reachable from either. |

<span id="recommended-markup"></span>

## Markup

Use a visible label and associate any format hint with the input. For separate fields, group them in a `fieldset` with a `legend` that names the date. Label Day, Month and Year individually. Put them in the order expected for the service language and show an example. Use `autocomplete="bday-day"`, `bday-month` and `bday-year` when asking for the person's own date of birth. See [HTML Form Elements](../../practices/html-form-elements.md#grouping-related-form-elements).

If using `input type="date"`, test the browser's entry and picker behaviour in the supported devices and assistive technologies. The displayed format can vary by browser locale. The form value uses `YYYY-MM-DD`. Keep a date without a time as a calendar date throughout the workflow so time-zone conversion cannot shift it to another day.

Name the start and end fields for a range, such as ‘Check-in date’ and ‘Check-out date’. Explain whether endpoints are inclusive where that affects the task. For a custom calendar dialog, use a named trigger and dialog. Implement the full [W3C date picker keyboard and grid pattern](https://www.w3.org/WAI/ARIA/apg/patterns/dialog-modal/examples/datepicker-dialog/) if using its grid model. Follow [Modal Dialogs](../modal-dialogs/guide.md) for entry, dismissal and focus return.

<span id="recommended-layout"></span>

## Layout

Put the format example, limits and availability information near the date control. If there is a calendar button, keep it next to the field it opens and give it a name that identifies the field. Keep the month and year visible above the grid. Give abbreviated weekday headings a full-name equivalent.

Distinguish today, the selected date, availability and keyboard focus. A person should be able to tell these states apart in text or through their exposed semantics, and visually without colour alone. Let date fields and controls wrap at narrow widths. Keep focus visible in forced colours and when a picker opens at high zoom. Where a month grid becomes cramped, keep the date entry or list route available. See [Focus](../../practices/focus.md#focus-indication).

<span id="recommended-behaviour"></span>

## Behaviour

### Enter and validate a date

Let people type, paste, review and correct a date. Keep the date they entered when validation fails. Distinguish missing parts, impossible dates, dates outside the permitted range and dates that are valid but unavailable. Explain how to correct each case. Validate on the server, including ordering of start and end dates and any rules about availability. Follow [Forms](../../practices/forms.md#error-messages) for accessible error feedback.

### Browse and select in a calendar

When opening a grid picker, place focus on the selected date if there is one. Otherwise use a meaningful starting date such as today or the first available date in the permitted period. Keep one day in the grid's Tab sequence and use the grid's arrow-key commands to move between dates. Follow the documented Home, End, Page Up and Page Down behaviour for the chosen model. Provide named month navigation controls that also work by touch and pointer.

Expose the full date and its state when someone navigates to it. Make a meaningful month change available through a concise announcement, without announcing the whole grid. Keep unavailable dates unselectable. If people need to discover that a date is unavailable, expose that state on a reachable day or through nearby text or the equivalent availability list. Use the same availability rules for typing and calendar selection.

Separate moving through dates from selecting one. Apply the selected value on the documented action. If Escape or Cancel dismisses the dialog, preserve the value that was already accepted. Restore focus to the opener or another logical target if the opener has gone. Keep booking confirmation separate from selecting a date.

### Keep availability current

Explain the time zone when dates are paired with times or a service deadline depends on it. Recheck availability when the person confirms. If a date becomes unavailable, keep other valid entries and help them choose again. For a date range, show both endpoints and any effect on availability or price before commitment. See [Informed Choice and Preferences](../../practices/informed-choice-and-preferences.md#show-what-the-choice-means).

### Time entry and time pickers

For a known time provide a labelled editable input, such as a tested native time input or explicit hour and minute controls with an associated format hint. Explain whether the service expects a 24-hour time or a 12-hour time and AM/PM; make the period a labelled part of the input where required. Show the time zone when it affects meaning and explain any minimum, maximum, precision or permitted increment. Keep the submitted value aligned with the visible value and locale; a wall-clock time on its own is not an instant in a time zone.

For choosing an available time, use a labelled list of slots with textual availability and any material conditions. Provide keyboard, touch and pointer access and a direct entry or equivalent list route if the enhanced picker is inaccessible or unavailable. A custom dialog follows the [modal dialog contract](../modal-dialogs/guide.md); use named controls rather than requiring dragging clock hands or gestures. Distinguish focus, current value, proposed value and unavailable choices; let the person cancel without changing the accepted time. Separate selecting a time from confirming a booking. Validate the time and availability on the server; preserve editable values and identify missing parts, invalid format, out-of-range or unavailable times separately.

### Combined date and time selection

Use a named date and time group with visible field labels, format examples and an explicit time zone or service location where it matters. Separate fields often make correction easier; a tested combined native date and time input can be used if it provides equivalent direct entry and review. A local date-time input does not by itself establish a time zone. For appointments or deadlines distinguish local wall time from the actual instant to be stored, and display the chosen date, time and applicable zone consistently before and after confirmation.

When the date changes, recheck time choices; retain a time that remains valid and explain if it must be selected again. Keep valid information when a time becomes unavailable. Test daylight-saving transitions where relevant: a skipped local time needs an explained alternative, and a repeated local time needs enough information for the person or service to distinguish the intended occurrence rather than silently changing it. Verify the actual service's time-zone and availability rules, including cross-date boundaries. For a range identify both endpoints and order, including overnight ranges. Do not require the person to calculate an offset unaided. Recheck the combined selection at confirmation; if it changed, explain why, preserve other answers and allow a new selection. Use [Confirmation pages](../notifications-and-status-messages/guide.md#confirmation-pages) for the recorded outcome.

<span id="reference-implementation"></span>

## Build this pattern

[Build Calendars and Date Pickers from the prompt and acceptance scenarios](build.md).


### Enter a date of birth

This vanilla HTML fragment works without scripts. Put it inside the service form and validate the three fields together on the server. Adjust the order and example together for other locales.

[View the original code for this example](https://github.com/Double-FW/Cosmos-UX-Design/blob/6195ccd6b7c30e7ebf35eef7357aaedd11f8e068/Calendars%20and%20Date%20Pickers.md#L67-L81)

### Choose from available dates

This server-rendered list works without JavaScript. Integrate it into a booking form and replace the illustrative options with current availability. If you add a calendar view, use the same date values and availability for both routes. Omit the group when there are no available dates and give a way to search another period.

[View the original code for this example](https://github.com/Double-FW/Cosmos-UX-Design/blob/6195ccd6b7c30e7ebf35eef7357aaedd11f8e068/Calendars%20and%20Date%20Pickers.md#L87-L96)

## Testing Approach and ACT Scripts

Test the supported variants. Record the method, browser and assistive technology where relevant, and compare the observed result with the expected behaviour.

<span id="testing-notes"></span>

Use a fixture with dates on both sides of a month or year boundary, one unavailable date and a range where relevant. Record the browser, locale, device and assistive technology used.

| Method and action | Expected result |
| --- | --- |
| <span id="calendars-and-date-pickers-01"></span> Enter a known date directly, then try an incomplete date, 31 April and a valid leap day in a permitted year. | The format and parts are clear. Impossible and incomplete dates get specific errors. Valid dates are retained and the error can be corrected without re-entry. |
| <span id="calendars-and-date-pickers-02"></span> On supported desktop and mobile browsers, use a screen reader to enter a date and operate any picker. Repeat with another supported locale. | The input name, format and chosen value are understandable. The submitted date matches the intended day even when the displayed format changes. |
| <span id="calendars-and-date-pickers-03"></span> For a custom dialog, open with a selected date and then with an empty field. Navigate across weeks and months with the documented keys. Select a date, reopen and cancel with Escape. | Focus starts in a useful place, day and month states are available, and focus returns predictably. Cancelling leaves the accepted value intact. |
| <span id="calendars-and-date-pickers-04"></span> Try an unavailable date through both the picker and direct entry or list. Then make a selected date unavailable before confirmation. | Availability agrees across routes. The service explains the change, preserves other valid entries and offers another choice. |
| <span id="calendars-and-date-pickers-05"></span> Where a range is supported, test the same day, reversed endpoints and boundary dates. | The result follows the stated range rules. Errors identify the affected field or combination and offer a correction. |
| <span id="calendars-and-date-pickers-06"></span> Enlarge text, then separately test a narrow viewport, forced colours and blocked scripts. | Dates, controls and states stay distinguishable. A usable route to enter or find dates remains available without the custom calendar. |
| <span id="calendars-and-date-pickers-09"></span> Test known times, format, available and unavailable slots, keyboard and fallback, and cancel any picker. | A valid time is retained and reviewable; errors identify the cause, and cancellation does not change the accepted value. |
| <span id="calendars-and-date-pickers-10"></span> Use changing availability, boundary dates, skipped and repeated local times where relevant; compare chosen and stored values. | The selected instant or local time follows the stated contract; ambiguity and changed availability have a usable recovery route. |

### Related W3C ACT rules

Apply these proposed rules where their applicability conditions are met. Use the pattern checks above to verify behaviour and outcomes beyond their scope.

- [Form field has non-empty accessible name (e086e5)](../../qa/w3c-act/e086e5.md)
- [Button has non-empty accessible name (97a4e1)](../../qa/w3c-act/97a4e1.md)
- [Autocomplete attribute has valid value (73f2c2)](../../qa/w3c-act/73f2c2.md)

## Sources

- [MDN: HTML time input](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/input/time)
- [MDN: HTML local date and time input](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/input/datetime-local)

- [GOV.UK Design System: Date input](https://design-system.service.gov.uk/components/date-input/)
- [Carbon Design System: Date picker](https://www.carbondesignsystem.com/building-blocks/core/components/date-picker/guidelines)
- [W3C ARIA Authoring Practices Guide: Date Picker Dialog Example](https://www.w3.org/WAI/ARIA/apg/patterns/dialog-modal/examples/datepicker-dialog/)
- [Atomic A11y: Web date picker guidance and tests](https://github.com/charlietriplett/atomica11y-skills/blob/main/atomica11y-skills/accessible-web/date-picker.md)
- [MDN: HTML date input](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/input/date)
- [Form field has non-empty accessible name (e086e5)](https://www.w3.org/WAI/standards-guidelines/act/rules/e086e5/proposed/)
- [Button has non-empty accessible name (97a4e1)](https://www.w3.org/WAI/standards-guidelines/act/rules/97a4e1/proposed/)
- [Autocomplete attribute has valid value (73f2c2)](https://www.w3.org/WAI/standards-guidelines/act/rules/73f2c2/proposed/)
