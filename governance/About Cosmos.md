---
title: "About Cosmos"
description: "Learn how to turn a user task into an inclusive design pattern or service journey using a brief, Gherkin scenarios and evidence."
document_type: "methodology_guide"
language: "en-GB"
---

# About Cosmos

**Cosmos** (noun) can mean any complete, self-inclusive system marked by order or harmony. [Dictionary.com](https://www.dictionary.com/browse/cosmos) · [Merriam-Webster](https://www.merriam-webster.com/dictionary/cosmos)

That dictionary meaning gives this repository its name and purpose. Cosmos aims to establish order and harmony in both design systems and the user experiences they support. In a design system, that means giving teams a shared understanding of how patterns behave and fit together. For the people using the product, it means being able to predict what an action will do, find the next step and recover when something changes, using the ways of interacting that work for them.

Imagine someone wants to check when an order will arrive. They see a control labelled ‘Delivery times’. Before they use it, can they tell whether it opens details here or takes them to another page? Can they reach it with their usual input method, find the details once they open, and carry on with the order? These are design decisions, and each gives the team something concrete to build and check.

Cosmos helps people and AI agents make those decisions together. Its guides explain how common patterns work, why a particular behaviour helps and what needs to happen in the interface. A build companion turns that explanation into a brief, examples of behaviour and a verification plan. Teams can use the same method for a single control or a journey across several screens, services and teams.

## Contents

- [Think in tasks and behaviours](#think-in-tasks-and-behaviours)
- [Follow the method](#follow-the-method)
- [Try it with one pattern](#try-it-with-one-pattern)
- [Put the brief to work with an AI agent](#put-the-brief-to-work-with-an-ai-agent)
- [Use the same method for a journey](#use-the-same-method-for-a-journey)
- [Match the evidence to the question](#match-the-evidence-to-the-question)
- [Use what you learn to improve the design](#use-what-you-learn-to-improve-the-design)

## Think in tasks and behaviours

A **pattern** is a reusable response to a task. A disclosure helps someone reveal optional details where they are. A link takes them to another destination. A service pattern can be larger. Saving and resuming helps someone leave a task and return to the right place later, with enough context to carry on. The task tells you which pattern fits and what a successful outcome looks like.

**Behaviour** is what people can find and do before, during and after an action. It includes the label they encounter, where focus stays or moves, what becomes available, what feedback they receive and what happens if something fails. Some of that behaviour is visual. Some is available through keyboard focus, speech input or the names, roles and states exposed to assistive technology. Check that these ways of using the interface support the same task.

A **variant** is a version with a meaningful difference in behaviour or implementation. A browser-native disclosure and a custom button disclosure can meet the same user need. The browser supplies opening and closing behaviour for the native version. With a custom version, the implementation has to keep the button's state, the panel's visibility and the reading and keyboard order in step. When those responsibilities change, the checks change too. [Disclosure guide](../patterns/disclosure/guide.md) · [Component Semantics Contract](../contracts/Component%20Semantics%20Contract.md)

## Follow the method

| Step | What to do | What to carry forward |
| --- | --- | --- |
| 1. Describe the task | Say what someone wants to do, where they start and how they know they have finished. Identify the ways they might use the service and where they could get stuck. | A user outcome, starting point and completion condition. |
| 2. Choose the behaviour | Read the relevant guide, compare variants and decide what the person should be able to find, operate and understand. Identify shared practices and existing host components. | A design decision with a reason and the applicable sources. |
| 3. Write a build brief | Start from **Build this pattern**. Add the host product, design system, content, inputs, browsers, assistive technology and dependencies you know about. Record any assumptions and who can confirm them. | A brief someone can build from and a retrieval pack for decisions that need more context. |
| 4. Agree the examples | Use Gherkin to describe the important starting states, actions and observable outcomes. Include failures, alternatives and return routes where the person needs them. | Scenarios with stable IDs that can travel with design, implementation and QA. |
| 5. Specify the semantics | Complete the [Component Semantics Contract](../contracts/Component%20Semantics%20Contract.md#contract-template) for each materially different variant. Record names, roles, states, relationships, focus, feedback and fallback. Compare the contract with the rendered interface. | The agreed behaviour and a record of how the host delivers it. |
| 6. Check the experience | Choose suitable browser assertions, technical checks with assistive technology and tasks for participant research. Record what happened in the supported environment. | Findings and evidence tied to the scenario, build and conditions tested. |

The **guide** teaches the design decision and the alternatives. The **build brief** specifies the work in a particular product. The **retrieval pack** tells the reader or agent which source sections to consult and what decision each informs. The **verification plan** shows how to check the outcome. Keeping those connections visible lets a designer explain a decision, an agent carry it into a build and a tester trace an observation back to the expected behaviour. [Using the guides](../README.md#using-the-guides)

If you are designing something new, begin with the part of the task you understand. Look for existing patterns with the same behaviours and reuse their guidance. Describe the new combination or state in your own brief. For example, a form in a drawer needs the drawer's focus behaviour, the form's error recovery and a decision about what happens to an unfinished edit when the drawer closes. Write a scenario for that decision and carry it into the combined contract and verification plan. [Drawer](../patterns/drawer/guide.md) · [Form Error Recovery](../journeys/form-error-recovery/guide.md)

## Try it with one pattern

Suppose people want to read delivery details without leaving their basket. The details are supplementary. A disclosure lets them read the information in place and return to what they were doing. If the information includes a charge or condition they need before committing, show it where they make that decision. A nearby help link can still lead to fuller information on a separate page. Name the two controls so people can predict the result of each. [Disclosure](../patterns/disclosure/guide.md) · [Affordances, Signifiers and Design Conventions](../practices/affordances-signifiers-and-design-conventions.md#build-this-pattern)

Turn the decision into a short Gherkin example. **Given** describes the starting state, **When** describes what happens and **Then** describes an observable result. **And** adds another condition, action or outcome to the preceding step. [Gherkin reference](https://cucumber.io/docs/gherkin/reference/)

```gherkin
Feature: Read delivery details while reviewing the basket

  Scenario: Open the delivery details and continue to the help link
    Given the delivery details are closed
    And the named disclosure trigger has keyboard focus
    When the person presses Enter
    Then the details open on the current page
    And the trigger retains focus and exposes its expanded state
    And the next Tab reaches the help link inside the details
```

There is a design choice in each line. Starting with keyboard focus makes the test repeatable. Keeping focus on the trigger lets the person open the details and decide whether to move into them. Putting a link inside the details gives the tester a way to check that newly available actions appear in the expected order. Give closing its own scenario and check that the link is skipped once the details close. Check the visible state and use a supported screen reader to check what is communicated. [Build Disclosure](../patterns/disclosure/build.md)

Scenarios are useful in a design conversation before any code exists. To run them in a test runner, connect each step to actions and assertions in the host. Keep steps specific enough that someone else can reproduce them. A result such as ‘the next Tab reaches the help link’ gives both the implementer and the tester a clear expectation. [Check the outcomes with Cosmos QA](../README.md#check-the-outcomes-with-cosmos-qa)

## Put the brief to work with an AI agent

Start the agent session with the task and the relevant Cosmos guide and companion. Include the host components or framework, the design system and the evidence you have. Give the agent an outcome to deliver and enough context to make reversible decisions. Ask it to identify material gaps that need input from a designer, tester, research owner or service owner.

A short brief might look like this.

```text
Task
Let someone read delivery details without leaving the basket.

Host
Use the existing basket page, design tokens and approved components.
Use the project's confirmed browser, input and assistive technology scope.

Behaviour
Use the Disclosure guide and build companion. Keep essential delivery
charges visible before commitment. Put supplementary details in a
disclosure and use a separate, clearly named link for the help page.

Delivery
Confirm the applicable variant and record its semantics contract.
Specify open, close and fallback scenarios. Build the variant and
return the source decisions, changes, fixture and observed evidence.
Flag decisions that need human input and checks still to be run.
```

Ask the agent to connect each important requirement to its source, scenario and proposed check. If it chooses a host component, it should inspect what the component actually renders and how it behaves in context. If the host variant differs from the example, carry the reason and the changed expectations into the contract. A team member can then review the adapted design and run the checks using the same starting conditions. [Agent instructions for delivery](../AGENTS.md#integrate-cosmos-into-agent-led-delivery)

## Use the same method for a journey

Imagine checkout is interrupted just after someone starts a payment. The person needs to get back to the right basket, find out what happened to the payment and decide what to do next. A sign-in screen, basket and support link could each work on their own while the person still loses the information they need in the transfer. Write the journey brief from the point of interruption through to resolution.

| Moment | Question to answer | Cosmos guidance |
| --- | --- | --- |
| Return after the interruption | Can the person recognise what happened and use an accessible route back? | [Authentication](../journeys/authentication/guide.md) · [Saving and Resuming a Task](../journeys/saving-and-resuming-a-task/guide.md) |
| Recover the basket | Are valid choices available? Can they see what changed before making a new commitment? | [Baskets and Checkout](../journeys/baskets-and-checkout/guide.md) · [Showing What Changed Before Confirmation](../journeys/showing-what-changed-before-confirmation/guide.md) |
| Establish the payment outcome | Can they tell whether payment succeeded, failed or is still pending? Is there a usable next action? | [Baskets and Checkout](../journeys/baskets-and-checkout/guide.md) · [Notifications and Status Messages](../patterns/notifications-and-status-messages/guide.md) |
| Reach support if needed | Can they pass their reference to an available channel and know who will act next? | [Support, Escalation and Handoffs](../journeys/support-escalation-and-handoffs/guide.md) |

In the journey brief, record what information survives a handoff, what needs fresh review, who owns the next step and how someone can leave or recover. Then write scenarios that follow the same person through those changes. One checkout scenario starts with a successful payment whose browser response was lost. After reauthentication, the person can find the confirmed order without paying again. The team checks both what the interface communicates and how many payments the sandbox provider recorded. That is a single outcome with evidence from more than one component. [Interrupted checkout verification](../qa/journeys/interrupted-checkout.md)

## Match the evidence to the question

| Question | How to check it |
| --- | --- |
| Does the build expose the agreed role, state or focus destination? | Use a repeatable browser assertion in a known fixture. Record the build, starting conditions and observed value. |
| Can people use the pattern through the supported access methods? | Ask a technical tester to try the real interface with the supported browser and assistive technology combinations. Observe the information people receive, the reading and focus order and whether they can act. |
| Can someone understand the choice and finish or recover independently? | Observe people with relevant access needs using a representative task. Record what they were able to do, what help they needed and what they told you about the experience. |
| Does the decision depend on business policy, a provider or a real handoff? | Confirm the decision with the responsible owner and test the integration in an authorised environment. Record simulated outcomes as fixture evidence. |

An agent can run repeatable checks, record observations and flag gaps. Give human testers a starting point, a task and an expected result for anything that depends on real assistive technology or judgement. Involve users when the question is about finding an action, understanding a consequence or completing the task. Record which checks passed, failed, were blocked or are still planned. Keep design expectations, standards evidence and user observations linked to their own sources. [Choose and record evidence](../testing-matrix/README.md) · [Decide where people enter the workflow](../AGENTS.md#decide-where-people-enter-the-workflow)

## Use what you learn to improve the design

A scenario gives the team something to revisit when an experience falls short. If people miss the delivery explanation, look at whether its label predicts the content and whether they encounter it when they need it. If they can open the disclosure but lose their place afterwards, revisit the focus and reading sequence. If they can navigate each checkout screen but still cannot tell whether they paid, revisit the information carried across the handoff.

Update the brief, contract and scenarios together when the intended behaviour changes. Keep the expected and observed outcomes in the record, with any owner decisions and evidence still needed. That gives the next designer, implementer or agent enough context to improve the pattern without rediscovering why it works the way it does. [Record and reuse evidence](../testing-matrix/README.md#record-and-reuse-evidence)
