---
title: "Build Switches and Toggle Buttons"
description: "Specify and verify Switches and Toggle Buttons in the host interface."
---

# Build Switches and Toggle Buttons

## Contents

- [Standalone build prompt](#standalone-build-prompt)
- [Retrieval pack](#retrieval-pack)
- [Verification and acceptance](#verification-and-acceptance)

## Standalone build prompt

Use a switch when someone is turning a setting on or off, such as email notifications. Use a toggle button when the pressed state matters, such as a Bold tool. Use a checkbox when people select options for a later submission, and an ordinary action button when its name describes the next action, such as Play or Pause. Use a choice group for settings with more than two options.

Confirm the relevant variants, host constraints, browsers, input modes and supported assistive technology. Fill in the [Component Semantics Contract](https://github.com/Double-FW/Cosmos-UX-Design/blob/main/Component%20Semantics%20Contract.md#contract-template) for each variant and attach evidence from the rendered interface.

Use a visible name that stays stable for a switch or toggle button. A switch can use a native checkbox with switch semantics and its native checked state, or a button with `role="switch"` and an explicit `aria-checked` state. A toggle button uses a native button with `aria-pressed`. For a changing action such as Play or Pause, set the ordinary button name to its current action and leave off the pressed state.

Use `type="button"` for a button that should not submit a form. Keep any pending or failure message associated with the action or setting. Keep a visible indication aligned with the state exposed to assistive technology.

Use native button activation with Enter and Space, or Space for a native checkbox-based switch. Click and tap produce the same result. Keep focus on the control across state changes. Synchronise visual and exposed states with what the host actually applies.

If saving is asynchronous, show pending state separately from confirmed success. On failure, either keep the old confirmed state or restore it in the optimistic variant. Explain the failed change and make retry available. If the setting should persist beyond the page, reopen or reload the view and verify that it reflects the stored choice.

Use [Colour, Contrast and Meaning](https://github.com/Double-FW/Cosmos-UX-Design/blob/main/Colour%2C%20Contrast%20and%20Meaning.md) for a theme choice with System, Light and Dark. Use [Video Controls](https://github.com/Double-FW/Cosmos-UX-Design/blob/main/Video%20Controls.md) for changing media commands.

Record the Cosmos commit SHA used when copying or adapting this prompt.

```gherkin
Feature: Switches and Toggle Buttons

  @SWITCH-TOGGLE-01
  Scenario: Toggle a persistent setting
    Given a named email notification switch starts off and has keyboard focus
    When the person presses Space and the service confirms the change
    Then the switch remains focused, its name stays the same and its visible and exposed states show on
    When the person reloads the page
    Then the switch still shows the confirmed on state

  @SWITCH-TOGGLE-06
  Scenario: Turn off a saved setting by touch
    Given the email notification switch is on and its state has been saved
    When the person taps the switch and the service confirms the change
    Then its visible and exposed states show off and the name stays the same
    When the person reloads the page
    Then the switch still shows the confirmed off state

  @SWITCH-TOGGLE-02
  Scenario: Operate a pressed tool
    Given a native Bold toggle button starts unpressed and does not submit the form around it
    When the person activates with Enter, then Space
    Then the button toggles the pressed state on and off, retains focus and does not submit

  @SWITCH-TOGGLE-03
  Scenario: Use a command with a changing name
    Given media playback is paused and the ordinary command is named Play
    When the person activates Play and then Pause
    Then the visible and accessible names identify the next action and playback follows each command

  @SWITCH-TOGGLE-04
  Scenario: Recover from a failed setting update
    Given a saved setting can fail when changing from on to off
    When the person applies the change, observes failure and retries
    Then the confirmed on state is kept or restored after failure, the reason and retry are clear and success reflects the applied state

  @SWITCH-TOGGLE-05
  Scenario: Identify focus and state from visual cues
    Given a page displays a switch or toggle button with a long label
    When the person uses the control in forced colours and at a narrow enlarged layout in separate runs
    Then the name, focus and state remain distinguishable and the control can be operated
```

## Retrieval pack

- [Owning guide and layout](../Switches%20and%20Toggle%20Buttons.md#layout)
- [Relevant Cosmos checks](../Switches%20and%20Toggle%20Buttons.md#testing-approach-and-act-scripts)
- [Call to Action](../Call%20to%20Action.md)
- [Colour, Contrast and Meaning](../Colour%2C%20Contrast%20and%20Meaning.md)
- [Video Controls](../Video%20Controls.md)

## Verification and acceptance

Use the [supplied Toggle Button suite](../qa/supplied/toggle-button.md) with the [dark mode and toggles applicability notes](../qa/Review.md#contradictions-and-applicability). Check the implemented name, role and state. Exact switch announcements apply only to the switch variant.

| Scenario | Verification and evidence |
| --- | --- |
| SWITCH-TOGGLE-01 | Browser, touch and screen reader. Record confirmed value, role, name and checked state. |
| SWITCH-TOGGLE-02 | Browser. Capture aria-pressed changes, active element and form submission attempts. |
| SWITCH-TOGGLE-03 | Browser and screen reader. Record the two names and media state. |
| SWITCH-TOGGLE-04 | Controlled fixture and human review. Capture pending, failed and confirmed states. |
| SWITCH-TOGGLE-05 | Human technical review. Record the observed cues and whether activation remains possible. |
| SWITCH-TOGGLE-06 | Touch and screen reader. Turn off a saved setting, check its exposed and visible state, then reload and record the stored result. |

For each applicable scenario record the host build, fixture, expected and observed outcome, and evidence. Record exclusions and incomplete checks with a reason.
