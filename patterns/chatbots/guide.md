---
title: "Chatbots"
description: "Help people start, read and control a text conversation and reach another support route."
---

# Chatbots

## Contents

- [Introduction](#introduction)
- [Markup](#markup)
- [Layout](#layout)
- [Behaviour](#behaviour)
  - [Conversational clarification](#conversational-clarification)
  - [AI disclosure](#ai-disclosure)
- [Build this pattern](#build-this-pattern)
- [Testing Approach and ACT Scripts](#testing-approach-and-act-scripts)
- [Sources](#sources)

## Introduction

Use a chatbot to help people complete a defined task or find support. Tell people they are using an automated service, what it can help with and how to get help another way. Keep the alternative available before and during chat. Someone who cannot use the conversation, or whose question is outside its scope, still needs a route to complete the task. See [Support, Escalation and Handoffs](../../journeys/support-escalation-and-handoffs/guide.md).

<span id="recommended-markup"></span>

## Markup

- Use a native button to reveal a chat panel, with its expanded state and relationship to the panel exposed. Use a link to open a separate chat page. Give the panel a visible heading. Follow [Disclosure](../disclosure/guide.md#custom-html) for an in-page non-modal panel or [Modal Dialogs](../modal-dialogs/guide.md) if opening chat makes the page inactive.
- Present messages in chronological source order under a conversation heading. Identify the sender in text and distinguish messages from status updates. Keep links and controls in replies operable through native semantics, with names that identify their purpose.
- Give the message field a persistent visible label. Use a textarea and an explicit Send button. Let Enter insert a new line in the textarea. Keep optional shortcuts discoverable and compatible with text composition and assistive technology. See [Forms](../../practices/forms.md).
- Choose one announcement route for each event. A named `role="log"` can announce newly appended messages in a short sequential chat. For long or streamed replies, consider an ordinary transcript with a separate polite status and a way to reach the latest reply. Follow [Notifications and Status Messages](../notifications-and-status-messages/guide.md#persistent-inline-feedback).

<span id="recommended-layout"></span>

## Layout

Keep the conversation, composer, close control and alternative support route easy to find. Put a link to the latest reply near the composer when navigating the history would take time. Provide a route back to the composer when the transcript is long. Keep keyboard and visual order predictable.

At narrow widths and high zoom, use an in-flow layout or a dedicated page if a floating panel would cover focused controls or essential content. Check sticky composers, the on-screen keyboard, visible focus, wrapping of long links and forced colours. If a transcript scrolls separately, keep its beginning and end reachable with the keyboard. See [Layout](../../practices/layout.md#visual-order-versus-tab-order) and [Focus](../../practices/focus.md#focus-indication).

<span id="recommended-behaviour"></span>

## Behaviour

### Open, read and close

Open chat on request. For an in-flow disclosure, focus can stay on the opener and proceed into the panel. If a floating panel deliberately moves focus on entry, choose and test a meaningful target. Keep the rest of the page operable in a non-modal design. When closing hides the focused element, return focus to the opener or a useful replacement. Check what happens to drafts and history on close, reopen and expiry, and explain any loss before people rely on the feature.

### Send, wait and recover

Keep focus and reading position stable when a reply arrives. Show when a response is being prepared, ready or interrupted. For streaming, avoid announcing every token. Decide whether to announce complete messages, meaningful chunks or a short completion notice. Test the choice with supported screen readers while someone is reading history or typing. Give people control over when to move to the latest reply.

If a response can be interrupted, offer ‘Stop generating’. Where you retain partial output, identify it and make retry behaviour clear. If sending fails, retain the unsent message where possible and offer retry without repeating accepted messages. Avoid unnecessary time limits and make any expiry, available extension and recovery route clear.

### Provide another route and protect the task

Give concise replies and make next actions explicit. Identify whether a person will take over, when support is available and what information will be shared. Ask before transferring conversation details where handoff needs permission. Keep the alternative usable if chat fails or scripts are blocked. Use [Support, Escalation and Handoffs](../../journeys/support-escalation-and-handoffs/guide.md#carry-the-task-across-a-handoff) for the support journey. If the chatbot can perform consequential actions, show the details for review and obtain confirmation before acting.

### AI disclosure

Use AI disclosure to make material AI involvement understandable wherever an agent contributes to an experience, including generated content, recommendations, summaries, background actions and transfers between a person and an automated service. Do not restrict the disclosure to a chatbot welcome message. Explain in plain language what AI contributed, the purpose and meaningful limitations, who is responsible for the outcome and where someone can question or correct it. Identify the accountable service and named human owner, with an accessible support or challenge route. Distinguish AI-generated or proposed content from human-reviewed, verified or committed outcomes; do not imply review or verification that did not occur.

Put disclosure next to the material content or decision, before reliance or consequential action and again when material involvement changes. Use readable text and semantic structure; an icon, hover-only tooltip, colour, watermark or general terms link is not sufficient on its own. In a conversation distinguish human, AI and system status messages, and disclose handover or a return to automated handling. Keep the indication accessible when content is streamed, copied, exported or displayed through an assistive or agent-mediated route where that context can be carried; do not announce every token. Where relevant explain what sources and information were used, evidence limits, uncertainty, applicable memory and data reuse, and provide a route to inspect or correct them without exposing confidential information. Do not treat disclosure as consent, permission, approval or a reason to remove a comparable non-agent route. Follow [Task delegation](../../journeys/support-escalation-and-handoffs/guide.md#task-delegation) when the agent acts and [Review before delegated action](../../journeys/showing-what-changed-before-confirmation/guide.md#review-before-delegated-action) when approval is needed.

Use the candidate [LGIR+S criteria LGIRS-1.6, 1.7, 1.9 and 2.9](https://github.com/Double-FW/LGIR-S-Agentic-Experience-Principles/blob/main/SPECIFICATION.md#lgirs-1-6) for involvement, scope and memory, sources and another route. Test comprehension and comparable outcomes with people using relevant access routes; record evidence limits rather than declaring conformance from a label. The criteria are draft guidance, not a certified conformance scheme.

### Conversational clarification

Ask for clarification when ambiguity changes the intended task, entity, scope, constraint, consequence or authorisation and cannot safely be resolved from the available information. Do not ask people to repeat details already supplied or require unnecessary disclosure; distinguish what is known, uncertain and missing. A low-impact, reversible assumption can be stated and corrected without blocking useful progress. For consequential, irreversible, costly or privacy-sensitive action, stop the affected action until the necessary ambiguity is resolved and authorisation is obtained. Clarification is not confirmation of the final action.

Ask one focused question at a time or group tightly related questions, in plain language. State what needs deciding and why it affects the outcome. Offer a small set of meaningful, mutually distinguishable options when available, with no misleading default, and allow a free-text alternative, correction, “not sure”, skip where safe or exit. Avoid asking a yes/no question about multiple alternatives; give each option a visible label and accessible name. Keep the original goal and relevant context available to reread, use ordinary links/buttons or native choice controls where appropriate, and provide another accessible input or support route rather than forcing speech, memory or a timed response.

When someone answers, acknowledge the resolved choice and carry it into the revised plan; if uncertainty remains, give useful partial progress or route to support rather than repeating identical questions. Keep earlier valid answers, allow revision, and invalidate dependent assumptions when the choice changes. Do not treat silence, inferred intent, an ambiguous reply or a highlighted option as approval; record confirmed scope separately from suggested actions. Use [Task delegation](../../journeys/support-escalation-and-handoffs/guide.md#task-delegation), [Review before delegated action](../../journeys/showing-what-changed-before-confirmation/guide.md#review-before-delegated-action) and [AI disclosure](#ai-disclosure) where applicable. Keep transcript navigation and focus stable; make the question and any status change available without repetitive token announcements. Test an ambiguous request, correction, no reply, contradicted context and an unavailable choice, including an agent-mediated and non-agent route. Assess whether the person understands what they are deciding and retains control; use the [LGIR+S candidate principles](https://github.com/Double-FW/LGIR-S-Agentic-Experience-Principles/blob/main/SPECIFICATION.md) as draft design guidance, not conformance evidence.

<span id="reference-implementation"></span>

## Build this pattern

[Build Chatbots from the prompt and acceptance scenarios](build.md).


This standalone fixture demonstrates an in-flow panel, labelled composer, controlled announcement, stop action and latest-reply link. Copy it into an HTML file to try it. It generates a fixed local reply and keeps messages and drafts in memory until reload. The support link points to a local example section. Replace that section with working support for a real service. Use the production checks below for transport failures, streaming and handoff.

[View the original code for this example](https://github.com/Double-FW/Cosmos-UX-Design/blob/6195ccd6b7c30e7ebf35eef7357aaedd11f8e068/Chatbots.md#L55-L180)

The example announces status through a single region and leaves the transcript available through normal navigation. Render plain message text as text. If your product supports formatted replies, audit its renderer and let people use headings, lists, links and controls with the same semantics as on the rest of the site.

## Testing Approach and ACT Scripts

Test the supported variants. Record the method, browser and assistive technology where relevant, and compare the observed result with the expected behaviour.

<span id="testing-notes"></span>

Run these checks on the integrated host page. Record the supported browser, device, assistive technology and observed result. Use fictitious conversations and controlled responses to exercise delays and failures. Inspect names, relationships, hidden states, focus and retry behaviour with automated checks where possible. Observe actual announcements and usability manually.

| Starting state and action | Expected result |
| --- | --- |
| <span id="chatbots-01"></span> Start with chat closed. Use Tab and a supported screen reader to find, open, navigate and close chat. In a separate run, block scripts. | The launcher identifies chat and exposes its state. Focus is usable after closing. Hidden controls are skipped and the alternative support route is available. |
| <span id="chatbots-02"></span> Type multiple lines and send using the named button. Test any optional keyboard shortcut with input-method composition. | Enter allows a line break in the textarea and the message is sent only through the intended action. The composer has a clear name and remains usable. |
| <span id="chatbots-03"></span> Send a message, begin a new draft or read earlier messages, then let the reply arrive. Repeat with streamed responses and rapid updates where offered. | The draft and reading location remain usable. Feedback identifies progress and completion without repeating the transcript or individual tokens. The latest reply and older messages can be reached on demand. |
| <span id="chatbots-04"></span> Stop a pending response, retry after a failed request, and close and reopen with a draft. | Stop prevents further output for the cancelled response. Partial output is identified if retained. A retry does not duplicate an accepted message, and any draft loss is explained. |
| <span id="chatbots-05"></span> Increase text size, then separately test a narrow viewport, forced colours and the touch keyboard. If the host uses a modal, test focus containment and return. | Chat and its support route stay operable. The composer and chat panel do not hide focused controls. The modal variant follows the [Modal Dialogs](../modal-dialogs/guide.md) checks. |
| <span id="chatbots-06"></span> Ask a question outside the tool’s scope and follow the human support or alternative route. If handoff is offered, try accepting and declining the transfer. | The service explains the route and any wait or data transfer. People can continue safely in either case. |
| <span id="chatbots-12"></span> Test synthetic AI-only, human-reviewed, proposed and confirmed items, actor changes, source limits, screen reader, reflow, available export context and alternative route; assess comprehension. | People distinguish actual AI contribution and verified state, know who is responsible and can challenge or choose another route. |

Use the [Accessible Chatbot Testing Brief](https://github.com/Double-FW/Accessible-Chatbots/blob/c6da49d3bb35d51393898a5c117aa89cc5d6ed63/Accessible_Chatbot_Testing_Brief.md) for a fuller test matrix, including long histories, embeds, reauthentication, attachments and voice if supplied.

### Specialist variant checks

Apply the local checks to actual variants; imported rules or suites apply only within their own scope.

| Method and action | Expected result |
| --- | --- |
| <span id="chatbots-13"></span> Use fictitious ambiguous low-risk and consequential requests, free text and option selection, correction, no reply, unavailable choices, keyboard, screen reader and alternate route; inspect actual action logs. | The person can resolve the ambiguity, correct or decline the proposal and retain control, with no action attributed to silence or assumption. |

### Related W3C ACT rules

Apply these proposed rules where their applicability conditions are met. Use the pattern checks above to verify behaviour and outcomes beyond their scope.

- [Button has non-empty accessible name (97a4e1)](../../qa/w3c-act/97a4e1.md)
- [Form field has non-empty accessible name (e086e5)](../../qa/w3c-act/e086e5.md)
- [Scrollable content can be reached with sequential focus navigation (0ssw9k)](../../qa/w3c-act/0ssw9k.md)

## Sources

- [Double-FW: LGIR+S Agentic Experience Principles](https://github.com/Double-FW/LGIR-S-Agentic-Experience-Principles/blob/main/SPECIFICATION.md) (candidate criteria)

- [Double-FW Inclusive Chatbot Interface Reference](https://github.com/Double-FW/Accessible-Chatbots/blob/c6da49d3bb35d51393898a5c117aa89cc5d6ed63/Inclusive_Chatbot_Interface_Reference.md) and [Accessible Chatbot Testing Brief](https://github.com/Double-FW/Accessible-Chatbots/blob/c6da49d3bb35d51393898a5c117aa89cc5d6ed63/Accessible_Chatbot_Testing_Brief.md)
- [W3C technique ARIA23: Sequential information updates](https://www.w3.org/WAI/WCAG22/Techniques/aria/ARIA23)
- [W3C Understanding Status Messages](https://www.w3.org/WAI/WCAG22/Understanding/status-messages.html)
- [W3C ARIA Authoring Practices Guide: Modal Dialog](https://www.w3.org/WAI/ARIA/apg/patterns/dialog-modal/)
- [GOV.UK Service Manual: Using chatbots and webchat tools](https://www.gov.uk/guidance/using-chatbots-and-webchat-tools)
- [Button has non-empty accessible name (97a4e1)](https://www.w3.org/WAI/standards-guidelines/act/rules/97a4e1/proposed/)
- [Form field has non-empty accessible name (e086e5)](https://www.w3.org/WAI/standards-guidelines/act/rules/e086e5/proposed/)
- [Scrollable content can be reached with sequential focus navigation (0ssw9k)](https://www.w3.org/WAI/standards-guidelines/act/rules/0ssw9k/proposed/)
