---
title: "Call to Action"
description: "Help people find, understand and activate the next step in a journey."
---

# Call to Action

## Contents

- [Introduction](#introduction)
- [Markup](#markup)
- [Layout](#layout)
- [Behaviour](#behaviour)
- [Build this pattern](#build-this-pattern)
- [Testing Approach and ACT Scripts](#testing-approach-and-act-scripts)
- [Sources](#sources)

## Introduction

Use a call to action (CTA) when people need to spot an important next step, such as starting an application, viewing an offer or completing an order. Make it clear what will happen before they activate it. A prominent control can still be hard to find if its purpose is unclear, it appears too late in reading order or its focus indicator disappears.

<span id="recommended-markup"></span>

## Markup

Use a link for a destination and a button for an action. Give each a visible name that identifies what happens next.

<span id="recommended-layout"></span>

## Layout

<span id="presentation"></span>

Give the main action enough prominence to distinguish it from alternatives. Put it near the information a person needs to decide. Keep the information and action in a meaningful reading and focus order at narrow widths and high zoom. Use a visible label that names the step. For example, ‘Check eligibility’ tells people more than ‘Learn more’. Keep the visible wording in the accessible name so people can refer to it by voice. See [Labels](../../practices/labels.md).

| What the person needs to do | Example label | What to make clear |
| --- | --- | --- |
| Start a journey | Start an application | What the person is starting and what they need before beginning. |
| Get an offer or benefit | Apply the discount | Eligibility, significant conditions and when the benefit takes effect. |
| Understand a product, offer or decision | Check eligibility | What the destination explains or what information the check will ask for. |
| Complete a task | Confirm order | What the action commits the person to and what confirmation to expect. |
| Respond to a time-sensitive request | Update payment details | The reason, any real deadline and what happens if the person takes no action. |

For promotions, offers and incentives, make material conditions available before the person commits. Distinguish real urgency through wording and context so the meaning stays clear without colour or animation. Use [Promotional Cards](../promotional-cards/guide.md) when the page needs a short preview of the destination as well as a link.

### Make links and buttons recognisable

Use consistent visual treatments that help people predict whether a control navigates or performs an action. An underline can reinforce a link. Keep the control’s text, boundary where needed and keyboard focus visible in forced colours. A border can preserve the outline of a styled CTA when its background changes. See [Colour, Contrast and Meaning](../../practices/colour-contrast-and-meaning.md) and [Focus](../../practices/focus.md#focus-indication).

Use [Affordances, Signifiers and Design Conventions](../../practices/affordances-signifiers-and-design-conventions.md) to check whether a control’s appearance, name and behaviour lead people to expect the same action.

### Give pointer users room to activate the action

Under WCAG 2.2 [2.5.8 Target Size (Minimum)](https://w3c.github.io/wcag/understanding/target-size-minimum.html) (Level AA), pointer targets must be at least 24 by 24 CSS pixels unless an exception applies. Measure the actual clickable area. If relying on the spacing exception, centre a circle 24 CSS pixels in diameter on the bounding box of the undersized target. It must avoid intersecting another target or the circle of another undersized target. Inline links in sentences can qualify for the inline exception.

Consider a larger design target such as 44 by 44 CSS pixels for prominent standalone actions. Leave enough room between nearby controls for people to select the intended one. See [the touch target example](../rating-stars/guide.md#touch-target-size).

<span id="recommended-behaviour"></span>

## Behaviour

Use the element that matches the outcome.

- Use a link with a working `href` to take people to a new page, screen or section. Enter follows the link. Preserve ordinary link behaviour, including the option to open the destination in a new tab. See [Anchors and Links](../../practices/anchors-and-links.md).
- Use a button to perform an action, such as applying a discount or opening a dialog. Enter and Space activate a native button. Use `type="submit"` to submit a form and `type="button"` for other button actions. See [Forms](../../practices/forms.md) and [Modal Dialogs](../modal-dialogs/guide.md).

Use [Switches and Toggle Buttons](../switches-and-toggle-buttons/guide.md) for settings and pressed tools.

After an action, show the result or explain what the person can do to recover. If applying a discount fails, explain why and keep the basket available. Follow [status message guidance](../../practices/dynamic-content.md#status-messages) for in-place feedback.

<span id="reference-implementation"></span>

## Build this pattern

[Build Call to Action from the prompt and acceptance scenarios](build.md).


<span id="implementation"></span>

This fragment shows two distinct actions. The link opens the offer details and the button submits a form to apply an offer. The service supplies both routes and reports the result of submission.

[View the original code for this example](https://github.com/Double-FW/Cosmos-UX-Design/blob/6195ccd6b7c30e7ebf35eef7357aaedd11f8e068/Call%20to%20Action.md#L71-L77)

## Testing Approach and ACT Scripts

Test the supported variants. Record the method, browser and assistive technology where relevant, and compare the observed result with the expected behaviour.

<span id="checkpoints-for-the-tester"></span>

| Method and action | Expected result |
| --- | --- |
| <span id="call-to-action-01"></span> Find the main action visually and then through keyboard or screen reader navigation. Read its label and the preceding context. | The action is easy to locate and its wording distinguishes it from nearby choices. Conditions, deadlines and consequences needed for a decision are available before activation. |
| <span id="call-to-action-02"></span> Inspect the role and accessible name. Use Enter on a link and Enter and Space on a button. | The visible wording is included in the name. The role and keys match the behaviour, and activation reaches the stated destination or performs the stated action. |
| <span id="call-to-action-03"></span> Increase text size and test a narrow viewport separately. Turn on forced colours and Tab to the CTA. | The label, any boundary needed to identify the control and its focus indicator remain visible. The action stays in a meaningful order relative to the information it needs. |
| <span id="call-to-action-04"></span> Measure the actual pointer target and, where needed, check adjacent targets against the spacing exception. Try the supported touch and pointer inputs. | The target meets the applicable criterion and people can activate it without accidentally selecting a neighbouring control. |
| <span id="call-to-action-05"></span> Complete an action, then test an ineligible or failed attempt where relevant. | The result matches the promise made by the label. Failure explains what happened and how to continue. |

### Supplied QA scripts

- [Call to Action Test Criteria](../../qa/supplied/call-to-action.md).

Read the [applicability and review notes](../../qa/Review.md) before using these scripts for release decisions.

### Related W3C ACT rules

Apply these proposed rules where their applicability conditions are met. Use the pattern checks above to verify behaviour and outcomes beyond their scope.

- [Button has non-empty accessible name (97a4e1)](../../qa/w3c-act/97a4e1.md)
- [Link has non-empty accessible name (c487ae)](../../qa/w3c-act/c487ae.md)
- [Visible label is part of accessible name (2ee8b8)](../../qa/w3c-act/2ee8b8.md)

## Sources

- [Understanding Target Size (Minimum)](https://w3c.github.io/wcag/understanding/target-size-minimum.html)
- [Survey of users with low vision](https://webaim.org/projects/lowvisionsurvey2/)
- [Button has non-empty accessible name (97a4e1)](https://www.w3.org/WAI/standards-guidelines/act/rules/97a4e1/proposed/)
- [Link has non-empty accessible name (c487ae)](https://www.w3.org/WAI/standards-guidelines/act/rules/c487ae/proposed/)
- [Visible label is part of accessible name (2ee8b8)](https://www.w3.org/WAI/standards-guidelines/act/rules/2ee8b8/proposed/)
