# Button accessibility QA plan

**BTN-QA-01 · pat-button**

Use the attached vanilla web fixture for the text submit button, pending state and failure with retry. The other supplied variants need host examples: ordinary action, text with icon, icon only, primary or secondary, compact, full width, floating, native disabled and consequential. The last two need the real flow. **BTN-06 is proposed** for genuine unavailability. Use the receiving pattern’s plan for the behaviour of any menu, toggle or dialog the button triggers.

Confirm the target build and variants, supported browser and device matrix, assistive technology and tool versions, and any organisation design system, branding or framework. These inputs determine what can be tested and which variants can be signed off. No production or integrated build was supplied. For a native host, substitute its accessibility interface and mark browser-only techniques inapplicable where there is no web surface.

## Coverage summary

The unsuffixed check IDs preserve the guide’s IDs. Suffixes separate distinct outcomes. See the JSON for variant applicability, preconditions and evidence limits.

| Scenario | Check | Expected outcome | Primary method | Mapping |
| --- | --- | --- | --- | --- |
| BTN-01 | BTN-Q01 | Button role and meaningful non-empty name are exposed, including icon-only controls. | BTN-M02 | CTL-071, CTL-082, WCAG 4.1.2 (scope limited) |
| BTN-01 | BTN-Q01A | Visible label text is contained in the accessible name. | BTN-M02 | CTL-073, WCAG 2.5.3 |
| BTN-01 | BTN-Q01B | Tab reaches Save in the expected page sequence. | BTN-M03 | WCAG 2.4.3 (supports) |
| BTN-01 | BTN-Q01C | Keyboard focus is visible and the focused control is not entirely hidden by author-created content. | BTN-M04 | CTL-095, WCAG 2.4.7, WCAG 2.4.11 (supports) |
| BTN-01 | BTN-Q01D | The full target is operable and size or spacing meets applicable requirements. | BTN-M04 | CTL-110, WCAG 2.5.8 |
| BTN-01 | BTN-Q01E | The label remains legible in applicable states and layouts. | BTN-M04 | WCAG 1.4.3, WCAG 1.4.4 (supports), WCAG 1.4.11 where applicable |
| BTN-02 | BTN-Q02 | Enter and Space each produce one intended action. | BTN-M03 | CTL-093, WCAG 2.1.1 (supports) |
| BTN-02 | BTN-Q02A | Click and tap can independently trigger one action and the result is visible. | BTN-M04 | WCAG 2.5.2 (only if cancellation conditions are assessed) |
| BTN-02 | BTN-Q02B | Speech input can locate and activate the intended control where supported. | BTN-M06 | CTL-073, WCAG 2.5.3 (supports label only) |
| BTN-02 | BTN-Q02C | Completion feedback is visible and available to assistive technology without moving focus. | BTN-M05 | CTL-151, WCAG 4.1.3 (supports) |
| BTN-02 | BTN-Q02D | Keyboard focus remains on Save after completion and the next Tab reaches Help. | BTN-M03 | WCAG 2.4.3 (supports) |
| BTN-03 | BTN-Q03 | Repeated button activation and submission via the form cannot create a second accepted operation while pending. | BTN-M03 | Project behaviour |
| BTN-03 | BTN-Q03A | Pending state and subsequent availability are exposed and understandable. | BTN-M05 | WCAG 4.1.2 and 4.1.3 (supports) |
| BTN-04 | BTN-Q04 | Failure feedback is discoverable visually and by screen reader without losing edits. | BTN-M05 | CTL-151, WCAG 4.1.3 (supports) |
| BTN-04 | BTN-Q04A | After failure the button is available and a retry can complete once with the edit retained. | BTN-M03 | Project behaviour |
| BTN-05 | BTN-Q05 | Label matches the consequence and refusal, cancellation or recovery is readily available where applicable. | BTN-M07 | Project inclusive choice review |
| BTN-06 | BTN-Q06 | A genuinely unavailable control does not execute the action and its reason or recovery path can be found. | BTN-M07 | CTL-135 (repository best practice, where relevant), WCAG 4.1.2 (state where exposed) |

Core keyboard and state checks can use the fixture. Actual speech recognition, screen reader output and physical touch require their own environments. BTN-05 and proposed BTN-06 need the integrated design. No outcome was observed in this planning run.

## 1. axe-core rules

| Rule | Scope and state | Additional evidence needed |
|---|---|---|
| `button-name` · BTN-M01 / BTN-Q01 | Pattern-specific for native buttons in the verified axe-core 4.10.3 rule metadata. Scan ready, pending and terminal failure. Verify the installed engine version and equivalent rules if markup differs. | Purpose, visible label match, focus, activation and actual speech. |
| `target-size` · BTN-M01 / BTN-Q01D | Full page for adjacent target spacing. Explicitly enable it in 4.10.3. | Inspect the actual target and applicable WCAG exceptions. The fixture’s 44px size is a design choice. |
| `color-contrast` · BTN-M01 / BTN-Q01E | Page-wide text contrast check. Associate findings with the button only where the rule identifies its nodes. | Check focus and non-text contrast where applicable, forced colours and any incomplete results manually. |

### Drafted Playwright script

**Copy starts here · BTN-M01 and BTN-M03**

Copy the complete HTML from §3 **Behaviour and reference** in `Button_pat-button_Review_Draft(1).md` to `button-fixture.html`. Serve it locally and set Playwright `baseURL` to that server. Save this script as `button.spec.ts`. It requires `@playwright/test` with Clock support, `@axe-core/playwright`, and installed browsers for the test projects. Use only the local simulated fixture.

```ts
import { expect, test } from '@playwright/test';
import AxeBuilder from '@axe-core/playwright';

const path = '/button-fixture.html';
const label = 'Save changes';
for (const key of ['Enter', 'Space']) {
  test('BTN-M03 BTN-Q01B/02/02D: ' + key, async ({ page }) => {
    await page.goto(path);
    await page.getByRole('checkbox', { name: 'Simulate a failed save' }).focus();
    await page.keyboard.press('Tab');
    const b = page.getByRole('button', { name: label, exact: true });
    await expect(b).toBeFocused();
    await page.keyboard.press(key);
    await expect(page.getByRole('status')).toHaveText('Changes saved.');
    await expect(page.locator('#settings')).toHaveAttribute('data-accepted', '1');
    await expect(b).toBeFocused();
    await page.keyboard.press('Tab');
    await expect(page.getByRole('link', { name: 'Help with settings' })).toBeFocused();
  });
}
test('BTN-M03 BTN-Q03/03A: block repeat while pending', async ({ page }) => {
  const start = Date.now();
  await page.clock.install({ time: new Date(start) });
  await page.clock.pauseAt(new Date(start + 5000));
  await page.goto(path);
  const b = page.getByRole('button', { name: label, exact: true });
  await b.focus();
  await page.keyboard.press('Enter');
  await expect(page.getByRole('status')).toHaveText('Saving changes…');
  await expect(b).toHaveAttribute('aria-disabled', 'true');
  await expect(b).toBeFocused();
  await page.keyboard.press('Enter');
  await page.getByRole('textbox', { name: 'Display name' }).focus();
  await page.keyboard.press('Enter');
  await expect(page.locator('#settings')).toHaveAttribute('data-accepted', '1');
  await page.clock.runFor(700);
  await expect(b).not.toHaveAttribute('aria-disabled', 'true');
  await expect(page.getByRole('status')).toHaveText('Changes saved.');
  await expect(page.locator('#settings')).toHaveAttribute('data-accepted', '1');
});
test('BTN-M03 BTN-Q04/04A: recover and retry', async ({ page }) => {
  await page.goto(path);
  const input = page.getByRole('textbox', { name: 'Display name' });
  const fail = page.getByRole('checkbox', { name: 'Simulate a failed save' });
  const b = page.getByRole('button', { name: label, exact: true });
  await input.fill('Sam');
  await fail.check();
  await b.focus();
  await page.keyboard.press('Enter');
  await expect(page.getByRole('status')).toHaveText('Changes could not be saved. Try again.');
  await expect(input).toHaveValue('Sam');
  await expect(b).toBeEnabled();
  await fail.uncheck();
  await b.focus();
  await page.keyboard.press('Enter');
  await expect(page.getByRole('status')).toHaveText('Changes saved.');
  await expect(page.locator('#settings')).toHaveAttribute('data-accepted', '2');
  await expect(input).toHaveValue('Sam');
});
for (const state of ['ready', 'pending', 'failure']) {
  test('BTN-M01 axe scan: ' + state, async ({ page }, info) => {
    if (state === 'pending') {
      // Extend the fixture save timer so axe observes the pending state.
      await page.addInitScript(() => {
        const original = window.setTimeout.bind(window);
        window.setTimeout = ((fn: TimerHandler, delay?: number, ...args: unknown[]) =>
          original(fn, delay === 700 ? 60000 : delay, ...args)) as typeof window.setTimeout;
      });
    }
    await page.goto(path);
    if (state === 'failure') {
      await page.getByRole('checkbox', { name: 'Simulate a failed save' }).check();
    }
    const b = page.getByRole('button', { name: label, exact: true });
    await b.focus();
    if (state !== 'ready') await page.keyboard.press('Enter');
    if (state === 'pending') await expect(b).toHaveAttribute('aria-disabled', 'true');
    if (state === 'failure') {
      await expect(page.getByRole('status')).toHaveText('Changes could not be saved. Try again.');
    }
    const result = await new AxeBuilder({ page }).options({
      runOnly: { type: 'rule', values: ['button-name', 'target-size', 'color-contrast'] },
      rules: { 'target-size': { enabled: true } },
    }).analyze();
    await info.attach('axe-' + state, {
      body: JSON.stringify(result), contentType: 'application/json',
    });
    if (state === 'pending') await expect(b).toHaveAttribute('aria-disabled', 'true');
    expect(result.violations).toEqual([]);
  });
}
```

Expected output is a browser assertion report, with traces where configured, and raw axe JSON by state. Check the applicable nodes and review incomplete or inapplicable results before recording a rule outcome. Empty violations alone do not establish coverage.

**Copy ends here**

## 2. ACT rules and project tests

- **BTN-M02.** W3C [ACT 97a4e1](https://www.w3.org/WAI/standards-guidelines/act/rules/97a4e1/) is a published atomic rule associated with WCAG 4.1.2. It checks non-empty names for buttons exposed in the accessibility tree within its declared scope. Deque’s 4.10.3 `button-name` metadata lists this ACT ID. The rule scopes differ. Compare computed name to visible label for BTN-Q01A separately, and review whether the name explains the intended action for BTN-Q01.
- **Publisher tests.** BBC GEL’s button guide covers the action versus navigation distinction. Its related ACT repository was located, but a Button-specific test was not found in its tree. A11y Quest’s CTA example is a link-led promotion. Adapt its reachability and visible focus checks. Its link-role and links-list expectations do not apply here. [BBC GEL test docs](https://github.com/bbc/gel-test-docs/tree/master/act) · [A11y Quest CTA tests](https://a11yquest.com/pro/tests/call-to-action/)

| Project-authored ACT-style test | Applicability and procedure | Outcomes |
|---|---|---|
| **P-BTN-01 · BTN-Q02 · Operable** | Enabled native button. Take two fresh runs, reach it by Tab, then use Enter once or Space once. Count intended operations. Supports WCAG 2.1.1 and CTL-093. | **Pass:** one action per input. **Fail:** an action is missing or duplicated. **Inapplicable:** no enabled button in tested state. |
| **P-BTN-02 · BTN-Q03 / BTN-Q03A · Operable and Robust** | Asynchronous action with a single-operation policy. Extend the interval, submit, repeat via button and field, inspect state and allow completion. State and status support WCAG 4.1.2 and 4.1.3 where applicable. Blocking duplicates is a project expectation. | **Pass:** one operation, pending state available, availability restored. **Fail:** duplicate operation or stuck state. **Inapplicable:** no pending state or single-operation policy. Direct AT evidence is separate. |

## 3. LLM and agent tests

### Agent prompt

**Copy starts here · BTN-M02 and BTN-M03**

Extract the complete HTML from §3 **Behaviour and reference** in the attached `Button_pat-button_Review_Draft(1).md`. Save and serve it locally as `button-fixture.html`. Use local browser automation, DOM or accessibility information inspection and test evidence capture only. Keep actions simulated. If a fixture, browser or required permission is unavailable, mark the affected method blocked with a reason and continue eligible checks.

1. **BTN-M02:** Inspect the rendered role and computed name (BTN-Q01). Compare visible text to the computed name (BTN-Q01A). Record ACT 97a4e1 separately within its declared scope.
2. **BTN-M03:** On fresh loads, Tab from the checkbox to Save. Activate once with Enter in one run and Space in another. Assert one accepted operation, completion feedback in the DOM, retained focus and next Tab to Help (BTN-Q01B, BTN-Q02, BTN-Q02D). Hold the timer and verify the button and form duplicate paths, pending state and restoration (BTN-Q03, BTN-Q03A). Simulate failure, retain an edited value and retry to success (BTN-Q04, BTN-Q04A).
3. Return method_id, check_ids, scenario IDs, actual build and environment, expected result, observed result, status and evidence. Distinguish source inspection, runtime inspection and actual AT. Use `passed`, `failed`, `not_run`, `blocked` or `not_applicable`. Do not claim spoken, visual or speech input results from inspection.

**Copy ends here**

## 4. Manual without assistive technology

- **BTN-M04, focus and target:** Tab to Save at ordinary zoom and 200%, then at a narrow viewport and with applicable sticky UI and high contrast settings. Check that the label and focus indicator remain discernible. Inspect the whole target and measure actual hit area and spacing. Capture screenshots, viewport, theme and measurements. This adds visibility evidence to the focus assertions.
- **BTN-M04, real input and feedback:** From fresh ready states, click and tap in separate runs, using a physical touch device. Look for visible success. Repeat with failure and look for an explanation and a retained edit. Record input, state and actual result. Evaluate cancellation separately if making a claim about WCAG 2.5.2.
- **BTN-M07, consequential and disabled variants:** Use representative staging with simulated effects. Check the consequential label against the action and exercise refusal, cancellation or recovery by keyboard and touch. For genuine unavailability, check that the native disabled control does not execute, and that a nearby reason and next action are discoverable without focusing it. Record steps and outcome, including the actual host environment. Retest the explanation with AT on the host.

## 5. First screen reader walkthrough

**BTN-M05. Provisional Windows, Firefox and NVDA.** Confirm the pairing and versions before using this as release evidence. [NVDA User Guide](https://download.nvaccess.org/documentation/userGuide.html)

1. Start NVDA from the Windows Start menu. Open the fixture in Firefox and move focus into the web page before counting page Tab stops.
2. Tab through **Display name** and **Simulate a failed save** to **Save changes**. Check that you can identify its name and button role. Press Enter.
3. Listen for completion. Check whether progress is spoken, then use Down Arrow in browse mode to find the nearby status when needed. Record spontaneous speech separately from what you can read on demand. Repeat with a longer test wait to inspect pending state, then repeat at the natural 700 ms. Brief progress may be coalesced. The terminal result must remain available.
4. Start fresh and activate again. Press Tab after completion to confirm Help follows. Repeat with failure selected and an edited name. Find the failure message, verify the edit can still be read and changed, and retry. Record browser, OS and NVDA versions, reading mode, focus, actual wording and timing. Illustrative wording is never the pass criterion by itself.
5. Close NVDA with NVDA+Q then Enter. With the default desktop modifier this can be Insert+Q then Enter. Use the configured modifier where it differs.

### Speech input companion

**BTN-M06 / BTN-Q02B.** In a supported speech tool, use its documented name or numbering mode on the enabled variant. Activate Save and verify the intended result. Record tool and version, actual command and selected control. Add mobile screen reader or further desktop setups after confirming actual support.

## 6. Rolling customer experience study

Use genuine settings changes. Invite existing customers, members and other real users through a short, dismissible invitation at a suitable point or through existing customer channels. Provide a persistent accessible feedback route for people who get stuck or abandon the journey. Do not use a general panel. Test the complete invitation, focus return, survey, errors, submission and incentive claim with keyboard, screen reader and relevant device settings. If incentives are offered, disclose the terms, keep them independent of answers and service access, and record channel and incentive to assess bias.

| ID | Dimension | Question or measure | Scale or unit |
| --- | --- | --- | --- |
| BTN-S01 | Navigation | How easy or difficult was it to find where to save your changes? | 1 very difficult to 5 very easy |
| BTN-S02 | Functionality | How easy or difficult was it to use the save control? | 1 very difficult to 5 very easy |
| BTN-S03 | Content Consumption | How clear or unclear was the message after you tried to save? | 1 very unclear to 5 very clear |
| BTN-S04 | Task Completion | How confident are you that your changes were saved? | 1 not at all confident to 5 very confident |
| BTN-S05 | Task Completion | First-attempt success, success after retry or attempted but no confirmed save, among observed genuine attempts. | category |
| BTN-S06 | Task Time | Seconds from first save attempt to first confirmed save; report unsuccessful or censored attempts separately. | seconds |
| BTN-S07 | User Preference Support | How well did the page work with the way you chose to interact? | 1 very poorly to 5 very well |

Offer “Not applicable” and “Prefer not to answer” where appropriate. Measure observed save attempts only through approved event collection. Report dates, builds, variants, segment counts, missingness, uncertainty and which abandoned journeys were captured. Keep observed success or time separate from ratings. Time includes retries and system delay.

Use optional functional needs informed by EAA Annex I, Section VII. Record input method separately and avoid inferring diagnoses. Have the organisation confirm its privacy notice, lawful basis, applicable special category condition, retention and access. Minimise collection, protect small cells and separate incentive contacts where feasible. The [Accessible Thinking research kit](https://accessiblethinking.com/research/) could not be verified. Assess the chosen instrument independently.

Run applicable regressions every release. For material changes, compare the current and candidate builds after the candidate passes applicable pre-release checks. Where feasible use staged, stable random allocation and keep task, invitation, survey and incentive comparable. Agree primary measures, deterioration margins, sample needs, stop or rollback criteria and an owner before exposure. Escalate confirmed regressions regardless of pooled satisfaction. If A/B is impractical, document why and use controlled rollout or comparable rolling evidence alongside technical checks. Sparse or inconclusive data leaves non-regression unestablished. Keep research separate from conformance evidence.

## Source and review record

| ID | Source | Version | Origin and status |
| --- | --- | --- | --- |
| S01 | [Supplied Button review draft](https://chatgpt.com/library?file_id=libfile_183508d672fc8191b8c78fd4d7b7616d&account_id=personal) | Unspecified | supplied · review draft |
| S02 | [Double-FW Canonical Test Library](https://github.com/Double-FW/QA_Accessibility_Testing/blob/main/Canonical%20Test%20Library.md) | 1.1 | trusted · canonical outcomes |
| S03 | [Double-FW Canonical WCAG relationship register](https://github.com/Double-FW/QA_Accessibility_Testing/blob/main/Canonical_WCAG_AA_Relationship_Register.md) | 1.1 | trusted · canonical mappings |
| S04 | [BBC GEL Buttons and CTAs](https://bbc.github.io/gel/components/buttons-and-ctas/) | 0.1.0 | trusted · published design example |
| S05 | [A11y Quest Call to Action Test Criteria](https://a11yquest.com/pro/tests/call-to-action/) | Unspecified | supplementary · publisher tests for link-based CTA |
| S06 | [W3C ACT Button has non-empty accessible name](https://www.w3.org/WAI/standards-guidelines/act/rules/97a4e1/) | Unspecified | linked · published atomic rule |
| S07 | [axe button-name metadata](https://github.com/dequelabs/axe-core/blob/v4.10.3/lib/rules/button-name.json) | 4.10.3 | linked · rule metadata |
| S08 | [axe target-size metadata](https://github.com/dequelabs/axe-core/blob/v4.10.3/lib/rules/target-size.json) | 4.10.3 | supplementary · disabled by default at this version |
| S09 | [axe color-contrast metadata](https://github.com/dequelabs/axe-core/blob/v4.10.3/lib/rules/color-contrast.json) | 4.10.3 | supplementary · rule metadata |
| S10 | [WAI APG Button Pattern](https://www.w3.org/WAI/ARIA/apg/patterns/button/) | Unspecified | linked · informative interaction guidance |
| S11 | [WCAG 2.2 Understanding Target Size (Minimum)](https://www.w3.org/WAI/WCAG22/Understanding/target-size-minimum.html) | WCAG 2.2 | linked · informative interpretation |
| S12 | [NVDA User Guide](https://download.nvaccess.org/documentation/userGuide.html) | 2026.3.1 | supplementary · vendor documentation |
| S13 | [Double-FW Persona-led reporting](https://github.com/Double-FW/QA_Accessibility_Testing/blob/main/Persona_Led_Reporting/README.md) | 1.0 | trusted · practitioner guidance |
| S14 | [Accessible Thinking research kit](https://accessiblethinking.com/research/) | Unspecified | supplied · unavailable for verification |
| S15 | [EAA Annex I Section VII](https://www.legislation.gov.uk/eudr/2019/882/annex/I/section/VII/adopted) | Unspecified | linked · functional criteria inform optional segmentation |
| S16 | [Project source policy](https://chatgpt.com/library?file_id=libfile_b28929a360d081918a3aa40b30bdf5cb&account_id=personal) | 0.1 | supplied · review draft |
| S17 | [Project writing style](https://chatgpt.com/library?file_id=libfile_51d862f62b20819197fe89bb1d07a737&account_id=personal) | 0.2 | supplied · review draft |
| S18 | [BBC GEL test documents](https://github.com/bbc/gel-test-docs/tree/master/act) | Unspecified | linked · work in progress; no Button-specific path discovered in repo tree |
| S19 | [Double-FW deceptive patterns evaluation brief](https://github.com/Double-FW/Deceptive_Patterns_and-Inclusive_Experience_Evaluation/blob/main/Deceptive_Patterns_Repository_Development_Prompt.md) | 1.0.0 | linked · project review framing |

Trusted project material was checked first. Targeted supplementary lookup addressed the ACT publisher coverage gap, exact axe rule metadata and NVDA commands. The kit was unreadable. The JSON check and method IDs match this plan. Execution and observed issues remain empty pending an agreed build and test matrix.

