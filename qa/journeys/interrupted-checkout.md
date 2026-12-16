---
title: "Interrupted checkout"
description: "Verify that people can return to checkout, establish payment status and recover or reach support after an interruption."
document_type: "cosmos_journey_verification"
language: "en-GB"
status: "Planned checks"
---

# Interrupted checkout

Someone loses their session while a payment response has yet to arrive. They need to return to the right basket, understand whether payment went through and complete the order, choose an available alternative or reach support. Verify the transition between checkout, authentication, saved state, payment and support in one host fixture.

## Set up the fixture

Use a sandbox service with an authorised test account and test payment provider. Use fictitious personal and payment details. The basket starts with two named items, a known delivery option and a reviewed total. Record the payment attempt identifier, basket version, expected charge and order state independently of the browser. Use controls that can expire the session and delay or lose the browser response independently of the provider's outcome.

For each run, reset the fixture to a known basket and transaction state. Support separate provider outcomes for completed payment, pending confirmation, confirmed failure and no payment attempt. Include a reauthentication route, an alternative support channel and a return destination. Offer a guest fixture if the product supports guest checkout. Confirm which reviewed choices the host may safely retain, which need fresh review and which are never stored.

## Journey and expected states

| Stage | What the person can do and verify | Evidence to retain |
| --- | --- | --- |
| Before interruption | Review the items, delivery, costs and terms. Start payment once through the supported route. | Basket version, reviewed total and payment attempt state. |
| Session expires | Recognise what happened and use an accessible return route. An interruption does not imply that payment was declined. | Starting route, message, focus position and available sign-in or guest recovery route. |
| Return | Recover the valid basket and permitted details in context. Recheck material changes and show them before another commitment. | Returned basket version, retained details, missing fields and change summary. |
| Establish payment outcome | Read whether payment is confirmed, pending, declined or was never attempted. When the result is uncertain, use a status or support route before trying a new payment. | Provider and order states compared with the visible status, available actions and any completion reference. |
| Complete or escalate | Continue only when the host can do so safely. If the outcome cannot be settled, pass an existing reference to an available support route and explain how to follow up. | Order and payment record counts, confirmation or support reference, follow-up route and named owner. |

## Acceptance scenarios

```gherkin
Feature: Recover an interrupted checkout

  @CHECKOUT-INT-01
  Scenario: Return after a payment succeeded and its response was lost
    Given the provider completes one payment and the browser loses its response when the session expires
    When the person reauthenticates through a supported route and returns to checkout
    Then they can find the confirmed order and paid amount without making another payment
    And the provider and order records still identify one successful payment and one order

  @CHECKOUT-INT-02
  Scenario: Recheck a pending payment before trying again
    Given the payment result is pending at return and the person attempts to repeat the last action
    When the service receives a later definitive result
    Then the person can access the pending state and a practical next step while they wait
    And the later outcome is identifiable without creating a second payment attempt for the pending order

  @CHECKOUT-INT-03
  Scenario: Review changed items before retrying after a confirmed failure
    Given the provider confirms that no charge was taken and a basket item or the total has changed
    When the person returns to the basket and chooses to try again
    Then they can compare the previous and current order details and edit or accept the change before commitment
    And a single deliberate retry can complete with the reviewed total

  @CHECKOUT-INT-04
  Scenario: Recover a basket when payment was never attempted
    Given the session expires before the first payment attempt
    When the person returns through reauthentication or the supported guest recovery route
    Then valid permitted choices remain available and any details needed again are identified
    And the person can review and continue or leave without a hidden payment attempt

  @CHECKOUT-INT-05
  Scenario: Reach support when the payment state remains unresolved
    Given the provider cannot confirm the result within the stated time and the usual support channel is unavailable
    When the person follows the alternative support route from the recovery view
    Then the person can pass or find a usable reference, understand who owns the next step and find a follow-up route
    And the transfer does not request payment details that support does not need
```

## Verification and evidence

| Scenario | Browser or service evidence | Human verification |
| --- | --- | --- |
| CHECKOUT-INT-01 | Capture the payment and order counts before and after return. Record the returned route, confirmation state and available actions. | Find the confirmed outcome and reference using keyboard and a supported screen reader without following another payment action. |
| CHECKOUT-INT-02 | Record the pending and final transitions. Exercise refresh, Back and a repeated action. Confirm the transaction count and known outcome. | Check whether the pending information is understandable, persistent and available without chasing a live announcement. |
| CHECKOUT-INT-03 | Record both basket versions, the amount reviewed and the amount charged after the deliberate retry. | Find the changed values, edit or accept them, and return to review with understandable focus and feedback. |
| CHECKOUT-INT-04 | Confirm no payment attempt exists before return. Compare all eligible stored values and the returned basket. | Complete this route in the supported authentication modes, including guest recovery where offered. Check whether any necessary re-entry is explained. |
| CHECKOUT-INT-05 | Record the transfer and available follow-up routes in a support fixture. Verify the passed reference and permitted information. | Try the alternative channel using the relevant supported input or assistive technology. Confirm the next action, owner and expected response. |

Run the technical checks with the agreed host environments. If the provider or support integration is simulated, say so in the evidence. Use a representative user task to observe whether someone can tell what happened, return without prompting and finish or obtain help. Record task completion, wrong turns, assistance and understanding separately. Record **blocked** if a fixture or provider state cannot be exercised and identify the dependency and next decision.

## Owning guidance

- [Baskets and Checkout verification](../../journeys/baskets-and-checkout/guide.md#testing-approach-and-act-scripts)
- [Authentication verification](../../journeys/authentication/guide.md#testing-approach-and-act-scripts)
- [Saving and Resuming a Task](../../journeys/saving-and-resuming-a-task/guide.md)
- [Showing What Changed Before Confirmation](../../journeys/showing-what-changed-before-confirmation/guide.md)
- [Support, Escalation and Handoffs](../../journeys/support-escalation-and-handoffs/guide.md)
- [Cosmos evidence recording](../../testing-matrix/README.md#record-and-reuse-evidence)
