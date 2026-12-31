---
title: Informed Choice and Preferences
description: Help people understand the terms, compare options and control their preferences.
---

# Informed Choice and Preferences

Give people the information and controls they need before they commit, then make it easy to review or change their choice. A well-labelled button can still lead to a poor decision if the cost appears later or an optional extra is selected by default.

## Contents

- [Show what the choice means](#show-what-the-choice-means)
- [Make choices comparable](#make-choices-comparable)
- [Ask only for what the task needs](#ask-only-for-what-the-task-needs)
- [Defaults and preferences](#defaults-and-preferences)
- [Consent and cookie preferences](#consent-and-cookie-preferences)
- [Contact preferences](#contact-preferences)
- [Permission requests](#permission-requests)
- [Worked example](#worked-example)
- [Checkpoints for the tester](#checkpoints-for-the-tester)
- [Sources](#sources)

## Show what the choice means

Put the total charge, any recurring amount and interval, significant conditions and what happens next near the decision. If a total depends on an outstanding choice, explain what is included and update the total before the person commits. Make genuine deadlines and availability specific and keep them consistent with the service’s information. Let people review and amend their choices before a consequential submission. See [Call to Action](../patterns/call-to-action/guide.md) and [Forms](forms.md).

If a material detail changes after the person has reviewed it, use [Showing What Changed Before Confirmation](../journeys/showing-what-changed-before-confirmation/guide.md) to present the new details and obtain a fresh decision.

## Make choices comparable

Use direct labels that describe what happens, such as ‘Accept optional cookies’ and ‘Decline optional cookies’. Keep alternatives visible and reachable at the decision point. Check that styling, reading order and focus order let people discover the available routes. See [Labels](labels.md) and [Keyboard Navigation](keyboard-navigation.md).

## Ask only for what the task needs

Ask for required information when it is needed and explain its purpose if it is unclear. Offer a route without an account where the task can be delivered that way. For example, let someone buy a one-off ticket as a guest and offer an account separately. Explain any actual account requirement before the person starts.

## Defaults and preferences

Keep optional purchases and permissions unselected so the person can choose them explicitly. Identify the current state in text and expose it through the control. Make it clear which preferences are optional and what accepting or declining changes. Offer a visible settings route for checking or changing them later. Confirm changes and ensure the settings screen and actual behaviour agree. See [Notifications and Status Messages](../patterns/notifications-and-status-messages/guide.md#persistent-inline-feedback).

## Consent and cookie preferences

Use a cookie or storage preference notice to explain why the service uses storage or similar technologies and to obtain a deliberate choice for optional uses. Distinguish storage needed for the service from optional purposes such as analytics, personalisation or marketing. Have the accountable privacy owner determine the actual purpose, applicable requirements, exemptions, partners, retention and change rules; this is interaction guidance, not legal advice. Use a concise named region and plain language, with equally discoverable, clearly labelled Accept optional and Reject optional actions and a route to detailed settings. Group distinct optional purposes with labelled native choices and their current states; keep these off initially unless an applicable previously expressed choice is being restored. Continued browsing, scrolling, dismissing a notice or choosing a necessary service function must not be taken as acceptance.

Prefer an in-flow notice where possible; if genuinely modal, follow the [Modal Dialogs](../patterns/modal-dialogs/guide.md) contract, including an accessible refusal and exit. Avoid covering focus or essential task controls at zoom, and do not use countdowns, ambiguous buttons, unequal effort or mandatory account creation for refusal. Explain the actual selection and give a clear save or apply action when needed. Show confirmation only when the preference is applied. Offer a persistent, accessible link to settings where the choice can be inspected, changed or withdrawn as readily as given. Respect the current refusal while it applies; explain material changes rather than repeatedly asking after a refusal. If persistence fails, distinguish the proposed state from the applied state and keep optional processing that requires permission inactive without a valid choice. Test actual storage, requests and downstream processing before consent, after accept, after refuse, on reload and after withdrawal; do not treat a visual toggle or cookie alone as proof of the underlying effect. Record residual retention, scope and known limits without promising erasure. Use the [GOV.UK cookie banner](https://design-system.service.gov.uk/components/cookie-banner/) as an implementation example in its service context.

## Contact preferences

Use contact preferences to let people choose suitable communication channels, purposes and frequency. Separate essential service messages (such as a requested receipt or safety-related service notice as defined by the service owner) from optional offers, research invitations and reminders. Explain which communications cannot be turned off for the chosen service, why, and what alternatives are available; do not label optional marketing as essential. Provide independently labelled choices for relevant purpose, channel, timing and language or accessible format where supported. Explain whether each choice applies to a particular service, subscription, account or contact address. Respect an access preference without asking for disability disclosure to use it. A contact address being verified does not imply permission to send optional messages.

Show confirmed destinations safely and provide an accessible route to correct or verify a changed contact using [Contact verification](../journeys/authentication/guide.md#contact-verification). Let people manage optional choices without pressure and provide a findable route to unsubscribe or revise a particular preference. Avoid requiring an inaccessible channel just to change it; use proportionate approved identity checks. Explain whether a change is immediate or queued and any remaining essential messages, and confirm the actual applied state. Keep draft changes distinct from accepted preferences and preserve them on failure; ensure the service's delivery systems honour the effective scope, including suppression and withdrawal, rather than merely changing UI state. Do not expose sensitive preference details to unauthorised people or in unnecessary notifications. Test all offered channels and purpose combinations, persistence and actual synthetic delivery, including refusal, partial changes, failure, unsubscribing and alternative routes.

## Permission requests

Request access to a device capability, data or service only when the current task needs it. Identify the requesting service, specific resource, purpose, duration or recurrence, scope, and what granting, declining or withdrawing means. Offer a lower-access alternative where it can achieve the same essential result; for example, enter an address instead of sharing precise location. Use a native platform or browser permission prompt where required, preceded only by necessary, accessible context and a deliberate action. Do not impersonate the platform prompt, force repeated prompts, obscure refusal or bundle unrelated resources. Distinguish the service's own setting from the permission actually granted by the platform or account.

Use the least access needed and check the current permission at the point of use. Handle not requested, pending, granted, limited, denied, restricted, expired and revoked states where the platform supports them. Do not treat dismissal, an expired grant or the presence of a disabled switch as approval. After denial explain the specific unavailable feature and provide a usable alternative; offer a route to the appropriate settings when a person deliberately wants to change the decision. Keep unrelated work available. After revocation, prevent new use requiring the grant, reconcile in-flight activity and explain retained data or completed effects; revoking a permission is not necessarily deletion or undo. Show actual permission state after returning from settings or resuming a task. Agent authority is separate from platform permission: a permission to use a resource is not authorisation for any agent action with it. Use [Task delegation](../journeys/support-escalation-and-handoffs/guide.md#task-delegation) for authority. Test with synthetic resources on supported platforms, including denial, limited grants, background expiry, revocation, settings return and a non-permission route where applicable.

Use [local choice and permission checks 05–07](../journeys/refusal-cancellation-and-exit/guide.md#refusal-cancellation-and-exit-05) and their [acceptance scenarios](../journeys/refusal-cancellation-and-exit/build.md#verification-and-acceptance); record actual applied state, not just the control appearance.

## Worked example

A service sells a ticket and offers an optional flexible booking add-on. The initial total excludes the add-on. If the person selects it, show the new total and what flexibility it provides before they submit. The checkout displays the same total at confirmation. If the add-on can be changed after purchase, explain where and under what conditions.

## Checkpoints for the tester

| Method and action | Expected result |
| --- | --- |
| Start from the offer and continue to the final decision. Review the total, options and conditions with keyboard and screen reader navigation. | The person can tell what the decision costs or permits. Any change is explained before commitment. |
| Start a fresh session, decline optional choices, then return and edit preferences. | Optional extras start unselected. The chosen state stays in effect and can be checked and changed later. |
| Try the guest and signed-in routes where both are available. Inspect the required fields. | Each route asks for the information it needs. Any account requirement is explained before the task begins. |
| Inspect actual storage and requests in a synthetic fixture before choice, accept/refuse, purpose settings, reload, withdrawal, failed save, reflow and keyboard/screen reader. | The shown choice and actual processing agree, including refusal and withdrawal; no consent inferred from dismissal. |
| Use synthetic delivery logs; test purpose and channel combinations, changed address, unsubscribe, timing, partial or failed update, accessible alternative and retention. | Actual contact delivery matches the confirmed preferences, and optional choices remain independently revisitable. |
| Test contextual prompting, native platform denial, dismissal, limited grant, expiry/revocation, settings return, actual resource calls and alternative route. | Only authorised access occurs, the applied state matches the platform, and refusal or withdrawal does not obstruct unrelated tasks. |

See [Alternatives to Deceptive Patterns](alternatives-to-deceptive-patterns.md) for related journey checks.

## Sources

- [GOV.UK: Cookie banner](https://design-system.service.gov.uk/components/cookie-banner/) (service implementation example)
- [Android: Request runtime permissions](https://developer.android.com/training/permissions/requesting) (platform example)
- [Double-FW: LGIR+S](https://github.com/Double-FW/LGIR-S-Agentic-Experience-Principles/blob/main/SPECIFICATION.md) (draft agentic criteria)
