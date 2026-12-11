---
title: "Switches and Toggle Buttons"
description: "Help people distinguish an on or off setting, a pressed tool and a command whose action changes."
---

# Switches and Toggle Buttons

## Contents

- [Introduction](#introduction)
- [Markup](#markup)
- [Layout](#layout)
- [Behaviour](#behaviour)
- [Build this pattern](#build-this-pattern)
- [Testing Approach and ACT Scripts](#testing-approach-and-act-scripts)
- [Sources](#sources)

## Introduction

Use a switch when someone is turning a setting on or off, such as email notifications. Use a toggle button when the pressed state matters, such as a Bold tool. Use a checkbox when people select options for a later submission, and an ordinary action button when its name describes the next action, such as Play or Pause. Use a choice group for settings with more than two options.

<span id="recommended-markup"></span>

## Markup

Use a visible name that stays stable for a switch or toggle button. A switch can use a native checkbox with switch semantics and its native checked state, or a button with `role="switch"` and an explicit `aria-checked` state. A toggle button uses a native button with `aria-pressed`. For a changing action such as Play or Pause, set the ordinary button name to its current action and leave off the pressed state.

Use `type="button"` for a button that should not submit a form. Keep any pending or failure message associated with the action or setting. Keep a visible indication aligned with the state exposed to assistive technology.

<span id="recommended-layout"></span>

## Layout

Show the control near its label and related explanation. Distinguish the current state and keyboard focus in every supported theme, including forced colours. Use a visible state cue in addition to colour. Keep whole labels usable at narrow widths when they wrap. For a group of related settings, give the group a meaningful heading or legend.

<span id="recommended-behaviour"></span>

## Behaviour

Use native button activation with Enter and Space, or Space for a native checkbox-based switch. Click and tap produce the same result. Keep focus on the control across state changes. Synchronise visual and exposed states with what the host actually applies.

If saving is asynchronous, show pending state separately from confirmed success. On failure, either keep the old confirmed state or restore it in the optimistic variant. Explain the failed change and make retry available. If the setting should persist beyond the page, reopen or reload the view and verify that it reflects the stored choice.

Use [Colour, Contrast and Meaning](Colour%2C%20Contrast%20and%20Meaning.md) for a theme choice with System, Light and Dark. Use [Video Controls](Video%20Controls.md) for changing media commands.

## Build this pattern

[Build Switches and Toggle Buttons](build-patterns/Switches%20and%20Toggle%20Buttons.md) using the prompt, acceptance scenarios and verification plan. Confirm the host variant and its supported inputs before implementation.

## Testing Approach and ACT Scripts

Use the [supplied Toggle Button suite](qa/supplied/toggle-button.md) with the [dark mode and toggles applicability notes](qa/Review.md#contradictions-and-applicability). Check the implemented name, role and state. Exact switch announcements apply only to the switch variant.

The following IDs identify Cosmos verification procedures. Record the tested variant, fixture, environment, observed result and evidence.

| Scenario | Check and evidence | Expected outcome |
| --- | --- | --- |
| SWITCH-TOGGLE-01 | Toggle a persistent setting. Browser, touch and screen reader. Record confirmed value, role, name and checked state. | The name stays stable, the visual and checked states agree and the confirmed setting survives reload. |
| SWITCH-TOGGLE-02 | Operate a pressed tool. Browser. Capture aria-pressed changes, active element and form submission attempts. | The button toggles the pressed state on and off, retains focus and does not submit. |
| SWITCH-TOGGLE-03 | Use a command with a changing name. Browser and screen reader. Record the two names and media state. | The visible and accessible names identify the next action and playback follows each command. |
| SWITCH-TOGGLE-04 | Recover from a failed setting update. Controlled fixture and human review. Capture pending, failed and confirmed states. | The confirmed on state is kept or restored after failure, the reason and retry are clear and success reflects the applied state. |
| SWITCH-TOGGLE-05 | Identify focus and state from visual cues. Human technical review. Record the observed cues and whether activation remains possible. | The name, focus and state remain distinguishable and the control can be operated. |
| SWITCH-TOGGLE-06 | Turn off a saved setting by touch. Check its visible and exposed state and reload. | The confirmed off state survives reload and the control name remains stable. |

## Sources

- [W3C APG Switch Pattern](https://www.w3.org/WAI/ARIA/apg/patterns/switch/)
- [W3C APG Button Pattern](https://www.w3.org/WAI/ARIA/apg/patterns/button/)
