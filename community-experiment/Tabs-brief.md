# Tabs participant brief

Build horizontal manual tabs for Overview, Specifications and Delivery. Include a link inside each panel, a nested Delivery costs destination, a Returns fragment outside the tabs and a control after the component. Enable selection history. Use plain HTML, CSS and JavaScript.

Choose a related section and read its content. For a new set assume horizontal manual activation. Confirm orientation, activation policy, fragment and history policy, first meaningful panel content and any maintained legacy keyboard model. Use ordinary links to headed sections until enhancement succeeds. Four or five labels is a design heuristic.

The supplied focus procedure expects focus in the panel. Applying it to standard tabs would make arrow exploration stop after activation. Use that procedure only for the existing panel-focus model. Standard horizontal tabs use Left and Right, vertical tabs Up and Down. Home and End are optional. Automatic activation needs confirmation with actual panel latency.

Use native HTML where it supplies the behaviour. Use host components and brand tokens where they preserve these outcomes. Before coding, copy the [Cosmos semantics contract template](https://github.com/Double-FW/Cosmos-UX-Design/blob/4925821776bbea3a5d837fac212581442a8c99e6/Component%20Semantics%20Contract.md#contract-template) for each materially different variant. Record names, roles, states, relationships, focus, keyboard commands, feedback, fallback, recovery and the supported environments. Mark unresolved host decisions. Deliver the implementation, the contract reconciled against the rendered interface, and evidence against the [Tabs matrix row](https://github.com/Double-FW/Cosmos-UX-Design/blob/4925821776bbea3a5d837fac212581442a8c99e6/testing-matrix/Design%20Patterns.md#L21). Accept each applicable scenario only with observed evidence. Record pass, fail, not applicable, not run or cannot tell and explain exclusions and gaps.

```gherkin
Feature: Tabs

  Scenario: TABS-P2-01 — The person selects a tab by click or tap
    Given an enhanced named tablist has two or more labelled tabs
    When the person selects a tab by click or tap
    Then only its associated labelled panel is exposed, only that tab is selected and the other panels and their controls leave the reading and Tab sequences

  Scenario: TABS-P2-02 — The person arrows past the last tab then activates the focused tab with Enter or Space
    Given focus has entered a standard manual tablist on its selected tab
    When the person arrows past the last tab then activates the focused tab with Enter or Space
    Then focus wraps to the first tab, selection waits for activation and focus stays on that tab

  Scenario: TABS-P2-03 — The person moves focus with an orientation arrow
    Given a standard automatically activated tablist has immediate panels
    When the person moves focus with an orientation arrow
    Then selection follows focus and the matching content appears without interrupting exploration

  Scenario: TABS-P2-04 — The person uses Down and Up across its ends
    Given a vertical tablist exposes vertical orientation
    When the person uses Down and Up across its ends
    Then focus wraps in the corresponding direction under the declared activation policy

  Scenario: TABS-P2-05 — The person presses Tab then Shift+Tab
    Given manual arrow navigation has left focus on an unselected tab
    When the person presses Tab then Shift+Tab
    Then Tab reaches the active panel start or its first meaningful control and reverse entry returns to the selected tab

  Scenario: TABS-P2-06 — The person activates a tab with Enter, Space, click or tap
    Given an existing panel-focus variant exposes each tab in the Tab sequence
    When the person activates a tab with Enter, Space, click or tap
    Then focus moves to its named panel outside the Tab sequence, Tab continues into or after the content and Shift+Tab from the panel returns to the list

  Scenario: TABS-P2-07 — The person follows a section link
    Given scripts are blocked or enhancement fails before initialisation
    When the person follows a section link
    Then all headed sections remain visible and each link reaches its destination without tab roles

  Scenario: TABS-P2-08 — The page loads
    Given a URL identifies a panel or a descendant in it
    When the page loads
    Then the matching panel opens before its target is reached, on fresh load an unrelated fragment keeps its own destination and an unmatched target leaves the first panel selected

  Scenario: TABS-P2-09 — The person selects another panel twice then uses Back and Forward
    Given selection updates history and the initial URL has no fragment
    When the person selects another panel twice then uses Back and Forward
    Then one Back restores the default panel, Forward restores the selected panel and focus remains usable even if its former panel closes

  Scenario: TABS-P2-10 — The person uses forced colours, narrow width and enlarged text in separate runs
    Given focus and selection can occupy different tabs
    When the person uses forced colours, narrow width and enlarged text in separate runs
    Then labels remain readable, focus and selection distinguishable and the visible orientation matches the keyboard commands

  Scenario: TABS-HISTORY-11 — Follow a link outside the tab set
    Given the second panel is selected
    When the person follows a same-page link to a heading outside the tab set
    Then the browser reaches that heading and the second panel remains selected

```

Scenario IDs map to the following checks in scenario order. TABS-P2-01 → CTL-167, CTL-169 · TABS-P2-02 → PRACTICE-KEY-01 · TABS-P2-03 → Cosmos standard tabs · TABS-P2-04 → Cosmos standard tabs · TABS-P2-05 → PRACTICE-KEY-01 · TABS-P2-06 → Supplied Test Case 1 · TABS-P2-07 → CTL-168, PRACTICE-PE-01 · TABS-P2-08 → Cosmos direct links · TABS-P2-09 → Cosmos history check · TABS-P2-10 → CTL-004, Supplied Test Cases 4 and 5.
