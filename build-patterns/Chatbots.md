---
title: "Build Chatbots"
description: "Specify and verify the Chatbots pattern in the host interface."
---

# Build Chatbots

## Contents

- [Standalone build prompt](#standalone-build-prompt)
- [Retrieval pack](#retrieval-pack)
- [Verification and acceptance](#verification-and-acceptance)

## Standalone build prompt

Build Chatbots to conversation, announcements and alternative support. Use a chatbot to help people complete a defined task or find support. Tell people they are using an automated service, what it can help with and how to get help another way. Keep the alternative available before and during chat. Someone who cannot use the conversation, or whose question is outside its scope, still needs a route to complete the task. See Support, Escalation and Handoffs.

Confirm the supported variants, inputs, content and service dependencies. Before coding complete the [component semantics contract](https://github.com/Double-FW/Cosmos-UX-Design/blob/6195ccd6b7c30e7ebf35eef7357aaedd11f8e068/Component%20Semantics%20Contract.md#contract-template). Record focus, reading order, state transitions, feedback, fallback and recovery. For a journey record each step, retained information and who owns the return route. Prefer native HTML when it supplies the required behaviour. Deliver the build, the contract reconciled with its rendered output, and evidence for each applicable scenario. Use the [QA matrix row](https://github.com/Double-FW/Cosmos-UX-Design/blob/6195ccd6b7c30e7ebf35eef7357aaedd11f8e068/testing-matrix/Design%20Patterns.md#L32) to select additional checks.

```gherkin
Feature: Chatbots

  @CHATBOTS-01
  Scenario: The launcher identifies chat and exposes its state
    Given chat is closed and the page exposes a working chat or support entry
    When Start with chat closed. Use Tab and a supported screen reader to find, open, navigate and close chat. In a separate run, block scripts.
    Then The launcher identifies chat and exposes its state. Focus is usable after closing. Hidden controls are skipped and the alternative support route is available.

  @CHATBOTS-02
  Scenario: Enter allows a line break in the textarea and the message is sent only through the intended action
    Given an open chat accepts a multiline draft and may offer a send shortcut
    When Type multiple lines and send using the named button. Test any optional keyboard shortcut with input-method composition.
    Then Enter allows a line break in the textarea and the message is sent only through the intended action. The composer has a clear name and remains usable.

  @CHATBOTS-03
  Scenario: The draft and reading location remain usable
    Given a chat reply can arrive or stream while the person is away from the transcript end
    When Send a message, begin a new draft or read earlier messages, then let the reply arrive. Repeat with streamed responses and rapid updates where offered.
    Then The draft and reading location remain usable. Feedback identifies progress and completion without repeating the transcript or individual tokens. The latest reply and older messages can be reached on demand.

  @CHATBOTS-04
  Scenario: Stop prevents further output for the cancelled response
    Given the chat service can hold, cancel or fail a response and retains a draft on reopen
    When the person activates Stop while the response is pending
    Then no further output is added to that response
    And any retained partial response is identified as incomplete

  @CHATBOTS-07
  Scenario: Retry a failed response without duplicating the message
    Given the person's message was accepted but the response failed
    When the person activates Retry
    Then the service retries the response without posting a duplicate message
    And the resulting progress, completion or failure is available to review.

  @CHATBOTS-08
  Scenario: Return to a draft after closing chat
    Given a person has an unsent draft in an open chat
    When they close and reopen chat
    Then the draft remains available for editing if retained
    And if the draft was not retained, the interface explains the loss.

  @CHATBOTS-05
  Scenario: Chat and its support route stay operable
    Given a chat panel is open and has controls near the touch keyboard or in a modal
    When Increase text size, then separately test a narrow viewport, forced colours and the touch keyboard. If the host uses a modal, test focus containment and return.
    Then Chat and its support route stay operable. The composer and chat panel do not hide focused controls. The modal variant follows the Modal Dialogs checks.

  @CHATBOTS-06
  Scenario: The service explains the route and any wait or data transfer
    Given the chatbot has a known unsupported request and an alternative or human transfer route
    When Ask a question outside the tool’s scope and follow the human support or alternative route. If handoff is offered, try accepting and declining the transfer.
    Then The service explains the route and any wait or data transfer. People can continue safely in either case.
```

## Retrieval pack

- [Markup](../Chatbots.md#markup) — which structure and relationships does the variant need?
- [Layout](../Chatbots.md#layout) — which visual states and reading order need to survive display changes?
- [Behaviour](../Chatbots.md#behaviour) — which transitions apply to this host?
- [Original example](https://github.com/Double-FW/Cosmos-UX-Design/blob/6195ccd6b7c30e7ebf35eef7357aaedd11f8e068/Chatbots.md#reference-implementation) — inspect dependencies and starting state when translating the example.
- [Sources](../Chatbots.md#sources) — check the scope of each technical claim.

### Variant and interaction decisions

- [Open, read and close](../Chatbots.md#open-read-and-close)
- [Send, wait and recover](../Chatbots.md#send-wait-and-recover)
- [Provide another route and protect the task](../Chatbots.md#provide-another-route-and-protect-the-task)

## Verification and acceptance

Use modal focus checks only when chat blocks page interaction. Verify announcement timing and interruption with supported assistive technology, and test the handoff through the actual alternative channel or a controlled fixture. [QA applicability and review](../qa/Review.md#contradictions-and-applicability).

Send, stream, interrupt, retry and hand off and test focus, ordered transcript and useful announcements. Automated checks can collect Message order, retry state and focus. For agent-assisted review retain before and after observations. Human judgement: Can the person review answers and reach human help without restarting?

- `CHATBOTS-01` · [Guide procedure and expected result](https://github.com/Double-FW/Cosmos-UX-Design/blob/6195ccd6b7c30e7ebf35eef7357aaedd11f8e068/Chatbots.md#L194)
- `CHATBOTS-02` · [Guide procedure and expected result](https://github.com/Double-FW/Cosmos-UX-Design/blob/6195ccd6b7c30e7ebf35eef7357aaedd11f8e068/Chatbots.md#L195)
- `CHATBOTS-03` · [Guide procedure and expected result](https://github.com/Double-FW/Cosmos-UX-Design/blob/6195ccd6b7c30e7ebf35eef7357aaedd11f8e068/Chatbots.md#L196)
- `CHATBOTS-04` · [Guide procedure and expected result](https://github.com/Double-FW/Cosmos-UX-Design/blob/6195ccd6b7c30e7ebf35eef7357aaedd11f8e068/Chatbots.md#L197)
- `CHATBOTS-05` · [Guide procedure and expected result](https://github.com/Double-FW/Cosmos-UX-Design/blob/6195ccd6b7c30e7ebf35eef7357aaedd11f8e068/Chatbots.md#L198)
- `CHATBOTS-06` · [Guide procedure and expected result](https://github.com/Double-FW/Cosmos-UX-Design/blob/6195ccd6b7c30e7ebf35eef7357aaedd11f8e068/Chatbots.md#L199)

Use the [manual and ACT procedures](../Chatbots.md#testing-approach-and-act-scripts) within their stated applicability. Record pass, fail, not applicable, not run or cannot tell for each outcome, with environment and evidence.
