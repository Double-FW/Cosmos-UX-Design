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

Confirm the supported variants, inputs, content and service dependencies. Before coding complete the [component semantics contract](https://github.com/Double-FW/Cosmos-UX-Design/blob/main/contracts/Component%20Semantics%20Contract.md#contract-template). Record focus, reading order, state transitions, feedback, fallback and recovery. For a journey record each step, retained information and who owns the return route. Prefer native HTML when it supplies the required behaviour. Deliver the build, the contract reconciled with its rendered output, and evidence for each applicable scenario. Use the [Chatbots matrix row](https://github.com/Double-FW/Cosmos-UX-Design/blob/main/testing-matrix/Design%20Patterns.md) to select additional checks.

For ai disclosure, apply the corresponding owning guidance and local checks. Verify the actual service state with synthetic fixtures and assess accessible decision and recovery outcomes; do not infer authority, permission or successful completion from a UI state.

Apply the applicable specialist contract and local verification for conversational clarification. Distinguish observed outcomes from planned acceptance and keep product-specific permissions and dependencies explicit.

Record the Cosmos commit SHA used when copying or adapting this prompt.

```gherkin
Feature: Chatbots

  @CHATBOTS-01
  Scenario: Open chat from its launcher
    Given chat is closed and the page provides a named launcher
    When the person activates the launcher
    Then chat opens with a usable focus position
    And the launcher exposes its state

  @CHATBOTS-02
  Scenario: Compose a multiline message
    Given an open chat has a named multiline composer and a Send button
    When the person types a line and presses Enter
    Then a line break is inserted without sending the message
    When the person activates Send
    Then the message is sent and the composer remains usable
    And any optional send shortcut does not interrupt input-method composition

  @CHATBOTS-03
  Scenario: Receive a reply while using chat
    Given a reply may arrive or stream while the person reads history or writes a draft
    When the reply arrives
    Then the draft and reading position remain usable
    And the person can choose to reach the latest reply and earlier messages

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
  Scenario: Use chat with changed display settings
    Given chat is open with controls near the touch keyboard or in a modal
    When the person uses chat
    Then chat and its support route remain operable
    And the composer and panel do not hide focused controls
    And a modal variant follows the Modal Dialogs checks

  @CHATBOTS-06
  Scenario: Take or decline a support handoff
    Given the chatbot cannot handle a request and offers an alternative or human support route
    When the person asks for help outside its scope
    Then the service explains the available route, any wait and any proposed transfer of information
    When the person accepts or declines a proposed handoff
    Then the appropriate next step is clear and the person can continue safely

  @CHATBOTS-09
  Scenario: Close chat and return to the page
    Given chat is open
    When the person closes chat
    Then focus returns to the opener or a useful replacement if closing would hide it
    And hidden chat controls leave keyboard navigation

  @CHATBOTS-10
  Scenario: Find support when chat is unavailable
    Given chat or scripts are unavailable
    When the person seeks support
    Then an alternative support route is available

  @CHATBOTS-11
  Scenario: Communicate reply progress
    Given a chat reply may arrive or stream
    When the response progress or completion state changes
    Then progress and completion are communicated without repeating the transcript
    And individual tokens are not announced

  @CHATBOTS-12
  Scenario: Identify material AI involvement and responsibility
    Given a host uses AI-generated output, human-reviewed material and a transfer to human support
    When the person reads the content and transcript, follows evidence or correction routes and encounters a change in responsible actor
    Then the contribution, accountable service and owner, status and limitations remain understandable without reliance on visual cues
    And disclosure does not confer authority or represent unverified output as approved and a non-agent route remains available

  @CHATBOTS-13
  Scenario: Resolve consequential ambiguity before acting
    Given an assistant receives a request with two plausible targets and a possible consequential action, while some details are already known
    When the person receives a focused question, answers, corrects the choice and reviews the resulting proposed action, with a no-reply or unavailable-choice run
    Then the assistant distinguishes known details from uncertainty, preserves valid context and carries the confirmed choice into the review
    And no consequential action occurs without resolved scope and separate approval, and an alternative route or cancellation remains available
```

## Retrieval pack

- [Markup](guide.md#markup) — which structure and relationships does the variant need?
- [Layout](guide.md#layout) — which visual states and reading order need to survive display changes?
- [Behaviour](guide.md#behaviour) — which transitions apply to this host?
- [Original example (historical)](https://github.com/Double-FW/Cosmos-UX-Design/blob/6195ccd6b7c30e7ebf35eef7357aaedd11f8e068/Chatbots.md#reference-implementation) — inspect dependencies and starting state when translating the example.
- [Sources](guide.md#sources) — check the scope of each technical claim.

### Variant and interaction decisions

- [Open, read and close](guide.md#open-read-and-close)
- [Send, wait and recover](guide.md#send-wait-and-recover)
- [Provide another route and protect the task](guide.md#provide-another-route-and-protect-the-task)

- [AI disclosure](guide.md#ai-disclosure)

- [Conversational clarification](guide.md#conversational-clarification)

## Verification and acceptance

Use modal focus checks only when chat blocks page interaction. Verify announcement timing and interruption with supported assistive technology, and test the handoff through the actual alternative channel or a controlled fixture. [QA applicability and review](../../qa/Review.md#contradictions-and-applicability).

Send, stream, interrupt, retry and hand off and test focus, ordered transcript and useful announcements. Automated checks can collect Message order, retry state and focus. For agent-assisted review retain before and after observations. Human judgement: Can the person review answers and reach human help without restarting?

- `CHATBOTS-01` · Find and activate the named launcher, then close chat in the same fixture. Check focus return and that hidden controls leave keyboard navigation on every close, including when focus starts outside chat. Test unavailable chat and scripts separately.  [Guide procedure and expected result](guide.md#chatbots-01)
- `CHATBOTS-02` · [Guide procedure and expected result](guide.md#chatbots-02)
- `CHATBOTS-03` · Send a message; while the reply arrives, read earlier messages or type another draft in the same fixture. In each context check progress and completion with a supported screen reader without repeated transcript or token announcements. Repeat with streamed and rapid updates where offered.  [Guide procedure and expected result](guide.md#chatbots-03)
- `CHATBOTS-04` · [Guide procedure and expected result](guide.md#chatbots-04)
- `CHATBOTS-05` · Increase text size, then separately test narrow width, forced colours and touch keyboard. For a modal, check focus containment and return.  [Guide procedure and expected result](guide.md#chatbots-05)
- `CHATBOTS-06` · [Guide procedure and expected result](guide.md#chatbots-06)

- `CHATBOTS-07` · In a controlled fixture, fail an accepted message's response and retry. Check the transcript for duplicate messages and review the retry outcome.
- `CHATBOTS-08` · Enter an unsent draft, close and reopen chat. Check the draft or the explanation when it is not retained.

- `CHATBOTS-09` · Use the verification sequence for `CHATBOTS-01` above.

- `CHATBOTS-10` · Use the verification sequence for `CHATBOTS-01` above.

- `CHATBOTS-11` · Use the verification sequence for `CHATBOTS-03` above.

- `CHATBOTS-12` · Test synthetic AI-only, human-reviewed, proposed and confirmed items, actor changes, source limits, screen reader, reflow, available export context and alternative route; assess comprehension. [Guide procedure and expected result](guide.md#chatbots-12)

- `CHATBOTS-13` · Use fictitious ambiguous low-risk and consequential requests, free text and option selection, correction, no reply, unavailable choices, keyboard, screen reader and alternate route; inspect actual action logs. [Guide procedure and expected result](guide.md#chatbots-13)

Use the [manual and ACT procedures](guide.md#testing-approach-and-act-scripts) within their stated applicability. Record pass, fail, not applicable, not run or cannot tell for each outcome, with environment and evidence.
