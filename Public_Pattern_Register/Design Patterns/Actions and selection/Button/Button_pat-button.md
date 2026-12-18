# Button

**Pattern ID:** `pat-button` · **Category:** Actions and selection

## 1. UX design guide

Use a button when someone wants to make something happen. In an order settings form, **Save changes** submits the form. **View past orders** is a link if it simply takes someone to another page. Decide based on what the control does, even if the two controls look similar or saving ends on a confirmation page.

### Design the whole action

1. **Find it.** Place **Save changes** where someone finishes making changes. Use words that say what they will do. When a button has a visible text label, keep that text in the name exposed to assistive technology. This lets someone refer to it by the words they can see.
2. **Use it.** Someone can click or tap the button, move keyboard focus to it with Tab and press Enter or Space, or use a supported speech input tool to name or select it. Focus is the place where the next keyboard action takes effect. Make it easy to see and keep it clear of overlapping content. Test the full click or tap area, particularly next to another action.
3. **Know what happened.** If saving takes time, show that it is in progress and prevent a second submission while it is pending. When it completes, leave a clear result near the action. Make the result available to assistive technology as well as visually. The person can then continue without hearing a sound or catching a brief toast.
4. **Recover.** If the save fails, say what happened, keep the changes, and let the person retry. Keep their place when the action leaves them on the same page. If the button opens a dialog or takes the person to a new step, the receiving pattern determines where focus goes.

### Choose the variant

| Situation | Design decision |
|---|---|
| **Submit or run an action** | Use a submit button for form submission. Use an ordinary action button for commands such as opening a dialog or removing an item from a draft. Give each an explicit type in HTML. |
| **Text, text with icon, or icon only** | Start with text. Treat a reinforcing icon as decorative. Use icon only when the action will be recognisable in context and has a clear accessible name, such as “Close”. A hover hint alone does not explain the control to touch users. |
| **Primary, secondary, compact, full width or floating** | These change emphasis or placement. Keep the same action and name, protect reading and focus order, and check that the whole target remains operable at zoom and on narrow screens. |
| **Unavailable or saving** | Explain the condition and how to resolve it. Let people submit to discover and correct validation errors when that is the better path. Use a genuine disabled state when the action is unavailable. During the short save in this example, retain focus, expose temporary unavailability and guard against duplicate operations. |
| **Consequential action** | Name the consequence, such as “Delete draft”. Keep refusal or cancellation easy to find. Consider review, confirmation or undo where the consequences warrant it. A prominent button and an obscure refusal route are a choice design risk. |

Use **Link** (`pat-link`) for navigation, **Toggle button** (`pat-toggle-button`) for a persistent pressed state, and the **Menu** (`pat-menu`) or **Split button** (`pat-split-button`) guidance for command choice. Use **Disclosure** (`pat-disclosure`) for reveal and hide, **Dialog** (`pat-dialog`) for modal focus and return, and **Button group** (`pat-button-group`) for arranging several actions. A button can be the trigger in each composition. The receiving pattern owns its extra state and focus rules.

Keep the label legible without clipping or losing meaning when it wraps or grows. Apply the host’s colour and focus treatment so the label, control and focus indicator can be identified in context. [Double-FW accessible typography](https://github.com/Double-FW/Accessible-Typography-for-UX-and-Brand-Systems/blob/main/Accessible_Typography_for_UX_and_Brand_Systems.md)

## 2. How to use the implementation prompt

1. Replace **Save changes** and the form example with the actual task. Specify what should happen on success and failure, and how someone continues.
2. For vanilla web, leave the organisation inputs as `null`. For integration, supply the design system’s button variant and version, brand tokens or guidance, and any framework or host version. Attach a representative page or link to a test fixture if the host is available.
3. Copy everything between the markers, including the fixture and scenarios. Review the returned implementation, screen reader walkthrough and technical report. Check the actual outcome, not just whether the button looks right.

## 3. Copyable implementation prompt

**Copy starts here**

### Task, host and integration

Implement **Button** (`pat-button`) for a simulated settings form. The person edits a display name and chooses **Save changes**. Target a browser using vanilla HTML, CSS and JavaScript. Use the native accessibility interface. Browser versions and assistive technology support are to be confirmed. Use this self-contained local fixture and simulate results without sending requests or modifying real records.

```yaml
implementation_mode: vanilla
design_system: null
branding_system: null
technical_framework: null
available_test_tools: []
```

When inputs are supplied, use the host’s documented component, event and accessibility behaviour and report any difference from the fixture. Return code or a host-specific specification if implementation access is unavailable. Do not assume a non-web host exposes HTML semantics.

### Behaviour and reference

Use a native `button`, an explicit type and the visible label as its accessible name. Use the native activation event or form submit event. Do not add Enter or Space listeners that replay native activation. For the temporary busy state, expose `aria-disabled="true"` on the focused button and enforce it in the submit path. Block repeated operations there, including form submission via another input. Restore availability on success and failure. A spinner, if added, is decorative when text supplies the same information.

The fixture demonstrates form submission, local state and feedback. The save is simulated and has no persistence. Its timer is a test aid. The checkbox is a test control, not a proposed product feature.

```html
<!doctype html>
<html lang="en-GB">
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Button fixture</title>
<style>
  body { font: 1rem/1.5 system-ui, sans-serif; padding: 1rem; }
  input, button { font: inherit; }
  button { min-block-size: 44px; min-inline-size: 44px; max-inline-size: 100%; }
  :focus-visible { outline: 3px solid; outline-offset: 3px; }
</style>
<main>
  <h1>Profile settings</h1>
  <form id="settings" data-accepted="0">
    <p><label>Display name <input name="displayName" value="Alex"></label></p>
    <p><label><input id="simulate-failure" type="checkbox"> Simulate a failed save</label></p>
    <button id="save" type="submit">Save changes</button>
  </form>
  <p id="save-status" role="status"></p>
  <p><a href="#help">Help with settings</a></p>
  <h2 id="help">Help</h2>
</main>
<script>
  const form = document.querySelector('#settings');
  const save = document.querySelector('#save');
  const status = document.querySelector('#save-status');
  let pending = false;
  form.addEventListener('submit', (event) => {
    event.preventDefault();
    if (pending) return;
    pending = true;
    const shouldFail = document.querySelector('#simulate-failure').checked;
    form.dataset.accepted = String(Number(form.dataset.accepted) + 1);
    save.setAttribute('aria-disabled', 'true');
    status.textContent = 'Saving changes…';
    setTimeout(() => {
      pending = false;
      save.removeAttribute('aria-disabled');
      status.textContent = shouldFail
        ? 'Changes could not be saved. Try again.'
        : 'Changes saved.';
    }, 700);
  });
</script>
</html>
```

### Interaction scenarios

| ID | Actor and starting state | Action | Outcome, feedback and continuation |
|---|---|---|---|
| BTN-01 | Person in the form, ready to act | Tab from the previous control to Save changes, or locate it with a screen reader or speech tool | Identify the action by name. The button has a visible focus indicator in keyboard navigation and is exposed as a button. |
| BTN-02 | Person with Save ready, success mode | Activate by mouse, touch, Enter, Space or supported speech input in separate runs | One save starts and completes. The status is available visually and to assistive technology. Keyboard focus stays on Save when activation started there. Continue to Help with Tab. |
| BTN-03 | Person with a save pending | Repeat activation or submit again through the form during the wait | One operation is accepted. The pending state is communicated and clears when saving finishes. |
| BTN-04 | Person with failure simulation selected and an edited name | Activate, read the failure, clear the simulation and retry | The edits remain, Save becomes available again, and the second attempt can succeed. |
| BTN-05 | Person reviewing a host integration | Inspect a consequential action and its alternatives | The label matches the outcome and refusal, cancellation or recovery is readily available where applicable. Record gaps rather than inferring user impact from styling alone. |

### Screen reader deliverable

Describe reading order and focus order separately. In this fixture, reading reaches the heading, field, test control and Save button, then the status when it has text, then Help. Keyboard Tab reaches the actionable controls and Help. The status is not a Tab stop. From the button, activate and check that progress or a terminal result is available without moving focus to the status. Return to earlier inputs if the action fails. Example wording is illustrative. Record actual announcements, including whether brief progress is coalesced or skipped. If the host cannot expose the experience, specify the missing capability and check.

### Verification and outputs

Return implementation files, a separate screen reader walkthrough, and a technical report with approach, decisions, variants, environment and checks. Use check IDs `BTN-Q01` through `BTN-Q05` for corresponding scenarios `BTN-01` through `BTN-05`. Use browser assertions and an applicable axe scan when available. Record scope, exact tools and evidence, and distinguish source inspection from runtime and direct assistive technology testing. Record expected and actual results with `passed`, `failed`, `not_run`, `blocked` or `not_applicable`. State why an unrun, blocked or inapplicable check has that status.

Use the [BBC GEL button examples](https://bbc.github.io/gel/components/buttons-and-ctas/) for action versus navigation and [WAI button interaction guidance](https://www.w3.org/WAI/ARIA/apg/patterns/button/) for keyboard and focus expectations. Review labels, prominence and refusal paths against the [Double-FW deceptive patterns evaluation brief](https://github.com/Double-FW/Deceptive_Patterns_and-Inclusive_Experience_Evaluation/blob/main/Deceptive_Patterns_Repository_Development_Prompt.md). Report the specific design choice, its effect and the proposed change.

Include a JSON array of observed issues. Use `[]` if none were observed and a separate list for unverified concerns. Use these keys: `issue_id`, `summary`, `affected_scope`, `scenario_or_decision_ids`, `check_ids`, `environment`, `steps_to_reproduce`, `expected`, `actual`, `user_impact`, `severity`, `severity_rationale`, `evidence`, `source_refs`, `suggested_fix`, `acceptance_check`. Use null for unknown scalar values and arrays for lists. Record exact source locations, origin (supplied, trusted, linked or supplementary), and claim status (supported, inferred, proposed, conflicting or unresolved).

