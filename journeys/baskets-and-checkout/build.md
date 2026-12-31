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

Confirm the supported variants, inputs, content and service dependencies. Before coding complete the [component semantics contract](https://github.com/Double-FW/Cosmos-UX-Design/blob/main/contracts/Component%20Semantics%20Contract.md#contract-template). Record focus, reading order, state transitions, feedback, fallback and recovery. For a journey record each step, retained information and who owns the return route. Prefer native HTML when it supplies the required behaviour. Deliver the build, the contract reconciled with its rendered output, and evidence for each applicable scenario. Use the [Baskets and Checkout matrix row](https://github.com/Double-FW/Cosmos-UX-Design/blob/main/testing-matrix/Design%20Patterns.md) to select additional checks.

Apply the applicable specialist contract and local verification for product detail page, wishlist price update. Distinguish observed outcomes from planned acceptance and keep product-specific permissions and dependencies explicit.

Record the Cosmos commit SHA used when copying or adapting this prompt.

```gherkin
Feature: Baskets and Checkout

  @BASKETS-AND-CHECKOUT-01
  Scenario: Change an item's quantity
    Given a basket contains two named items with editable quantities
    When the person changes one item's quantity
    Then the control identifies that item
    And its accepted quantity and the total update together

  @BASKETS-AND-CHECKOUT-02
  Scenario: Review a discount error and a changed order
    Given a basket has items and the person is reviewing the order
    When a requested discount fails
    Then the basket and valid entries remain available and the failure is explained
    When delivery or item availability changes before commitment
    Then the material change is identified and the person can review the current order before committing

  @BASKETS-AND-CHECKOUT-03
  Scenario: Edit a guest checkout and return to review
    Given the service offers guest checkout and a review page with change links
    When the person chooses the guest route and edits the address or delivery choice using Back or a change link
    Then valid details remain available
    And the person can return to the review without unnecessarily re-entering them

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
  Scenario: Use checkout in different layouts or without enhancement
    Given the basket and checkout have a baseline route or working alternative
    When the person enlarges text, narrows the viewport or uses forced colours
    Then item actions, the order summary and keyboard focus remain visible and usable
    When scripts are unavailable
    Then the baseline basket and checkout routes work or the person can use the stated alternative

  @BASKETS-AND-CHECKOUT-07
  Scenario: Remove a focused basket item
    Given a basket contains two named items and one item's removal control has focus
    When the person removes the focused item
    Then focus moves to a usable remaining item or action

  @BASKETS-AND-CHECKOUT-08
  Scenario: Remove the last basket item
    Given a basket contains one remaining item
    When the person removes that item
    Then the empty basket is identified
    And it offers a next step

  @BASKETS-AND-CHECKOUT-09
  Scenario: Inspect a product and add the intended variant
    Given a product has alternative media, two variants with distinct price and availability, quantity and optional extras
    When the person reviews the product, chooses a variant, encounters an unavailable combination, corrects it and explicitly adds the intended item
    Then product information, selected variant, price, quantity, availability and applicable terms agree with the added item
    And no unrequested purchase or extra is committed and a failed add preserves the choice and recovery route

  @BASKETS-AND-CHECKOUT-10
  Scenario: Review a changed saved-item price without committing
    Given a saved variant has a recorded comparable previous price and current offer, and price or availability can change or fail to refresh
    When the person reviews an increase and decrease, checks an incomparable or unavailable price, refreshes and decides whether to open the product or remove it
    Then previous and current comparable prices, dates, direction, availability and data freshness are understandable without colour
    And no purchase, substitution or alert enrolment occurs automatically and failure retains the labelled last known state
```

## Retrieval pack

- [Markup](guide.md#markup) — which structure and relationships does the variant need?
- [Layout](guide.md#layout) — which visual states and reading order need to survive display changes?
- [Behaviour](guide.md#behaviour) — which transitions apply to this host?
- [Original example (historical)](https://github.com/Double-FW/Cosmos-UX-Design/blob/6195ccd6b7c30e7ebf35eef7357aaedd11f8e068/Baskets%20and%20Checkout.md#reference-implementation) — inspect dependencies and starting state when translating the example.
- [Sources](guide.md#sources) — check the scope of each technical claim.

### Variant and interaction decisions

- [Update the basket](guide.md#update-the-basket)
- [Complete checkout](guide.md#complete-checkout)
- [Confirm or recover](guide.md#confirm-or-recover)

- [Product detail page](guide.md#product-detail-page)
- [Wishlist price update](guide.md#wishlist-price-update)

## Verification and acceptance

Use a payment sandbox for positive, uncertain, declined and failed outcomes. Check transaction records and repeated submission there, then review whether people can understand the order state and recover in a representative journey. [QA applicability and review](../../qa/Review.md#contradictions-and-applicability).

Edit quantities, review totals, attempt validation failure, return and verify payment outcome in a safe fixture. Automated checks can collect Totals, validation and test payment state. For agent-assisted review retain before and after observations. Human judgement: Can the person verify cost and recover from payment failure without paying twice?

- `BASKETS-AND-CHECKOUT-01` · Use one fixture to change an item, remove a focused item and then remove the last item. Check totals and focus after each accepted change.  [Guide procedure and expected result](guide.md#baskets-and-checkout-01)
- `BASKETS-AND-CHECKOUT-02` · [Guide procedure and expected result](guide.md#baskets-and-checkout-02)
- `BASKETS-AND-CHECKOUT-03` · [Guide procedure and expected result](guide.md#baskets-and-checkout-03)
- `BASKETS-AND-CHECKOUT-04` · [Guide procedure and expected result](guide.md#baskets-and-checkout-04)
- `BASKETS-AND-CHECKOUT-05` · [Guide procedure and expected result](guide.md#baskets-and-checkout-05)

- `BASKETS-AND-CHECKOUT-07` · Use the verification sequence for `BASKETS-AND-CHECKOUT-01` above.

- `BASKETS-AND-CHECKOUT-08` · Use the verification sequence for `BASKETS-AND-CHECKOUT-01` above.

- `BASKETS-AND-CHECKOUT-09` · Use synthetic variants and price/stock changes, keyboard, screen reader, touch, reflow, media alternatives, selection, failed add and confirmed basket data. [Guide procedure and expected result](guide.md#baskets-and-checkout-09)
- `BASKETS-AND-CHECKOUT-10` · Test synthetic before/after same-variant prices plus currency or variant mismatch, stale data, denied refresh, screen reader, forced colours, named item actions and alert opt-out where available. [Guide procedure and expected result](guide.md#baskets-and-checkout-10)

Use the [manual and ACT procedures](guide.md#testing-approach-and-act-scripts) within their stated applicability. Record pass, fail, not applicable, not run or cannot tell for each outcome, with environment and evidence.

Use the [interrupted checkout journey checks](../../qa/journeys/interrupted-checkout.md) to verify recovery across the basket, payment, sign-in and support in a single host flow.

Use BASKETS-AND-CHECKOUT-06 with the interrupted checkout journey checks to verify the displayed state against the sandbox payment record.
