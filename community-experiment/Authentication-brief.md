# Authentication participant brief

Build a sign-in and recovery journey for a customer returning to a saved booking. Supply a fictitious account, password visibility control, single-field code with a leading zero, expired-code response and alternative after loss of the usual device. Label simulated services and record untested provider dependencies.

Prove access, recover when a method fails and return to the authorised task. Agree enrolment, sign-in, additional verification, session expiry, recovery and sign-out with the identity owner. Confirm approved methods, assurance, devices, third-party returns, retained work, supported password managers and no-script route. Use fictitious accounts in tests.

The example suggests an email address and sample routes. The host owns its identifier and endpoints. Use username, current-password, new-password and one-time-code tokens for their respective purposes. Use numeric inputmode only for digits-only text codes. WCAG 2.2 SC 3.3.8 applies at each authentication step. Document the applicable alternative, assistance mechanism or specified exception. A passkey is a recommendation conditional on assurance, platform and recovery.

Make the password visibility control a non-submit button (type="button") so toggling never submits the form. Restore masking when the form is submitted and when the person returns to the page through browser history, so a revealed password is not left exposed.

Use native HTML where it supplies the behaviour. Use host components and brand tokens where they preserve these outcomes. Before coding, copy the [Cosmos semantics contract template](https://github.com/Double-FW/Cosmos-UX-Design/blob/4925821776bbea3a5d837fac212581442a8c99e6/Component%20Semantics%20Contract.md#contract-template) for each materially different variant. Record names, roles, states, relationships, focus, keyboard commands, feedback, fallback, recovery and the supported environments. Mark unresolved host decisions. Deliver the implementation, the contract reconciled against the rendered interface, and evidence against the [Authentication matrix row](https://github.com/Double-FW/Cosmos-UX-Design/blob/4925821776bbea3a5d837fac212581442a8c99e6/testing-matrix/Design%20Patterns.md#L38). Accept each applicable scenario only with observed evidence. Record pass, fail, not applicable, not run or cannot tell and explain exclusions and gaps.

```gherkin
Feature: Authentication

  Scenario: AUTH-P2-01 — The person uses a password manager or pastes credentials and submits
    Given the sign-in form offers a labelled identifier and initially masked password
    When the person uses a password manager or pastes credentials and submits
    Then assisted entry works and an approved sign-in proceeds without forced recall or transcription

  Scenario: AUTH-P2-02 — The person activates Show password then Hide password by keyboard
    Given a visibility button is available beside a filled masked password
    When the person activates Show password then Hide password by keyboard
    Then masking and the next-action name change together, the value survives and focus stays on the button

  Scenario: AUTH-P2-03 — The person pastes a complete code beginning with zero
    Given a single labelled text field requests a one-time code
    When the person pastes a complete code beginning with zero
    Then the entire code including the zero remains available for submission

  Scenario: AUTH-P2-04 — The person submits it and requests a replacement
    Given a code sent to the indicated destination has expired
    When the person submits it and requests a replacement
    Then feedback explains expiry and the reachable resend route lets them continue without repeating unrelated details

  Scenario: AUTH-P2-05 — The person submits the form
    Given a required field is empty or the identity service declines sign-in
    When the person submits the form
    Then a field error identifies what to correct, while a service refusal gives an actionable form-level message without revealing account state

  Scenario: AUTH-P2-06 — They request recovery for a known and an unknown identifier in separate test runs
    Given the customer cannot use their normal authenticator
    When they request recovery for a known and an unknown identifier in separate test runs
    Then both receive consistent public responses and an eligible customer can complete the approved recovery route without sharing secrets with support

  Scenario: AUTH-P2-07 — The person cancels the platform prompt or lacks their usual device
    Given the service offers passkey enrolment or sign-in
    When the person cancels the platform prompt or lacks their usual device
    Then they return to an identifiable step with an approved usable alternative

  Scenario: AUTH-P2-08 — The provider returns an error or the person cancels
    Given sign-in delegates verification to another provider
    When the provider returns an error or the person cancels
    Then the service identifies the current step and offers a reachable retry or alternative

  Scenario: AUTH-P2-09 — They encounter the warning and then reauthenticate after expiry
    Given the person has eligible unfinished work in an expiring session
    When they encounter the warning and then reauthenticate after expiry
    Then they understand the available time and retained work and return to the authorised task with eligible progress and no credentials saved in the draft

  Scenario: AUTH-P2-10 — They follow the baseline form or offered accessible sign-in route
    Given the person needs sign-in with scripts blocked
    When they follow the baseline form or offered accessible sign-in route
    Then they can authenticate and return to the intended task

  Scenario: AUTH-P2-11 — A person enrols using a supported method and later signs out
    Given the service offers enrolment and sign-out
    When a person enrols using a supported method and later signs out
    Then they can identify completion at each step and protected content requires fresh authorisation after sign-out

  Scenario: AUTH-P2-12 — The person enlarges text, narrows the viewport and enables forced colours in separate runs
    Given a sign-in error appears beside the form
    When the person enlarges text, narrows the viewport and enables forced colours in separate runs
    Then the error, next step and focused control remain readable and reachable

  Scenario: AUTH-P2-13 — The person activates the visibility button with Enter or Space
    Given a visibility button is available beside a filled masked password
    When the person activates the visibility button with Enter or Space
    Then the password visibility changes and the form is not submitted

  Scenario: AUTH-P2-14 — The person reveals the password, submits, then returns through browser history
    Given a visibility button has revealed a password
    When the person reveals the password, submits, then returns through browser history
    Then the password is masked again after submission and when the page is restored
```

Scenario IDs map to the following checks in scenario order. AUTH-P2-01 → CTL-118, CTL-134 · AUTH-P2-02 → Authentication check 1 · AUTH-P2-03 → CTL-116, Authentication check 2 · AUTH-P2-04 → Authentication check 2 · AUTH-P2-05 → PRACTICE-FORM-02 · AUTH-P2-06 → Authentication check 4 · AUTH-P2-07 → Authentication check 3 · AUTH-P2-08 → Authentication check 4 · AUTH-P2-09 → CTL-197, CTL-198, CTL-199 · AUTH-P2-10 → Authentication check 6 · AUTH-P2-11 → PRACTICE-MULTI-01 · AUTH-P2-12 → Authentication check 6 · AUTH-P2-13 and AUTH-P2-14 → no existing canonical check; added to cover the toggle type and re-masking.
