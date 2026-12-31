---
title: "Baskets and Checkout"
description: "Help people review what they intend to buy, correct it and complete payment with a clear outcome."
---

# Baskets and Checkout

## Contents

- [Introduction](#introduction)
- [Markup](#markup)
- [Layout](#layout)
- [Behaviour](#behaviour)
  - [Product detail page](#product-detail-page)
  - [Wishlist price update](#wishlist-price-update)
- [Build this pattern](#build-this-pattern)
- [Testing Approach and ACT Scripts](#testing-approach-and-act-scripts)
- [Sources](#sources)

## Introduction

Help people check what they are buying, what they will pay and when they will receive it. Someone may need to change quantities, compare delivery options or recover after a payment interruption. Keep their choices available and show the next action at each stage.

| Stage | What the person needs |
| --- | --- |
| Add and review | Confirmation that the intended item was added, with a way to reach the basket. |
| Edit the basket | The item, quantity, price and availability, with a way to change or remove it. |
| Choose delivery and payment | Available options, costs and timing, plus an accessible route through any third-party service. |
| Review and commit | A clear total, significant terms and a way to change details before placing the order. |
| Check the outcome | A persistent record of the confirmed order or a clear way to check an uncertain payment. |

<span id="recommended-markup"></span>

## Markup

Use a labelled list of items, with headings when they help people navigate a long basket. Use a link to a product or another step and a button to update or remove an item. Name repeated actions for their target, such as ‘Remove Travel mug’. Give quantity controls visible labels and a way to enter the quantity without repeated clicks. Use [Forms](../../practices/forms.md) for labels, validation and recovery.

Group delivery and payment choices with a `fieldset` and `legend`. Keep the price and timing with the option they describe. Use headings and a list of terms and values for the order summary. Give change links specific names, such as ‘Change delivery address’. Use appropriate autofill tokens for name, contact and address fields. Follow the [GOV.UK payment card details pattern](https://design-system.service.gov.uk/patterns/payment-card-details/) if the checkout collects card details.

<span id="recommended-layout"></span>

## Layout

Keep the order contents and total easy to find before commitment. Show item prices, discounts, delivery and other applicable charges. If a charge depends on a later selection, mark the current amount as an estimate and explain what remains to be calculated. Put the currency, final total and any recurring amount or interval near the order action. See [Informed Choice and Preferences](../../practices/informed-choice-and-preferences.md#show-what-the-choice-means).

Show the current step on a multi-step checkout and let people return to edit. Keep the route to guest checkout visible wherever the service supports it. Keep optional extras unselected and keep the discount field, account invitations and promotions from displacing the order review. At narrow widths, let the summary and controls reflow in reading order. Check that a sticky total or footer leaves the focused control visible.

<span id="recommended-behaviour"></span>

## Behaviour

### Update the basket

Let people add, change and remove items without moving them to an unexpected view. Show the outcome next to the action or in the basket, and announce a concise update where the person could otherwise miss it. When an item is removed, move focus to an appropriate remaining item, an undo action or the empty-basket heading if the focused control disappeared. Expose the empty state and a way to continue shopping. See [Notifications and Status Messages](../../patterns/notifications-and-status-messages/guide.md#persistent-inline-feedback).

Keep the item quantities, costs and total in sync after edits. Apply a discount only when the person requests it and report whether it was accepted. Preserve existing items and valid entries when an update fails. If stock, price or delivery changes before commitment, identify what changed and let people review it again. See [Showing What Changed Before Confirmation](../showing-what-changed-before-confirmation/guide.md).

### Complete checkout

Offer guest checkout where an account is unnecessary. Explain why sign-in is needed where it is required. Keep valid information across steps and avoid asking for it again. WCAG 2.2 [3.3.7 Redundant Entry](https://www.w3.org/TR/WCAG22/#redundant-entry) (Level A) requires previously supplied information needed again in the same process to be populated or available to select, with exceptions for essential re-entry, security or information that is no longer valid. Let people edit the reused information where the task permits.

If payment opens another service, explain the transition and keep the basket recoverable on return. Include external payment and authentication steps in the supported journey. Let people review and correct the order before committing. This is one way to meet WCAG 2.2 [3.3.4 Error Prevention (Legal, Financial, Data)](https://www.w3.org/TR/WCAG22/#error-prevention-legal-financial-data) (Level AA), which also permits reversal or checking for errors with an opportunity to correct them.

### Confirm or recover

Explain the actual result. Give a confirmed order a reference, a summary and the next step. Distinguish payment that failed from a payment whose outcome is still unknown. If the answer is unknown, let people check the existing order before asking them to pay again. The service should recognise retries and prevent duplicate orders or charges. Preserve the basket and valid checkout details when people go back or return after interruption, subject to the service’s retention rules. See [Saving and Resuming a Task](../saving-and-resuming-a-task/guide.md).

### Product detail page

Use a product detail page to help someone decide whether an item or service meets their needs before adding it to a basket or saving it. Present the product name, seller where relevant, description, meaningful images and alternatives, specifications, dimensions and units, relevant accessibility or compatibility information where known, and availability. Identify the selected variant and its actual price, currency, quantity, applicable charges, delivery or collection constraints and significant terms before a consequential choice. Distinguish estimates from confirmed amounts and do not substitute an unavailable variant, hide unavoidable charges or imply an unsupported feature. Make returns, warranty, support and accessible alternative contact routes discoverable where applicable; do not invent product accessibility claims.

Use the [media gallery](../../patterns/carousels-and-sliders/guide.md#media-gallery) contract for browsing images; information essential to deciding must not exist only in an image, hover or video. Provide persistent labels and understandable choices for size, colour, configuration and quantity. Use native selection controls and [numeric stepper](../../practices/html-form-elements.md#numeric-stepper) guidance where appropriate. Keep visible and exposed selected states and the matching media, price and availability in sync. Explain unavailable combinations and let people correct the choice without losing compatible inputs. Separate navigation, Save and Add to basket actions, with names that identify their target; no change of variant or focus should silently commit a purchase. Keep optional extras separate and unselected by default.

Show meaningful feedback for a successful or failed basket or saved-item action, without moving focus unexpectedly. Preserve the last confirmed item or selection on failure and provide a route to review the basket or saved list. If price or stock changes before a commitment, show the change and enable review; do not automatically accept a substituted or more expensive item. Use [Showing What Changed Before Confirmation](../showing-what-changed-before-confirmation/guide.md) and the applicable checkout contract. Test the complete inspection and choice task across supported modes and narrow layouts, including variant-specific terms, item availability and a failed add; evaluate whether people can understand the choice, not just activate the button.

### Wishlist price update

A saved product or wishlist lets someone return to an item without committing to buy it. Identify the saved product and exact variant, current price and currency, availability and when the current offer was checked. If showing a change, distinguish the price at saving or last review from the current comparable price; state the direction and amount in text, with the comparison date and basis where known. Do not use colour, strikethrough, an arrow or the word “sale” alone. Compare the same variant, currency, quantity and charging basis; if these differ, label the amounts separately rather than calculate a misleading saving. If the prior price is unavailable, say so. Distinguish unavailable, stale or estimated current prices from a verified offer.

Do not silently change the saved variant or add it to a basket when a price changes. Keep item identity, current data and available choices aligned while loading or refreshing. Show meaningful updates in context, announce a user-requested refresh or consequential change once where appropriate, preserve focus, and avoid repeated unsolicited price announcements or artificial urgency. If alerts are offered, let the person knowingly choose the item and alert channel, understand its scope, and change or stop alerts; saving is not permission to contact someone. Keep permission and account boundaries intact. On failure retain the last known price with its date and a retry route, not a false current price.

Give a named route to product details, removal and intentional Add to basket where available. Use [Reminders and Saved Actions](../reminders-and-saved-actions/guide.md) for continuity and [Showing What Changed Before Confirmation](../showing-what-changed-before-confirmation/guide.md) if a confirmed offer changes. Review the final actual total before purchase. Test increases, decreases, unchanged, expired and incomparable prices, availability loss, failed refresh and cancellation of optional alerts; do not claim a saving or delivery outcome from a cached value.

<span id="reference-implementation"></span>

## Build this pattern

[Build Baskets and Checkout from the prompt and acceptance scenarios](build.md).


### Edit a basket item

This vanilla HTML fragment shows a server-rendered basket with one item. Replace the sample routes and item identifier with service values, and include the service’s request verification fields. The server validates quantity and availability, recalculates the price and returns the updated basket or an error with the entered values preserved. Use separate submit actions for update and removal. The form and review link work without JavaScript once connected to those routes.

[View the original code for this example](https://github.com/Double-FW/Cosmos-UX-Design/blob/6195ccd6b7c30e7ebf35eef7357aaedd11f8e068/Baskets%20and%20Checkout.md#L66-L91)

### Review the order before payment

This fragment shows the next relevant step after delivery has been chosen. Render the total and commitment text from the same server-side order record. Replace the example routes and review identifier. Add the service’s request verification fields. The payment handler verifies that the reviewed order still matches the current order and prevents duplicate commitments. Only render the final button at the step where it actually places the order.

[View the original code for this example](https://github.com/Double-FW/Cosmos-UX-Design/blob/6195ccd6b7c30e7ebf35eef7357aaedd11f8e068/Baskets%20and%20Checkout.md#L97-L114)

## Testing Approach and ACT Scripts

Use the [interrupted checkout journey checks](../../qa/journeys/interrupted-checkout.md) when session expiry or a lost payment response can interrupt checkout. Cover reauthentication or guest recovery, the returned basket, payment status and access to support in one fixture.

Test the supported variants. Record the method, browser and assistive technology where relevant, and compare the observed result with the expected behaviour.

<span id="testing-notes"></span>

Use a test payment environment and fictitious order data. Include the host checkout and any payment or authentication service. Record the route, starting state, device and assistive technology.

| Method and action | Expected result |
| --- | --- |
| <span id="baskets-and-checkout-01"></span> Add two items. Use keyboard and a supported screen reader to identify and edit each quantity. Remove the focused item, then remove the last item. | Each action identifies its item. Totals reflect accepted changes. Focus stays usable and the empty basket gives a next step. |
| <span id="baskets-and-checkout-02"></span> Try a discount that fails. Then change delivery or make an item unavailable between review and payment. | The basket stays intact after the discount error. Material changes are explained and the person can review the current order before committing. |
| <span id="baskets-and-checkout-03"></span> Complete guest checkout where offered. Use Back and the review page’s change links to edit an address or delivery choice. | The guest route is findable. Valid details remain available and the person can return to review without re-entering them unnecessarily. |
| <span id="baskets-and-checkout-04"></span> Complete payment using keyboard and a supported screen reader, including any external step. Then simulate a decline, timeout or uncertain result and retry through the offered route. | Payment outcomes are distinguishable. The result provides an appropriate next action and a retry creates no duplicate order or charge. |
| <span id="baskets-and-checkout-05"></span> Enlarge text, then test narrow width, forced colours and blocked scripts in separate runs. | Item actions, summary and focus remain visible. The baseline basket and checkout routes work, or the service offers a working alternative. |

### Specialist variant checks

Apply the local checks to actual variants; imported rules or suites apply only within their own scope.

| Method and action | Expected result |
| --- | --- |
| <span id="baskets-and-checkout-09"></span> Use synthetic variants and price/stock changes, keyboard, screen reader, touch, reflow, media alternatives, selection, failed add and confirmed basket data. | The person can make an informed choice and add exactly the intended product and variant, or recover without unintended commitment. |
| <span id="baskets-and-checkout-10"></span> Test synthetic before/after same-variant prices plus currency or variant mismatch, stale data, denied refresh, screen reader, forced colours, named item actions and alert opt-out where available. | The person can understand the saved item’s real current position and decide whether to act without misleading savings or unsolicited commitment. |

### Related W3C ACT rules

Apply these proposed rules where their applicability conditions are met. Use the pattern checks above to verify behaviour and outcomes beyond their scope.

- [Form field has non-empty accessible name (e086e5)](../../qa/w3c-act/e086e5.md)
- [Button has non-empty accessible name (97a4e1)](../../qa/w3c-act/97a4e1.md)
- [Link has non-empty accessible name (c487ae)](../../qa/w3c-act/c487ae.md)
- [Autocomplete attribute has valid value (73f2c2)](../../qa/w3c-act/73f2c2.md)

## Sources

- [Design Thinking: customer and commercial experience (draft for review)](https://github.com/Double-FW/Design_Thinking/blob/main/applications/customer-and-commercial-experience/whole-relationship.md)
- [GOV.UK Design System: Check answers](https://design-system.service.gov.uk/patterns/check-answers/)
- [GOV.UK Design System: Payment card details](https://design-system.service.gov.uk/patterns/payment-card-details/)
- [W3C: Understanding Error Prevention (Legal, Financial, Data)](https://www.w3.org/WAI/WCAG22/Understanding/error-prevention-legal-financial-data.html)
- [W3C: Understanding Redundant Entry](https://www.w3.org/WAI/WCAG22/Understanding/redundant-entry.html)
- [3.3.7 Redundant Entry](https://www.w3.org/TR/WCAG22/#redundant-entry)
- [3.3.4 Error Prevention (Legal, Financial, Data)](https://www.w3.org/TR/WCAG22/#error-prevention-legal-financial-data)
- [Form field has non-empty accessible name (e086e5)](https://www.w3.org/WAI/standards-guidelines/act/rules/e086e5/proposed/)
- [Button has non-empty accessible name (97a4e1)](https://www.w3.org/WAI/standards-guidelines/act/rules/97a4e1/proposed/)
- [Link has non-empty accessible name (c487ae)](https://www.w3.org/WAI/standards-guidelines/act/rules/c487ae/proposed/)
- [Autocomplete attribute has valid value (73f2c2)](https://www.w3.org/WAI/standards-guidelines/act/rules/73f2c2/proposed/)
