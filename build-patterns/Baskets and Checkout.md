---
title: "Build Baskets and Checkout"
description: "Specify and verify the Baskets and Checkout pattern in the host interface."
---

# Build Baskets and Checkout

## Contents

- [Standalone build prompt](#standalone-build-prompt)
- [Retrieval pack](#retrieval-pack)
- [Verification and acceptance](#verification-and-acceptance)

## Standalone build prompt

Build Baskets and Checkout to basket editing, order review, payment and recovery. Help people check what they are buying, what they will pay and when they will receive it. Someone may need to change quantities, compare delivery options or recover after a payment interruption. Keep their choices available and show the next action at each stage.

Confirm the supported variants, inputs, content and service dependencies. Before coding complete the [component semantics contract](https://github.com/Double-FW/Cosmos-UX-Design/blob/6195ccd6b7c30e7ebf35eef7357aaedd11f8e068/Component%20Semantics%20Contract.md#contract-template). Record focus, reading order, state transitions, feedback, fallback and recovery. For a journey record each step, retained information and who owns the return route. Prefer native HTML when it supplies the required behaviour. Deliver the build, the contract reconciled with its rendered output, and evidence for each applicable scenario. Use the [QA matrix row](https://github.com/Double-FW/Cosmos-UX-Design/blob/6195ccd6b7c30e7ebf35eef7357aaedd11f8e068/testing-matrix/Design%20Patterns.md#L39) to select additional checks.

```gherkin
Feature: Baskets and Checkout

  @BASKETS-AND-CHECKOUT-01
  Scenario: Each action identifies its item
    Given a basket contains two distinct items and their quantities can change
    When the tester follows this procedure: Add two items. Use keyboard and a supported screen reader to identify and edit each quantity. Remove the focused item, then remove the last item.
    Then Each action identifies its item. Totals reflect accepted changes. Focus stays usable and the empty basket gives a next step.

  @BASKETS-AND-CHECKOUT-02
  Scenario: The basket stays intact after the discount error
    Given order review can return a discount failure or detect a delivery or availability change
    When the tester follows this procedure: Try a discount that fails. Then change delivery or make an item unavailable between review and payment.
    Then The basket stays intact after the discount error. Material changes are explained and the person can review the current order before committing.

  @BASKETS-AND-CHECKOUT-03
  Scenario: The guest route is findable
    Given the service offers a guest route and a review view with change links
    When the tester follows this procedure: Complete guest checkout where offered. Use Back and the review page’s change links to edit an address or delivery choice.
    Then The guest route is findable. Valid details remain available and the person can return to review without re-entering them unnecessarily.

  @BASKETS-AND-CHECKOUT-04
  Scenario: Payment outcomes are distinguishable
    Given a sandbox payment attempt has returned a confirmed decline without a charge
    When the person reviews the decline and follows the offered retry route
    Then the decline and next action are clear and the basket remains available
    And a deliberate retry does not create a duplicate order or charge

  @BASKETS-AND-CHECKOUT-06
  Scenario: Check an uncertain payment before trying again
    Given a payment response is lost and the provider outcome is not yet known
    When the person returns to checkout and asks to check the order
    Then the pending or unknown outcome and a usable next step are available
    And the service checks the existing attempt before offering another payment

  @BASKETS-AND-CHECKOUT-05
  Scenario: Item actions, summary and focus remain visible
    Given the full basket and checkout can be tested at narrow widths and without enhancement
    When the tester follows this procedure: Enlarge text, then test narrow width, forced colours and blocked scripts in separate runs.
    Then Item actions, summary and focus remain visible. The baseline basket and checkout routes work, or the service offers a working alternative.
```

## Retrieval pack

- [Markup](../Baskets%20and%20Checkout.md#markup) — which structure and relationships does the variant need?
- [Layout](../Baskets%20and%20Checkout.md#layout) — which visual states and reading order need to survive display changes?
- [Behaviour](../Baskets%20and%20Checkout.md#behaviour) — which transitions apply to this host?
- [Original example](https://github.com/Double-FW/Cosmos-UX-Design/blob/6195ccd6b7c30e7ebf35eef7357aaedd11f8e068/Baskets%20and%20Checkout.md#reference-implementation) — inspect dependencies and starting state when translating the example.
- [Sources](../Baskets%20and%20Checkout.md#sources) — check the scope of each technical claim.

### Variant and interaction decisions

- [Update the basket](../Baskets%20and%20Checkout.md#update-the-basket)
- [Complete checkout](../Baskets%20and%20Checkout.md#complete-checkout)
- [Confirm or recover](../Baskets%20and%20Checkout.md#confirm-or-recover)

## Verification and acceptance

Use a payment sandbox for positive, uncertain, declined and failed outcomes. Check transaction records and repeated submission there, then review whether people can understand the order state and recover in a representative journey. [QA applicability and review](../qa/Review.md#contradictions-and-applicability).

Edit quantities, review totals, attempt validation failure, return and verify payment outcome in a safe fixture. Automated checks can collect Totals, validation and test payment state. For agent-assisted review retain before and after observations. Human judgement: Can the person verify cost and recover from payment failure without paying twice?

- `BASKETS-AND-CHECKOUT-01` · [Guide procedure and expected result](https://github.com/Double-FW/Cosmos-UX-Design/blob/6195ccd6b7c30e7ebf35eef7357aaedd11f8e068/Baskets%20and%20Checkout.md#L126)
- `BASKETS-AND-CHECKOUT-02` · [Guide procedure and expected result](https://github.com/Double-FW/Cosmos-UX-Design/blob/6195ccd6b7c30e7ebf35eef7357aaedd11f8e068/Baskets%20and%20Checkout.md#L127)
- `BASKETS-AND-CHECKOUT-03` · [Guide procedure and expected result](https://github.com/Double-FW/Cosmos-UX-Design/blob/6195ccd6b7c30e7ebf35eef7357aaedd11f8e068/Baskets%20and%20Checkout.md#L128)
- `BASKETS-AND-CHECKOUT-04` · [Guide procedure and expected result](https://github.com/Double-FW/Cosmos-UX-Design/blob/6195ccd6b7c30e7ebf35eef7357aaedd11f8e068/Baskets%20and%20Checkout.md#L129)
- `BASKETS-AND-CHECKOUT-05` · [Guide procedure and expected result](https://github.com/Double-FW/Cosmos-UX-Design/blob/6195ccd6b7c30e7ebf35eef7357aaedd11f8e068/Baskets%20and%20Checkout.md#L130)

Use the [manual and ACT procedures](../Baskets%20and%20Checkout.md#testing-approach-and-act-scripts) within their stated applicability. Record pass, fail, not applicable, not run or cannot tell for each outcome, with environment and evidence.

Use the [interrupted checkout journey checks](../qa/journeys/interrupted-checkout.md) to verify recovery across the basket, payment, sign-in and support in a single host flow.

Use BASKETS-AND-CHECKOUT-06 with the interrupted checkout journey checks to verify the displayed state against the sandbox payment record.
