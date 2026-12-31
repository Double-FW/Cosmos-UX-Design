# Public pattern families and taxonomy

Review draft · 2026-12-31

38 discovery families group 182 retained register records.
The register contains 129 reviewed source terms and 20 ambiguity routes.
Families consolidate discovery and potential guidance ownership, not interaction contracts.
Existing IDs, evidence, variant records, risk associations and coverage assessments remain intact.
A family can have several distinct task contracts; a variant or capability does not imply that all members are covered.
Use the [public register](Public_Pattern_Register.md) for source evidence and coverage
and the [risk register](Public_Pattern_Risk_Register.md) for conditional risks.
This is not implementation, QA or conformance evidence.

## Record classifications

| Classification | Records | Meaning |
| --- | ---: | --- |
| Interaction contract | 57 | Independent user interaction or presentation contract. |
| Behaviour variant | 45 | Named variant of a family; retain its task and any distinct requirements. |
| Capability | 12 | A task-specific capability that can be provided as part of a wider pattern or journey. |
| State | 3 | A distinguishable condition of a service or interface. |
| Composition | 25 | A composed template, component or workspace which uses multiple contracts. |
| Journey | 23 | A task spanning one or more interactions or steps. |
| Design practice | 9 | A structural, presentation or semantic practice shared by patterns. |
| Implementation mechanism | 1 | A technical mechanism supporting a task; not an independent user task. |
| Platform pattern | 7 | Platform-specific pattern with unresolved specialist ownership. |

## Family index

| Family | Records | Task |
| --- | ---: | --- |
| [Navigation and wayfinding](#fam-navigation) | 12 | Find and reach destinations, navigate within a page or choose a content language. |
| [Search and collection discovery](#fam-collection-discovery) | 5 | Find, narrow, order and browse a set of results. |
| [Page structure and templates](#fam-page-structure) | 6 | Find structure, supporting regions, identity and reference content. |
| [Refusal, cancellation and exit](#fam-refusal-and-exit) | 2 | Leave, refuse or cancel without unnecessary obstacles. |
| [Actions and command controls](#fam-commands) | 9 | Invoke a command, group actions or discover shortcuts and overflow. |
| [Choice and selection controls](#fam-selection) | 10 | Select values, modes, options or immediate settings. |
| [Values, ratings and measurement](#fam-values-and-measurement) | 5 | Choose or inspect a value, quantity, rating, colour or measurement. |
| [Direct manipulation](#fam-direct-manipulation) | 2 | Move, reorder or manipulate a selection with equivalent controls. |
| [Forms and input fields](#fam-form-fields) | 18 | Collect structured information through accessible native or custom fields. |
| [File upload and management](#fam-files) | 2 | Attach, inspect, replace, remove or otherwise manage files. |
| [Date and time entry](#fam-date-and-time) | 4 | Enter or select dates, times and intervals. |
| [Form error recovery](#fam-form-error-recovery) | 2 | Find errors, correct entries and resume submission. |
| [Review before commitment](#fam-review-and-confirm) | 3 | Inspect, amend and confirm consequential information or actions. |
| [Editing and reversible actions](#fam-editing) | 6 | Edit content, structured expressions or tokens and reverse changes. |
| [Authentication and account access](#fam-authentication) | 4 | Create an account, verify access, sign in and recover access. |
| [Service entry and task progression](#fam-service-journeys) | 6 | Understand eligibility, proceed through service tasks, locate the next action or seek care. |
| [Customer feedback and support](#fam-feedback-and-support) | 2 | Offer service feedback or reach a support route. |
| [Disclosure and in-place views](#fam-disclosure) | 4 | Reveal, hide or switch content without navigating to a new destination. |
| [Cards, galleries and carousels](#fam-browsing-previews) | 3 | Browse or preview related content, media or actions. |
| [Supplementary information panels](#fam-supplementary-information) | 4 | Find supplementary help or contextual information without losing the task. |
| [Dialogs, drawers and onboarding](#fam-overlays-and-onboarding) | 3 | Open a focused interaction, supplementary surface or feature introduction. |
| [Lists, tables, trees and workspace collections](#fam-collections) | 9 | Read, navigate, manage or edit collections and structured records. |
| [Data visualisation](#fam-data-visualisation) | 4 | Understand relationships, geographical information and measures across views. |
| [Content and visual presentation](#fam-content-presentation) | 6 | Communicate the meaning or structure of images, icons, quotes, code and separators. |
| [Metadata, badges and counters](#fam-metadata-and-status-labels) | 5 | Recognise contextual status, identifiers, quantities or associated metadata. |
| [Layout, embedding and scrolling](#fam-layout-and-scrolling) | 5 | Reach content across panes, scroll regions and embedded surfaces. |
| [Commerce journey](#fam-commerce) | 4 | Inspect, save, review and purchase products. |
| [Notifications and status messages](#fam-notifications-and-status) | 5 | Receive, revisit and act on task or service updates. |
| [Empty, error and degraded service states](#fam-service-states) | 3 | Understand absent or unavailable content and recover. |
| [Confirmation and submission records](#fam-confirmation-and-receipts) | 2 | Confirm an outcome, retain reference details and locate next steps. |
| [Progress and loading indicators](#fam-progress-and-loading) | 3 | Understand whether work is running and how far it has progressed. |
| [Consent, permission and preferences](#fam-consent-and-preferences) | 3 | Choose, revisit or withdraw permissions and preferences. |
| [Conversational interfaces](#fam-conversation) | 3 | Send messages, clarify ambiguous intent and recover from conversational failure. |
| [AI transparency and delegation](#fam-agent-delegation) | 2 | Recognise AI involvement and delegate work with legible ownership and control. |
| [Sharing, copying and output](#fam-sharing-and-output) | 3 | Transfer, copy, share or print information in a chosen form. |
| [Media player controls](#fam-media-player-controls) | 3 | Play, pause, seek and control audio or video, and choose available access services. |
| [Saving, resuming and reminders](#fam-saving-and-resuming) | 3 | Commit or retain work, return later or choose a reminder. |
| [Operating-system surfaces](#fam-os-surfaces) | 7 | Access and manage system-level controls and surfaces. |

## Families and retained records

<span id="fam-navigation"></span>

### Navigation and wayfinding

Family ID: `fam-navigation`. Find and reach destinations, navigate within a page or choose a content language.

**Boundary:** Tab-styled destination links are not in-place tabs; site navigation is not a command menu; sign-language discovery is not a player control. App launchers navigate between apps or workspaces; language choice, alphabetical indexes and topic hubs have distinct navigation contracts.

| Retained record | Classification | Coverage | Reviewed source terms | Related records |
| --- | --- | --- | --- | --- |
| <span id="pat-skip-link"></span>[Skip link](Public_Pattern_Register.md#pat-skip-link) · `pat-skip-link` | Interaction contract | Covered | Skip Navigation | — |
| <span id="pat-link"></span>[Link](Public_Pattern_Register.md#pat-link) · `pat-link` | Interaction contract | Covered | — | [Button](#pat-button) |
| <span id="pat-breadcrumb"></span>[Breadcrumb](Public_Pattern_Register.md#pat-breadcrumb) · `pat-breadcrumb` | Interaction contract | Covered | Breadcrumbs | — |
| <span id="pat-site-or-app-navigation"></span>[Site or app navigation](Public_Pattern_Register.md#pat-site-or-app-navigation) · `pat-site-or-app-navigation` | Interaction contract | Covered | Global Navigation (narrower); Site Menu (narrower); Side navigation (narrower) | [Menu](#pat-menu); [Overflow controls](#pat-overflow-controls); [Tabs](#pat-tabs) |
| <span id="pat-in-page-navigation"></span>[In-page navigation](Public_Pattern_Register.md#pat-in-page-navigation) · `pat-in-page-navigation` | Interaction contract | Covered | — | [Tabs](#pat-tabs) |
| <span id="pat-language-selection"></span>[Language selection](Public_Pattern_Register.md#pat-language-selection) · `pat-language-selection` | Interaction contract | Covered | — | — |
| <span id="pat-app-launcher"></span>[App launcher](Public_Pattern_Register.md#pat-app-launcher) · `pat-app-launcher` | Behaviour variant | Covered | — | — |
| <span id="pat-tab-style-navigation"></span>[Tab-style navigation](Public_Pattern_Register.md#pat-tab-style-navigation) · `pat-tab-style-navigation` | Behaviour variant | Covered | Fake Tabs (narrower) | [Tabs](#pat-tabs) |
| <span id="pat-link-disclosure-menu"></span>[Link disclosure menu](Public_Pattern_Register.md#pat-link-disclosure-menu) · `pat-link-disclosure-menu` | Behaviour variant | Covered | Fake Menu Button (narrower) | [Disclosure](#pat-disclosure); [Menu](#pat-menu) |
| <span id="pat-sign-language-content-discovery"></span>[Sign language content discovery](Public_Pattern_Register.md#pat-sign-language-content-discovery) · `pat-sign-language-content-discovery` | Journey | Covered | Find British Sign Language content (narrower) | [Media accessibility controls](#pat-media-accessibility-controls) |
| <span id="pat-alphabetical-index-page"></span>[Alphabetical index page](Public_Pattern_Register.md#pat-alphabetical-index-page) · `pat-alphabetical-index-page` | Composition | Covered | — | — |
| <span id="pat-topic-hub"></span>[Topic hub](Public_Pattern_Register.md#pat-topic-hub) · `pat-topic-hub` | Composition | Covered | — | — |

<span id="fam-collection-discovery"></span>

### Search and collection discovery

Family ID: `fam-collection-discovery`. Find, narrow, order and browse a set of results.

**Boundary:** Pagination, load more, filtering, sorting and query search have separate state and continuity rules.

| Retained record | Classification | Coverage | Reviewed source terms | Related records |
| --- | --- | --- | --- | --- |
| <span id="pat-pagination"></span>[Pagination](Public_Pattern_Register.md#pat-pagination) · `pat-pagination` | Interaction contract | Covered | — | — |
| <span id="pat-load-more"></span>[Load more](Public_Pattern_Register.md#pat-load-more) · `pat-load-more` | Behaviour variant | Covered | — | — |
| <span id="pat-search"></span>[Search](Public_Pattern_Register.md#pat-search) · `pat-search` | Interaction contract | Covered | — | — |
| <span id="pat-filtering"></span>[Filtering](Public_Pattern_Register.md#pat-filtering) · `pat-filtering` | Interaction contract | Covered | — | — |
| <span id="pat-sorting"></span>[Sorting](Public_Pattern_Register.md#pat-sorting) · `pat-sorting` | Interaction contract | Covered | — | — |

<span id="fam-page-structure"></span>

### Page structure and templates

Family ID: `fam-page-structure`. Find structure, supporting regions, identity and reference content.

**Boundary:** Landmarks and headings are design practices; shell and documentation templates are compositions, not single widgets. A public identifier names the accountable organisation and is not evidence of authenticity by appearance alone.

| Retained record | Classification | Coverage | Reviewed source terms | Related records |
| --- | --- | --- | --- | --- |
| <span id="pat-page-and-app-shell"></span>[Page and app shell](Public_Pattern_Register.md#pat-page-and-app-shell) · `pat-page-and-app-shell` | Composition | Covered | — | — |
| <span id="pat-footer"></span>[Footer](Public_Pattern_Register.md#pat-footer) · `pat-footer` | Composition | Covered | — | — |
| <span id="pat-hierarchy-heading"></span>[Hierarchy heading](Public_Pattern_Register.md#pat-hierarchy-heading) · `pat-hierarchy-heading` | Design practice | Covered | Heading | — |
| <span id="pat-content-region"></span>[Content region](Public_Pattern_Register.md#pat-content-region) · `pat-content-region` | Design practice | Covered | Section (narrower) | — |
| <span id="pat-public-organisation-identifier"></span>[Public organisation identifier](Public_Pattern_Register.md#pat-public-organisation-identifier) · `pat-public-organisation-identifier` | Composition | Covered | — | — |
| <span id="pat-documentation-page"></span>[Documentation page](Public_Pattern_Register.md#pat-documentation-page) · `pat-documentation-page` | Composition | Covered | — | — |

<span id="fam-refusal-and-exit"></span>

### Refusal, cancellation and exit

Family ID: `fam-refusal-and-exit`. Leave, refuse or cancel without unnecessary obstacles.

**Boundary:** Rapid safety exit has privacy and recovery implications that ordinary cancellation does not. A rapid exit leaves sensitive content promptly; it does not automatically cancel a service, delete data or erase browser records.

| Retained record | Classification | Coverage | Reviewed source terms | Related records |
| --- | --- | --- | --- | --- |
| <span id="pat-exit-page-quickly"></span>[Exit page quickly](Public_Pattern_Register.md#pat-exit-page-quickly) · `pat-exit-page-quickly` | Interaction contract | Covered | — | [Refusal and cancellation](#pat-refusal-and-cancellation) |
| <span id="pat-refusal-and-cancellation"></span>[Refusal and cancellation](Public_Pattern_Register.md#pat-refusal-and-cancellation) · `pat-refusal-and-cancellation` | Journey | Covered | — | [Exit page quickly](#pat-exit-page-quickly) |

<span id="fam-commands"></span>

### Actions and command controls

Family ID: `fam-commands`. Invoke a command, group actions or discover shortcuts and overflow.

**Boundary:** A button triggers; a command menu/toolbar has a different focus model; a palette composes search and command execution. Navigation overflow may use ordinary links. Ordinary grouped actions use native tab stops; split buttons separate default from alternatives; composites have explicit keyboard contracts and shortcut hints are optional, not the only route.

| Retained record | Classification | Coverage | Reviewed source terms | Related records |
| --- | --- | --- | --- | --- |
| <span id="pat-button"></span>[Button](Public_Pattern_Register.md#pat-button) · `pat-button` | Interaction contract | Covered | — | [Icon](#pat-icon); [Link](#pat-link); [Menu](#pat-menu); [Toggle button](#pat-toggle-button) |
| <span id="pat-button-group"></span>[Button group](Public_Pattern_Register.md#pat-button-group) · `pat-button-group` | Composition | Covered | — | — |
| <span id="pat-split-button"></span>[Split button](Public_Pattern_Register.md#pat-split-button) · `pat-split-button` | Behaviour variant | Covered | Combo Button | [Menu](#pat-menu) |
| <span id="pat-menu"></span>[Menu](Public_Pattern_Register.md#pat-menu) · `pat-menu` | Interaction contract | Covered | Dropdown menu (narrower); Context Menu (narrower); Menubar (narrower) | [Button](#pat-button); [Link disclosure menu](#pat-link-disclosure-menu); [Search command palette](#pat-search-command-palette); [Site or app navigation](#pat-site-or-app-navigation); [Split button](#pat-split-button) |
| <span id="pat-toolbar"></span>[Toolbar](Public_Pattern_Register.md#pat-toolbar) · `pat-toolbar` | Composition | Covered | — | — |
| <span id="pat-search-command-palette"></span>[Search command palette](Public_Pattern_Register.md#pat-search-command-palette) · `pat-search-command-palette` | Composition | Covered | CommandPalette | [Menu](#pat-menu) |
| <span id="pat-overflow-controls"></span>[Overflow controls](Public_Pattern_Register.md#pat-overflow-controls) · `pat-overflow-controls` | Behaviour variant | Covered | — | [Site or app navigation](#pat-site-or-app-navigation) |
| <span id="pat-keyboard-shortcut-hint"></span>[Keyboard shortcut hint](Public_Pattern_Register.md#pat-keyboard-shortcut-hint) · `pat-keyboard-shortcut-hint` | Capability | Covered | KeybindingHint | — |
| <span id="pat-expandable-action-launcher"></span>[Expandable action launcher](Public_Pattern_Register.md#pat-expandable-action-launcher) · `pat-expandable-action-launcher` | Behaviour variant | Covered | SpeedDial | [System quick action](#pat-system-quick-action) |

<span id="fam-selection"></span>

### Choice and selection controls

Family ID: `fam-selection`. Select values, modes, options or immediate settings.

**Boundary:** Do not interchange switches, pressed toggles, independent checkboxes, radios, native select, listbox and combobox; selection cards inherit the appropriate contract. Peer choice, standalone list selection, transfer between sets and a card presentation need distinct interaction and selection contracts.

| Retained record | Classification | Coverage | Reviewed source terms | Related records |
| --- | --- | --- | --- | --- |
| <span id="pat-toggle-button"></span>[Toggle button](Public_Pattern_Register.md#pat-toggle-button) · `pat-toggle-button` | Interaction contract | Covered | — | [Button](#pat-button); [Switch](#pat-switch) |
| <span id="pat-segmented-control"></span>[Segmented control](Public_Pattern_Register.md#pat-segmented-control) · `pat-segmented-control` | Interaction contract | Covered | Segmented Buttons | [Tabs](#pat-tabs) |
| <span id="pat-checkbox"></span>[Checkbox](Public_Pattern_Register.md#pat-checkbox) · `pat-checkbox` | Interaction contract | Covered | Checkboxes | [Switch](#pat-switch) |
| <span id="pat-radio-group"></span>[Radio group](Public_Pattern_Register.md#pat-radio-group) · `pat-radio-group` | Interaction contract | Covered | Radio buttons; Radio Cards (narrower) | — |
| <span id="pat-switch"></span>[Switch](Public_Pattern_Register.md#pat-switch) · `pat-switch` | Interaction contract | Covered | — | [Checkbox](#pat-checkbox); [Toggle button](#pat-toggle-button) |
| <span id="pat-select"></span>[Select](Public_Pattern_Register.md#pat-select) · `pat-select` | Interaction contract | Covered | — | [Listbox](#pat-listbox) |
| <span id="pat-listbox"></span>[Listbox](Public_Pattern_Register.md#pat-listbox) · `pat-listbox` | Interaction contract | Covered | — | [Combobox](#pat-combobox); [Select](#pat-select) |
| <span id="pat-combobox"></span>[Combobox](Public_Pattern_Register.md#pat-combobox) · `pat-combobox` | Interaction contract | Covered | — | [Caret-triggered suggestions](#pat-caret-triggered-suggestions); [Listbox](#pat-listbox); [Token field](#pat-token-field) |
| <span id="pat-dual-list-selector"></span>[Dual list selector](Public_Pattern_Register.md#pat-dual-list-selector) · `pat-dual-list-selector` | Interaction contract | Covered | Transfer list; dueling-picklist | — |
| <span id="pat-visual-option-card"></span>[Visual option card](Public_Pattern_Register.md#pat-visual-option-card) · `pat-visual-option-card` | Behaviour variant | Covered | — | [Card](#pat-card) |

<span id="fam-values-and-measurement"></span>

### Values, ratings and measurement

Family ID: `fam-values-and-measurement`. Choose or inspect a value, quantity, rating, colour or measurement.

**Boundary:** A value slider is not a carousel; a meter reports a measurement, not task completion. Rating may be display-only or interactive. A numeric stepper changes a value, a colour selector chooses a named or exact colour, and a passive meter reports a bounded measurement; none is a process stage.

| Retained record | Classification | Coverage | Reviewed source terms | Related records |
| --- | --- | --- | --- | --- |
| <span id="pat-slider"></span>[Slider](Public_Pattern_Register.md#pat-slider) · `pat-slider` | Interaction contract | Covered | Range slider (narrower) | [Carousel](#pat-carousel) |
| <span id="pat-numeric-stepper"></span>[Numeric stepper](Public_Pattern_Register.md#pat-numeric-stepper) · `pat-numeric-stepper` | Interaction contract | Covered | — | [Step indicator](#pat-step-indicator) |
| <span id="pat-rating"></span>[Rating](Public_Pattern_Register.md#pat-rating) · `pat-rating` | Interaction contract | Covered | Star Rating (narrower) | [Meter](#pat-meter) |
| <span id="pat-colour-selection"></span>[Colour selection](Public_Pattern_Register.md#pat-colour-selection) · `pat-colour-selection` | Interaction contract | Covered | — | — |
| <span id="pat-meter"></span>[Meter](Public_Pattern_Register.md#pat-meter) · `pat-meter` | Interaction contract | Covered | — | [Data visualisation](#pat-data-visualisation); [Progress bar or gauge](#pat-progress-bar-or-gauge); [Rating](#pat-rating) |

<span id="fam-direct-manipulation"></span>

### Direct manipulation

Family ID: `fam-direct-manipulation`. Move, reorder or manipulate a selection with equivalent controls.

**Boundary:** Image cropping requires size, position and keyboard alternatives beyond moving an item. Image cropping edits a region and output geometry; reordering changes item position. Both require applicable non-drag routes.

| Retained record | Classification | Coverage | Reviewed source terms | Related records |
| --- | --- | --- | --- | --- |
| <span id="pat-drag-and-drop"></span>[Drag and drop](Public_Pattern_Register.md#pat-drag-and-drop) · `pat-drag-and-drop` | Interaction contract | Covered | — | [Image cropper](#pat-image-cropper); [Kanban board](#pat-kanban-board) |
| <span id="pat-image-cropper"></span>[Image cropper](Public_Pattern_Register.md#pat-image-cropper) · `pat-image-cropper` | Interaction contract | Covered | — | [Drag and drop](#pat-drag-and-drop) |

<span id="fam-form-fields"></span>

### Forms and input fields

Family ID: `fam-form-fields`. Collect structured information through accessible native or custom fields.

**Boundary:** Field-specific purpose, validation, privacy, autofill and format requirements remain explicit; password and code entry have additional authentication constraints. Specialised fields share native input and validation but preserve the distinct purpose, format, privacy and recovery requirements of each data type.

| Retained record | Classification | Coverage | Reviewed source terms | Related records |
| --- | --- | --- | --- | --- |
| <span id="pat-form"></span>[Form](Public_Pattern_Register.md#pat-form) · `pat-form` | Composition | Covered | — | — |
| <span id="pat-text-field"></span>[Text field](Public_Pattern_Register.md#pat-text-field) · `pat-text-field` | Interaction contract | Covered | Text input | [Date entry](#pat-date-entry); [Field label](#pat-field-label) |
| <span id="pat-text-area"></span>[Text area](Public_Pattern_Register.md#pat-text-area) · `pat-text-area` | Behaviour variant | Covered | Textarea | — |
| <span id="pat-password-field"></span>[Password field](Public_Pattern_Register.md#pat-password-field) · `pat-password-field` | Behaviour variant | Covered | Password input | [Authentication](#pat-authentication) |
| <span id="pat-verification-code-input"></span>[Verification code input](Public_Pattern_Register.md#pat-verification-code-input) · `pat-verification-code-input` | Behaviour variant | Covered | OTP Input (narrower) | [Authentication](#pat-authentication); [Contact verification](#pat-contact-verification) |
| <span id="pat-specialised-input"></span>[Specialised input](Public_Pattern_Register.md#pat-specialised-input) · `pat-specialised-input` | Behaviour variant | Covered | — | — |
| <span id="pat-character-count"></span>[Character count](Public_Pattern_Register.md#pat-character-count) · `pat-character-count` | Capability | Covered | — | [Counter](#pat-counter) |
| <span id="pat-address-entry"></span>[Address entry](Public_Pattern_Register.md#pat-address-entry) · `pat-address-entry` | Behaviour variant | Covered | Address form (narrower) | — |
| <span id="pat-bank-detail-entry"></span>[Bank detail entry](Public_Pattern_Register.md#pat-bank-detail-entry) · `pat-bank-detail-entry` | Behaviour variant | Covered | — | — |
| <span id="pat-email-entry"></span>[Email entry](Public_Pattern_Register.md#pat-email-entry) · `pat-email-entry` | Behaviour variant | Covered | Email address | — |
| <span id="pat-equality-information-entry"></span>[Equality information entry](Public_Pattern_Register.md#pat-equality-information-entry) · `pat-equality-information-entry` | Behaviour variant | Covered | — | — |
| <span id="pat-name-entry"></span>[Name entry](Public_Pattern_Register.md#pat-name-entry) · `pat-name-entry` | Behaviour variant | Covered | — | — |
| <span id="pat-national-insurance-number-entry"></span>[National Insurance number entry](Public_Pattern_Register.md#pat-national-insurance-number-entry) · `pat-national-insurance-number-entry` | Behaviour variant | Covered | National Insurance numbers | — |
| <span id="pat-payment-card-entry"></span>[Payment card entry](Public_Pattern_Register.md#pat-payment-card-entry) · `pat-payment-card-entry` | Behaviour variant | Covered | — | — |
| <span id="pat-phone-entry"></span>[Phone entry](Public_Pattern_Register.md#pat-phone-entry) · `pat-phone-entry` | Behaviour variant | Covered | Phone numbers | — |
| <span id="pat-field-label"></span>[Field label](Public_Pattern_Register.md#pat-field-label) · `pat-field-label` | Design practice | Covered | Label (narrower) | [Text field](#pat-text-field) |
| <span id="pat-supplementary-notes"></span>[Supplementary notes](Public_Pattern_Register.md#pat-supplementary-notes) · `pat-supplementary-notes` | Design practice | Covered | — | [Tooltip](#pat-tooltip) |
| <span id="pat-nhs-number-entry"></span>[NHS number entry](Public_Pattern_Register.md#pat-nhs-number-entry) · `pat-nhs-number-entry` | Behaviour variant | Covered | NHS numbers | — |

<span id="fam-files"></span>

### File upload and management

Family ID: `fam-files`. Attach, inspect, replace, remove or otherwise manage files.

**Boundary:** An upload lifecycle differs from managing files already present; progress and error feedback are dependencies. Upload selection and pending processing are distinct from an accepted stored file and subsequent review, replacement or removal.

| Retained record | Classification | Coverage | Reviewed source terms | Related records |
| --- | --- | --- | --- | --- |
| <span id="pat-file-upload"></span>[File upload](Public_Pattern_Register.md#pat-file-upload) · `pat-file-upload` | Interaction contract | Covered | File input (narrower); FileUploader | [Counter](#pat-counter); [Progress bar or gauge](#pat-progress-bar-or-gauge) |
| <span id="pat-file-preview-and-management"></span>[File preview and management](Public_Pattern_Register.md#pat-file-preview-and-management) · `pat-file-preview-and-management` | Interaction contract | Covered | File management | — |

<span id="fam-date-and-time"></span>

### Date and time entry

Family ID: `fam-date-and-time`. Enter or select dates, times and intervals.

**Boundary:** Typed entry and picker interaction require distinct keyboard, formatting, locale and timezone handling. A known date, calendar selection, time entry and combined date/time each retain their own format and availability rules.

| Retained record | Classification | Coverage | Reviewed source terms | Related records |
| --- | --- | --- | --- | --- |
| <span id="pat-date-entry"></span>[Date entry](Public_Pattern_Register.md#pat-date-entry) · `pat-date-entry` | Behaviour variant | Covered | Date input; Memorable date (narrower) | [Date picker](#pat-date-picker); [Text field](#pat-text-field) |
| <span id="pat-date-picker"></span>[Date picker](Public_Pattern_Register.md#pat-date-picker) · `pat-date-picker` | Behaviour variant | Covered | Date range picker (narrower) | [Date entry](#pat-date-entry) |
| <span id="pat-time-picker"></span>[Time picker](Public_Pattern_Register.md#pat-time-picker) · `pat-time-picker` | Behaviour variant | Covered | — | — |
| <span id="pat-date-and-time-picker"></span>[Date and time picker](Public_Pattern_Register.md#pat-date-and-time-picker) · `pat-date-and-time-picker` | Behaviour variant | Covered | Date time picker; datetime-picker | — |

<span id="fam-form-error-recovery"></span>

### Form error recovery

Family ID: `fam-form-error-recovery`. Find errors, correct entries and resume submission.

**Boundary:** Field feedback and an error summary are complementary, not interchangeable; retain focus and error-link behaviour.

| Retained record | Classification | Coverage | Reviewed source terms | Related records |
| --- | --- | --- | --- | --- |
| <span id="pat-field-validation"></span>[Field validation](Public_Pattern_Register.md#pat-field-validation) · `pat-field-validation` | Capability | Covered | Input Validation; Error message (narrower) | [Inline notice](#pat-inline-notice) |
| <span id="pat-form-error-summary"></span>[Form error summary](Public_Pattern_Register.md#pat-form-error-summary) · `pat-form-error-summary` | Capability | Covered | Error summary | [Inline notice](#pat-inline-notice) |

<span id="fam-review-and-confirm"></span>

### Review before commitment

Family ID: `fam-review-and-confirm`. Inspect, amend and confirm consequential information or actions.

**Boundary:** Generic check-answers, changed-detail review and agent delegation have different authorisation and re-confirmation conditions. Checking current answers differs from approving a delegated action; approval is scoped to an authorised proposal and actual execution is verified separately.

| Retained record | Classification | Coverage | Reviewed source terms | Related records |
| --- | --- | --- | --- | --- |
| <span id="pat-form-check-answers"></span>[Form check answers](Public_Pattern_Register.md#pat-form-check-answers) · `pat-form-check-answers` | Journey | Covered | Check answers | [Confirmation page](#pat-confirmation-page) |
| <span id="pat-review-changed-details"></span>[Review changed details](Public_Pattern_Register.md#pat-review-changed-details) · `pat-review-changed-details` | Journey | Covered | Showing What Changed Before Confirmation | [Checkout](#pat-checkout); [Wishlist price update](#pat-wishlist-price-update) |
| <span id="pat-review-before-delegated-action"></span>[Review before delegated action](Public_Pattern_Register.md#pat-review-before-delegated-action) · `pat-review-before-delegated-action` | Journey | Covered | — | [Conversational clarification](#pat-conversational-clarification); [Task delegation](#pat-task-delegation) |

<span id="fam-editing"></span>

### Editing and reversible actions

Family ID: `fam-editing`. Edit content, structured expressions or tokens and reverse changes.

**Boundary:** An editor suggestion is not a search box; a rich editor, token field and expression builder have distinct insertion and navigation semantics. Token fields collect distinct values; caret suggestions insert at an editing range. Undo/redo reverses a scoped action, not merely saving or cancelling.

| Retained record | Classification | Coverage | Reviewed source terms | Related records |
| --- | --- | --- | --- | --- |
| <span id="pat-inline-edit"></span>[Inline edit](Public_Pattern_Register.md#pat-inline-edit) · `pat-inline-edit` | Interaction contract | Covered | Edit In Place | [Save changes](#pat-save-changes) |
| <span id="pat-rich-text-editor"></span>[Rich text editor](Public_Pattern_Register.md#pat-rich-text-editor) · `pat-rich-text-editor` | Interaction contract | Covered | — | [Caret-triggered suggestions](#pat-caret-triggered-suggestions) |
| <span id="pat-expression-builder"></span>[Expression builder](Public_Pattern_Register.md#pat-expression-builder) · `pat-expression-builder` | Composition | Covered | — | — |
| <span id="pat-token-field"></span>[Token field](Public_Pattern_Register.md#pat-token-field) · `pat-token-field` | Interaction contract | Covered | Token Input | [Combobox](#pat-combobox) |
| <span id="pat-caret-triggered-suggestions"></span>[Caret-triggered suggestions](Public_Pattern_Register.md#pat-caret-triggered-suggestions) · `pat-caret-triggered-suggestions` | Capability | Covered | — | [Combobox](#pat-combobox); [Rich text editor](#pat-rich-text-editor) |
| <span id="pat-undo-and-redo"></span>[Undo and redo](Public_Pattern_Register.md#pat-undo-and-redo) · `pat-undo-and-redo` | Interaction contract | Covered | — | [Toast or snackbar](#pat-toast-or-snackbar) |

<span id="fam-authentication"></span>

### Authentication and account access

Family ID: `fam-authentication`. Create an account, verify access, sign in and recover access.

**Boundary:** Enrolment, verification and reset are distinct stages, and password/code fields are dependencies. Contact verification confirms a channel, not identity or permission for marketing; account creation includes actual activation and recovery.

| Retained record | Classification | Coverage | Reviewed source terms | Related records |
| --- | --- | --- | --- | --- |
| <span id="pat-contact-verification"></span>[Contact verification](Public_Pattern_Register.md#pat-contact-verification) · `pat-contact-verification` | Journey | Covered | Confirm a phone number (narrower); Confirm an email address (narrower) | [Verification code input](#pat-verification-code-input) |
| <span id="pat-account-creation"></span>[Account creation](Public_Pattern_Register.md#pat-account-creation) · `pat-account-creation` | Journey | Covered | Create accounts | — |
| <span id="pat-authentication"></span>[Authentication](Public_Pattern_Register.md#pat-authentication) · `pat-authentication` | Journey | Covered | Sign in form (narrower) | [Password field](#pat-password-field); [Save and resume a task](#pat-save-and-resume-a-task); [Verification code input](#pat-verification-code-input) |
| <span id="pat-password-reset"></span>[Password reset](Public_Pattern_Register.md#pat-password-reset) · `pat-password-reset` | Journey | Covered | Password reset form (narrower) | — |

<span id="fam-service-journeys"></span>

### Service entry and task progression

Family ID: `fam-service-journeys`. Understand eligibility, proceed through service tasks, locate the next action or seek care.

**Boundary:** Step indicator describes position, not completion of running work. Care signposting needs specialist ownership. Task lists track distinct tasks; step indicators orient within an ordered route, not measured work. Care signposting presents clinically approved decisions, not clinical rules.

| Retained record | Classification | Coverage | Reviewed source terms | Related records |
| --- | --- | --- | --- | --- |
| <span id="pat-eligibility-check"></span>[Eligibility check](Public_Pattern_Register.md#pat-eligibility-check) · `pat-eligibility-check` | Journey | Covered | — | — |
| <span id="pat-service-entry"></span>[Service entry](Public_Pattern_Register.md#pat-service-entry) · `pat-service-entry` | Journey | Covered | — | — |
| <span id="pat-task-list"></span>[Task list](Public_Pattern_Register.md#pat-task-list) · `pat-task-list` | Composition | Covered | — | — |
| <span id="pat-multi-step-journey"></span>[Multi-step journey](Public_Pattern_Register.md#pat-multi-step-journey) · `pat-multi-step-journey` | Journey | Covered | — | [Step indicator](#pat-step-indicator) |
| <span id="pat-step-indicator"></span>[Step indicator](Public_Pattern_Register.md#pat-step-indicator) · `pat-step-indicator` | Capability | Covered | Progress tracker (narrower); Process list (narrower) | [Multi-step journey](#pat-multi-step-journey); [Numeric stepper](#pat-numeric-stepper); [Progress bar or gauge](#pat-progress-bar-or-gauge) |
| <span id="pat-care-signposting"></span>[Care signposting](Public_Pattern_Register.md#pat-care-signposting) · `pat-care-signposting` | Journey | Covered | — | — |

<span id="fam-feedback-and-support"></span>

### Customer feedback and support

Family ID: `fam-feedback-and-support`. Offer service feedback or reach a support route.

**Boundary:** Giving feedback is different from obtaining assistance; support can be a fallback from chat.

| Retained record | Classification | Coverage | Reviewed source terms | Related records |
| --- | --- | --- | --- | --- |
| <span id="pat-service-feedback"></span>[Service feedback](Public_Pattern_Register.md#pat-service-feedback) · `pat-service-feedback` | Journey | Covered | — | — |
| <span id="pat-contact-service-support"></span>[Contact service support](Public_Pattern_Register.md#pat-contact-service-support) · `pat-contact-service-support` | Journey | Covered | — | [Conversational fallback](#pat-conversational-fallback); [Tour or coachmark](#pat-tour-or-coachmark) |

<span id="fam-disclosure"></span>

### Disclosure and in-place views

Family ID: `fam-disclosure`. Reveal, hide or switch content without navigating to a new destination.

**Boundary:** Accordion coordinates disclosure sections; tabs change selected panel; text previews need reading continuity. Do not treat navigation tabs as ARIA tabs.

| Retained record | Classification | Coverage | Reviewed source terms | Related records |
| --- | --- | --- | --- | --- |
| <span id="pat-accordion"></span>[Accordion](Public_Pattern_Register.md#pat-accordion) · `pat-accordion` | Behaviour variant | Covered | Accordions | — |
| <span id="pat-disclosure"></span>[Disclosure](Public_Pattern_Register.md#pat-disclosure) · `pat-disclosure` | Interaction contract | Covered | Collapsible; Pockets (narrower) | [Link disclosure menu](#pat-link-disclosure-menu) |
| <span id="pat-tabs"></span>[Tabs](Public_Pattern_Register.md#pat-tabs) · `pat-tabs` | Interaction contract | Covered | — | [In-page navigation](#pat-in-page-navigation); [Segmented control](#pat-segmented-control); [Site or app navigation](#pat-site-or-app-navigation); [Tab-style navigation](#pat-tab-style-navigation) |
| <span id="pat-text-truncation"></span>[Text truncation](Public_Pattern_Register.md#pat-text-truncation) · `pat-text-truncation` | Behaviour variant | Covered | Truncated Text | — |

<span id="fam-browsing-previews"></span>

### Cards, galleries and carousels

Family ID: `fam-browsing-previews`. Browse or preview related content, media or actions.

**Boundary:** Carousel browsing differs from value selection; selectable cards use choice semantics; galleries are not necessarily media players. A gallery exposes a collection and optional viewer; carousel controls are applicable only where paging is offered.

| Retained record | Classification | Coverage | Reviewed source terms | Related records |
| --- | --- | --- | --- | --- |
| <span id="pat-carousel"></span>[Carousel](Public_Pattern_Register.md#pat-carousel) · `pat-carousel` | Interaction contract | Covered | Filmstrip (narrower) | [Media gallery](#pat-media-gallery); [Slider](#pat-slider) |
| <span id="pat-media-gallery"></span>[Media gallery](Public_Pattern_Register.md#pat-media-gallery) · `pat-media-gallery` | Composition | Covered | — | [Carousel](#pat-carousel); [Video player controls](#pat-video-player-controls) |
| <span id="pat-card"></span>[Card](Public_Pattern_Register.md#pat-card) · `pat-card` | Composition | Covered | Promos (narrower); Tile (narrower) | [Visual option card](#pat-visual-option-card) |

<span id="fam-supplementary-information"></span>

### Supplementary information panels

Family ID: `fam-supplementary-information`. Find supplementary help or contextual information without losing the task.

**Boundary:** Tooltips are brief and non-interactive; requested toggletips and popovers open deliberately; hover cards offer a persistent rich preview and an explicit keyboard/touch route. Information Panels owns the latter three variants.

| Retained record | Classification | Coverage | Reviewed source terms | Related records |
| --- | --- | --- | --- | --- |
| <span id="pat-disclosure-popover"></span>[Disclosure popover](Public_Pattern_Register.md#pat-disclosure-popover) · `pat-disclosure-popover` | Behaviour variant | Covered | Information Panel; Popover (narrower) | [Dialog](#pat-dialog); [Drawer or sheet](#pat-drawer-or-sheet) |
| <span id="pat-hover-card"></span>[Hover card](Public_Pattern_Register.md#pat-hover-card) · `pat-hover-card` | Behaviour variant | Covered | hovercard | — |
| <span id="pat-tooltip"></span>[Tooltip](Public_Pattern_Register.md#pat-tooltip) · `pat-tooltip` | Interaction contract | Covered | — | [Supplementary notes](#pat-supplementary-notes); [Toggletip](#pat-toggletip) |
| <span id="pat-toggletip"></span>[Toggletip](Public_Pattern_Register.md#pat-toggletip) · `pat-toggletip` | Behaviour variant | Covered | Infotip | [Tooltip](#pat-tooltip) |

<span id="fam-overlays-and-onboarding"></span>

### Dialogs, drawers and onboarding

Family ID: `fam-overlays-and-onboarding`. Open a focused interaction, supplementary surface or feature introduction.

**Boundary:** Modal and non-modal dialogs and drawers differ by page availability, focus containment and return; optional feature tours preserve task access, skip and recovery and route to Information Panels.

| Retained record | Classification | Coverage | Reviewed source terms | Related records |
| --- | --- | --- | --- | --- |
| <span id="pat-dialog"></span>[Dialog](Public_Pattern_Register.md#pat-dialog) · `pat-dialog` | Interaction contract | Covered | Modal dialog (narrower); Alert Dialog (narrower) | [Disclosure popover](#pat-disclosure-popover); [Drawer or sheet](#pat-drawer-or-sheet) |
| <span id="pat-drawer-or-sheet"></span>[Drawer or sheet](Public_Pattern_Register.md#pat-drawer-or-sheet) · `pat-drawer-or-sheet` | Behaviour variant | Covered | Modal bottom sheet (narrower); Drawer (narrower) | [Dialog](#pat-dialog); [Disclosure popover](#pat-disclosure-popover); [Layout panel and split view](#pat-layout-panel-and-split-view) |
| <span id="pat-tour-or-coachmark"></span>[Tour or coachmark](Public_Pattern_Register.md#pat-tour-or-coachmark) · `pat-tour-or-coachmark` | Composition | Covered | Coachmark (narrower); Spotlight (narrower) | [Contact service support](#pat-contact-service-support) |

<span id="fam-collections"></span>

### Lists, tables, trees and workspace collections

Family ID: `fam-collections`. Read, navigate, manage or edit collections and structured records.

**Boundary:** A table is not necessarily an interactive grid; tree, treegrid and spreadsheet differ in keyboard and editing models; feeds and boards need continuity. Ordinary lists and feeds are reading structures; trees expose hierarchy, grids expose directional cell interaction, tree grids combine hierarchy and tabular context, spreadsheets add calculation, record management changes identifiable records, and Kanban boards change workflow stages. Do not conflate visual layout with a composite role.

| Retained record | Classification | Coverage | Reviewed source terms | Related records |
| --- | --- | --- | --- | --- |
| <span id="pat-list"></span>[List](Public_Pattern_Register.md#pat-list) · `pat-list` | Interaction contract | Covered | — | [Table](#pat-table) |
| <span id="pat-table"></span>[Table](Public_Pattern_Register.md#pat-table) · `pat-table` | Interaction contract | Covered | Data tables | [Interactive grid](#pat-interactive-grid); [List](#pat-list) |
| <span id="pat-tree"></span>[Tree](Public_Pattern_Register.md#pat-tree) · `pat-tree` | Interaction contract | Covered | Tree View; Treeview | [Tree grid](#pat-tree-grid) |
| <span id="pat-tree-grid"></span>[Tree grid](Public_Pattern_Register.md#pat-tree-grid) · `pat-tree-grid` | Interaction contract | Covered | Treegrid; Table tree | [Interactive grid](#pat-interactive-grid); [Tree](#pat-tree) |
| <span id="pat-activity-feed-or-timeline"></span>[Activity feed or timeline](Public_Pattern_Register.md#pat-activity-feed-or-timeline) · `pat-activity-feed-or-timeline` | Composition | Covered | — | — |
| <span id="pat-interactive-grid"></span>[Interactive grid](Public_Pattern_Register.md#pat-interactive-grid) · `pat-interactive-grid` | Interaction contract | Covered | — | [Spreadsheet](#pat-spreadsheet); [Table](#pat-table); [Tree grid](#pat-tree-grid) |
| <span id="pat-kanban-board"></span>[Kanban board](Public_Pattern_Register.md#pat-kanban-board) · `pat-kanban-board` | Composition | Covered | — | [Drag and drop](#pat-drag-and-drop) |
| <span id="pat-record-management"></span>[Record management](Public_Pattern_Register.md#pat-record-management) · `pat-record-management` | Composition | Covered | — | [Save changes](#pat-save-changes) |
| <span id="pat-spreadsheet"></span>[Spreadsheet](Public_Pattern_Register.md#pat-spreadsheet) · `pat-spreadsheet` | Composition | Covered | — | [Interactive grid](#pat-interactive-grid) |

<span id="fam-data-visualisation"></span>

### Data visualisation

Family ID: `fam-data-visualisation`. Understand relationships, geographical information and measures across views.

**Boundary:** Maps, trace waterfalls and dashboards require specialised alternatives and interaction; do not assume one chart implementation covers all. Dashboard monitoring across measures and trace waterfall timing/hierarchy are distinct compositions; spreadsheet editing requires its own contract.

| Retained record | Classification | Coverage | Reviewed source terms | Related records |
| --- | --- | --- | --- | --- |
| <span id="pat-data-visualisation"></span>[Data visualisation](Public_Pattern_Register.md#pat-data-visualisation) · `pat-data-visualisation` | Interaction contract | Covered | Data visualizations; Infographics (narrower) | [Dashboard](#pat-dashboard); [Meter](#pat-meter) |
| <span id="pat-map"></span>[Map](Public_Pattern_Register.md#pat-map) · `pat-map` | Behaviour variant | Covered | — | — |
| <span id="pat-dashboard"></span>[Dashboard](Public_Pattern_Register.md#pat-dashboard) · `pat-dashboard` | Composition | Covered | — | [Data visualisation](#pat-data-visualisation) |
| <span id="pat-trace-waterfall"></span>[Trace waterfall](Public_Pattern_Register.md#pat-trace-waterfall) · `pat-trace-waterfall` | Behaviour variant | Covered | — | — |

<span id="fam-content-presentation"></span>

### Content and visual presentation

Family ID: `fam-content-presentation`. Communicate the meaning or structure of images, icons, quotes, code and separators.

**Boundary:** Identity and code presentation have distinct requirements; semantic separators differ from resize handles. Distinguish decorative from thematic separators and operable splitters; quotes identify sourced words, callouts convey in-flow emphasis, and literal code examples are not editors or executable controls.

| Retained record | Classification | Coverage | Reviewed source terms | Related records |
| --- | --- | --- | --- | --- |
| <span id="pat-image-and-figure"></span>[Image and figure](Public_Pattern_Register.md#pat-image-and-figure) · `pat-image-and-figure` | Design practice | Covered | — | — |
| <span id="pat-icon"></span>[Icon](Public_Pattern_Register.md#pat-icon) · `pat-icon` | Design practice | Covered | — | [Button](#pat-button) |
| <span id="pat-avatar"></span>[Avatar](Public_Pattern_Register.md#pat-avatar) · `pat-avatar` | Behaviour variant | Covered | — | — |
| <span id="pat-code-example"></span>[Code example](Public_Pattern_Register.md#pat-code-example) · `pat-code-example` | Composition | Covered | Code Snippet | — |
| <span id="pat-quote-or-callout-text"></span>[Quote or callout text](Public_Pattern_Register.md#pat-quote-or-callout-text) · `pat-quote-or-callout-text` | Design practice | Covered | Blockquote (narrower); Inset text (narrower) | — |
| <span id="pat-separator"></span>[Separator](Public_Pattern_Register.md#pat-separator) · `pat-separator` | Design practice | Covered | — | — |

<span id="fam-metadata-and-status-labels"></span>

### Metadata, badges and counters

Family ID: `fam-metadata-and-status-labels`. Recognise contextual status, identifiers, quantities or associated metadata.

**Boundary:** Passive badges and counts are not selectable or removable chips; currency notices describe content freshness. Static tags, filters and removable selections have distinct interaction contracts; a counter reports a quantity, and currency notices identify publication, review and supersession.

| Retained record | Classification | Coverage | Reviewed source terms | Related records |
| --- | --- | --- | --- | --- |
| <span id="pat-badge-and-status-label"></span>[Badge and status label](Public_Pattern_Register.md#pat-badge-and-status-label) · `pat-badge-and-status-label` | Interaction contract | Covered | Lozenge (narrower) | [Counter](#pat-counter); [Tag or chip](#pat-tag-or-chip) |
| <span id="pat-tag-or-chip"></span>[Tag or chip](Public_Pattern_Register.md#pat-tag-or-chip) · `pat-tag-or-chip` | Interaction contract | Covered | Tag; Chip | [Badge and status label](#pat-badge-and-status-label) |
| <span id="pat-metadata-display"></span>[Metadata display](Public_Pattern_Register.md#pat-metadata-display) · `pat-metadata-display` | Interaction contract | Covered | Metadata strips | [Content currency notice](#pat-content-currency-notice) |
| <span id="pat-counter"></span>[Counter](Public_Pattern_Register.md#pat-counter) · `pat-counter` | Behaviour variant | Covered | — | [Badge and status label](#pat-badge-and-status-label); [Character count](#pat-character-count); [File upload](#pat-file-upload) |
| <span id="pat-content-currency-notice"></span>[Content currency notice](Public_Pattern_Register.md#pat-content-currency-notice) · `pat-content-currency-notice` | Behaviour variant | Covered | — | [Metadata display](#pat-metadata-display) |

<span id="fam-layout-and-scrolling"></span>

### Layout, embedding and scrolling

Family ID: `fam-layout-and-scrolling`. Reach content across panes, scroll regions and embedded surfaces.

**Boundary:** Gesture refresh needs a non-gesture route; preserve focus visibility at zoom and distinguish hosting from control behaviour. Persistent split layouts, independent overflow, embedded experiences, sticky positioning and deliberate refresh have distinct task contracts; visual positioning does not establish a modal or composite role.

| Retained record | Classification | Coverage | Reviewed source terms | Related records |
| --- | --- | --- | --- | --- |
| <span id="pat-layout-panel-and-split-view"></span>[Layout panel and split view](Public_Pattern_Register.md#pat-layout-panel-and-split-view) · `pat-layout-panel-and-split-view` | Composition | Covered | — | [Drawer or sheet](#pat-drawer-or-sheet) |
| <span id="pat-scroll-region"></span>[Scroll region](Public_Pattern_Register.md#pat-scroll-region) · `pat-scroll-region` | Interaction contract | Covered | — | [Pull to refresh](#pat-pull-to-refresh) |
| <span id="pat-embedded-content"></span>[Embedded content](Public_Pattern_Register.md#pat-embedded-content) · `pat-embedded-content` | Composition | Covered | — | — |
| <span id="pat-sticky-content"></span>[Sticky content](Public_Pattern_Register.md#pat-sticky-content) · `pat-sticky-content` | Design practice | Covered | — | — |
| <span id="pat-pull-to-refresh"></span>[Pull to refresh](Public_Pattern_Register.md#pat-pull-to-refresh) · `pat-pull-to-refresh` | Behaviour variant | Covered | — | [Scroll region](#pat-scroll-region) |

<span id="fam-commerce"></span>

### Commerce journey

Family ID: `fam-commerce`. Inspect, save, review and purchase products.

**Boundary:** Product detail, wishlist price changes, basket and checkout are different tasks with distinct commitment and price transparency requirements. Product inspection and saved-item price review precede commitment; neither is itself a checkout or payment.

| Retained record | Classification | Coverage | Reviewed source terms | Related records |
| --- | --- | --- | --- | --- |
| <span id="pat-product-detail-page"></span>[Product detail page](Public_Pattern_Register.md#pat-product-detail-page) · `pat-product-detail-page` | Composition | Covered | — | [Shopping basket](#pat-shopping-basket) |
| <span id="pat-wishlist-price-update"></span>[Wishlist price update](Public_Pattern_Register.md#pat-wishlist-price-update) · `pat-wishlist-price-update` | Capability | Covered | — | [Review changed details](#pat-review-changed-details) |
| <span id="pat-shopping-basket"></span>[Shopping basket](Public_Pattern_Register.md#pat-shopping-basket) · `pat-shopping-basket` | Journey | Covered | — | [Product detail page](#pat-product-detail-page) |
| <span id="pat-checkout"></span>[Checkout](Public_Pattern_Register.md#pat-checkout) · `pat-checkout` | Journey | Covered | — | [Review changed details](#pat-review-changed-details) |

<span id="fam-notifications-and-status"></span>

### Notifications and status messages

Family ID: `fam-notifications-and-status`. Receive, revisit and act on task or service updates.

**Boundary:** Transient toast is not a durable notification centre; live announcements are an implementation mechanism, not a replacement for visible feedback. Page notices concern a page or service, not individual task feedback.

| Retained record | Classification | Coverage | Reviewed source terms | Related records |
| --- | --- | --- | --- | --- |
| <span id="pat-inline-notice"></span>[Inline notice](Public_Pattern_Register.md#pat-inline-notice) · `pat-inline-notice` | Behaviour variant | Covered | Inline message; Section message (narrower) | [Field validation](#pat-field-validation); [Form error summary](#pat-form-error-summary); [Live announcement](#pat-live-announcement) |
| <span id="pat-page-notice"></span>[Page notice](Public_Pattern_Register.md#pat-page-notice) · `pat-page-notice` | Behaviour variant | Covered | Notification banner (narrower); Site alert (narrower) | [Service error page](#pat-service-error-page) |
| <span id="pat-toast-or-snackbar"></span>[Toast or snackbar](Public_Pattern_Register.md#pat-toast-or-snackbar) · `pat-toast-or-snackbar` | Behaviour variant | Covered | Toast; Snackbar; Flag (narrower) | [Notification centre](#pat-notification-centre); [Undo and redo](#pat-undo-and-redo) |
| <span id="pat-notification-centre"></span>[Notification centre](Public_Pattern_Register.md#pat-notification-centre) · `pat-notification-centre` | Interaction contract | Covered | Notifications Panel (narrower) | [System notification](#pat-system-notification); [Toast or snackbar](#pat-toast-or-snackbar) |
| <span id="pat-live-announcement"></span>[Live announcement](Public_Pattern_Register.md#pat-live-announcement) · `pat-live-announcement` | Implementation mechanism | Covered | aria-live (narrower) | [Inline notice](#pat-inline-notice) |

<span id="fam-service-states"></span>

### Empty, error and degraded service states

Family ID: `fam-service-states`. Understand absent or unavailable content and recover.

**Boundary:** Empty, unavailable and partially available states need different explanations and alternative routes. Successful empty results are distinct from pending or failed loading; partial availability preserves unaffected functions.

| Retained record | Classification | Coverage | Reviewed source terms | Related records |
| --- | --- | --- | --- | --- |
| <span id="pat-empty-state"></span>[Empty state](Public_Pattern_Register.md#pat-empty-state) · `pat-empty-state` | State | Covered | Blankslate | — |
| <span id="pat-service-error-page"></span>[Service error page](Public_Pattern_Register.md#pat-service-error-page) · `pat-service-error-page` | State | Covered | 404 page (narrower); Full Page Error | [Page notice](#pat-page-notice); [Partial service availability](#pat-partial-service-availability) |
| <span id="pat-partial-service-availability"></span>[Partial service availability](Public_Pattern_Register.md#pat-partial-service-availability) · `pat-partial-service-availability` | State | Covered | Degraded experiences | [Service error page](#pat-service-error-page) |

<span id="fam-confirmation-and-receipts"></span>

### Confirmation and submission records

Family ID: `fam-confirmation-and-receipts`. Confirm an outcome, retain reference details and locate next steps.

**Boundary:** A confirmation screen is not itself proof of a durable receipt; preserve review and recovery. A recorded result must be distinguished from an uncertain outcome and later decisions.

| Retained record | Classification | Coverage | Reviewed source terms | Related records |
| --- | --- | --- | --- | --- |
| <span id="pat-confirmation-page"></span>[Confirmation page](Public_Pattern_Register.md#pat-confirmation-page) · `pat-confirmation-page` | Composition | Covered | Confirmation pages | [Form check answers](#pat-form-check-answers); [Keep a submission record](#pat-keep-a-submission-record) |
| <span id="pat-keep-a-submission-record"></span>[Keep a submission record](Public_Pattern_Register.md#pat-keep-a-submission-record) · `pat-keep-a-submission-record` | Capability | Covered | Keep a record | [Confirmation page](#pat-confirmation-page) |

<span id="fam-progress-and-loading"></span>

### Progress and loading indicators

Family ID: `fam-progress-and-loading`. Understand whether work is running and how far it has progressed.

**Boundary:** Measured and indeterminate task progress, loading text, spinner and decorative skeleton variants share the Progress Indicators guide. A step indicator or bounded measurement (meter) is not task progress.

| Retained record | Classification | Coverage | Reviewed source terms | Related records |
| --- | --- | --- | --- | --- |
| <span id="pat-progress-bar-or-gauge"></span>[Progress bar or gauge](Public_Pattern_Register.md#pat-progress-bar-or-gauge) · `pat-progress-bar-or-gauge` | Behaviour variant | Covered | Progress bar; Progress ring (narrower) | [File upload](#pat-file-upload); [Loading feedback](#pat-loading-feedback); [Meter](#pat-meter); [Step indicator](#pat-step-indicator) |
| <span id="pat-loading-feedback"></span>[Loading feedback](Public_Pattern_Register.md#pat-loading-feedback) · `pat-loading-feedback` | Behaviour variant | Covered | Spinner (narrower); Loading Indicator; ActivityIndicator (narrower) | [Progress bar or gauge](#pat-progress-bar-or-gauge); [Skeleton placeholder](#pat-skeleton-placeholder) |
| <span id="pat-skeleton-placeholder"></span>[Skeleton placeholder](Public_Pattern_Register.md#pat-skeleton-placeholder) · `pat-skeleton-placeholder` | Behaviour variant | Covered | Skeleton; Shimmer (narrower) | [Loading feedback](#pat-loading-feedback) |

<span id="fam-consent-and-preferences"></span>

### Consent, permission and preferences

Family ID: `fam-consent-and-preferences`. Choose, revisit or withdraw permissions and preferences.

**Boundary:** Cookie consent, contact channel settings and platform permission requests have different effects and recovery routes. Keep optional processing consent, contact delivery preferences and device or resource access independently scoped and revocable. Verify applied states.

| Retained record | Classification | Coverage | Reviewed source terms | Related records |
| --- | --- | --- | --- | --- |
| <span id="pat-consent-and-cookie-preferences"></span>[Consent and cookie preferences](Public_Pattern_Register.md#pat-consent-and-cookie-preferences) · `pat-consent-and-cookie-preferences` | Journey | Covered | Cookie banner (narrower) | [Permission request](#pat-permission-request) |
| <span id="pat-contact-preferences"></span>[Contact preferences](Public_Pattern_Register.md#pat-contact-preferences) · `pat-contact-preferences` | Journey | Covered | — | [Permission request](#pat-permission-request) |
| <span id="pat-permission-request"></span>[Permission request](Public_Pattern_Register.md#pat-permission-request) · `pat-permission-request` | Journey | Covered | — | [Consent and cookie preferences](#pat-consent-and-cookie-preferences); [Contact preferences](#pat-contact-preferences) |

<span id="fam-conversation"></span>

### Conversational interfaces

Family ID: `fam-conversation`. Send messages, clarify ambiguous intent and recover from conversational failure.

**Boundary:** Fallback and clarification are capabilities, not substitutes for a composer; consequential actions need review. Resolve ambiguity before consequential action; clarification is distinct from final authorisation and confirmation.

| Retained record | Classification | Coverage | Reviewed source terms | Related records |
| --- | --- | --- | --- | --- |
| <span id="pat-chat-and-message-composer"></span>[Chat and message composer](Public_Pattern_Register.md#pat-chat-and-message-composer) · `pat-chat-and-message-composer` | Interaction contract | Covered | — | [Conversational clarification](#pat-conversational-clarification); [Conversational fallback](#pat-conversational-fallback) |
| <span id="pat-conversational-fallback"></span>[Conversational fallback](Public_Pattern_Register.md#pat-conversational-fallback) · `pat-conversational-fallback` | Capability | Covered | Fallback (narrower) | [Chat and message composer](#pat-chat-and-message-composer); [Contact service support](#pat-contact-service-support) |
| <span id="pat-conversational-clarification"></span>[Conversational clarification](Public_Pattern_Register.md#pat-conversational-clarification) · `pat-conversational-clarification` | Capability | Covered | Front door responses and disambiguation (narrower) | [Chat and message composer](#pat-chat-and-message-composer); [Review before delegated action](#pat-review-before-delegated-action); [Task delegation](#pat-task-delegation) |

<span id="fam-agent-delegation"></span>

### AI transparency and delegation

Family ID: `fam-agent-delegation`. Recognise AI involvement and delegate work with legible ownership and control.

**Boundary:** AI disclosure is not consent or authorisation; route consequential actions to review and support. Disclose material contribution and accountability; delegation requires explicit bounded authority, separate consequential approval where applicable, status and effective stop or handover.

| Retained record | Classification | Coverage | Reviewed source terms | Related records |
| --- | --- | --- | --- | --- |
| <span id="pat-ai-disclosure"></span>[AI disclosure](Public_Pattern_Register.md#pat-ai-disclosure) · `pat-ai-disclosure` | Capability | Covered | — | [Task delegation](#pat-task-delegation) |
| <span id="pat-task-delegation"></span>[Task delegation](Public_Pattern_Register.md#pat-task-delegation) · `pat-task-delegation` | Journey | Covered | Delegate | [AI disclosure](#pat-ai-disclosure); [Conversational clarification](#pat-conversational-clarification); [Review before delegated action](#pat-review-before-delegated-action) |

<span id="fam-sharing-and-output"></span>

### Sharing, copying and output

Family ID: `fam-sharing-and-output`. Transfer, copy, share or print information in a chosen form.

**Boundary:** Copy feedback, share destinations and print selection each have distinct privacy and recovery requirements. Copy writes a specific value to the clipboard, print prepares scoped printable content and sharing sends content to a chosen route; explicit activation and outcome evidence differ.

| Retained record | Classification | Coverage | Reviewed source terms | Related records |
| --- | --- | --- | --- | --- |
| <span id="pat-copy-control"></span>[Copy control](Public_Pattern_Register.md#pat-copy-control) · `pat-copy-control` | Interaction contract | Covered | Copy Button (narrower) | [Share control](#pat-share-control) |
| <span id="pat-share-control"></span>[Share control](Public_Pattern_Register.md#pat-share-control) · `pat-share-control` | Interaction contract | Covered | Share Tools | [Copy control](#pat-copy-control) |
| <span id="pat-print"></span>[Print](Public_Pattern_Register.md#pat-print) · `pat-print` | Interaction contract | Covered | Printing | — |

<span id="fam-media-player-controls"></span>

### Media player controls

Family ID: `fam-media-player-controls`. Play, pause, seek and control audio or video, and choose available access services.

**Boundary:** Video and audio share playback controls; captions, audio description, tracks and alternatives apply only when relevant and available. The shared guide covers the core audio-only and video playback tasks; specialist media production remains a separate concern.

| Retained record | Classification | Coverage | Reviewed source terms | Related records |
| --- | --- | --- | --- | --- |
| <span id="pat-video-player-controls"></span>[Video player controls](Public_Pattern_Register.md#pat-video-player-controls) · `pat-video-player-controls` | Behaviour variant | Covered | Video controls; Playing video | [Audio player controls](#pat-audio-player-controls); [Media accessibility controls](#pat-media-accessibility-controls); [Media gallery](#pat-media-gallery) |
| <span id="pat-audio-player-controls"></span>[Audio player controls](Public_Pattern_Register.md#pat-audio-player-controls) · `pat-audio-player-controls` | Behaviour variant | Covered | Playing audio | [Media accessibility controls](#pat-media-accessibility-controls); [Video player controls](#pat-video-player-controls) |
| <span id="pat-media-accessibility-controls"></span>[Media accessibility controls](Public_Pattern_Register.md#pat-media-accessibility-controls) · `pat-media-accessibility-controls` | Capability | Covered | — | [Audio player controls](#pat-audio-player-controls); [Sign language content discovery](#pat-sign-language-content-discovery); [Video player controls](#pat-video-player-controls) |

<span id="fam-saving-and-resuming"></span>

### Saving, resuming and reminders

Family ID: `fam-saving-and-resuming`. Commit or retain work, return later or choose a reminder.

**Boundary:** Save changes, draft persistence and reminders have different consequences, persistence limits and recovery routes. Saving changes commits a version to its declared scope; undo/redo is a separate history contract.

| Retained record | Classification | Coverage | Reviewed source terms | Related records |
| --- | --- | --- | --- | --- |
| <span id="pat-save-changes"></span>[Save changes](Public_Pattern_Register.md#pat-save-changes) · `pat-save-changes` | Interaction contract | Covered | Saving (narrower) | [Inline edit](#pat-inline-edit); [Record management](#pat-record-management); [Save and resume a task](#pat-save-and-resume-a-task) |
| <span id="pat-save-and-resume-a-task"></span>[Save and resume a task](Public_Pattern_Register.md#pat-save-and-resume-a-task) · `pat-save-and-resume-a-task` | Journey | Covered | Saving and Resuming a Task | [Authentication](#pat-authentication); [Reminder and saved action](#pat-reminder-and-saved-action); [Save changes](#pat-save-changes) |
| <span id="pat-reminder-and-saved-action"></span>[Reminder and saved action](Public_Pattern_Register.md#pat-reminder-and-saved-action) · `pat-reminder-and-saved-action` | Journey | Covered | Reminders and Saved Actions | [Save and resume a task](#pat-save-and-resume-a-task) |

<span id="fam-os-surfaces"></span>

### Operating-system surfaces

Family ID: `fam-os-surfaces`. Access and manage system-level controls and surfaces.

**Boundary:** Specialist platform ownership remains under scope review; not web implementation contracts. The seven retained native system-surface records have specialist scope, not core Cosmos coverage. The in-app integration dependencies do not establish platform implementation ownership or equivalence.

| Retained record | Classification | Coverage | Reviewed source terms | Related records |
| --- | --- | --- | --- | --- |
| <span id="pat-system-quick-action"></span>[System quick action](Public_Pattern_Register.md#pat-system-quick-action) · `pat-system-quick-action` | Platform pattern | Specialist scope (external) | Home Screen quick actions (narrower); App Shortcuts (narrower) | [Expandable action launcher](#pat-expandable-action-launcher) |
| <span id="pat-window"></span>[Window](Public_Pattern_Register.md#pat-window) · `pat-window` | Platform pattern | Specialist scope (external) | — | — |
| <span id="pat-virtual-keyboard"></span>[Virtual keyboard](Public_Pattern_Register.md#pat-virtual-keyboard) · `pat-virtual-keyboard` | Platform pattern | Specialist scope (external) | — | — |
| <span id="pat-system-activity-surface"></span>[System activity surface](Public_Pattern_Register.md#pat-system-activity-surface) · `pat-system-activity-surface` | Platform pattern | Specialist scope (external) | Live Activities (narrower); Complications (narrower) | — |
| <span id="pat-system-notification"></span>[System notification](Public_Pattern_Register.md#pat-system-notification) · `pat-system-notification` | Platform pattern | Specialist scope (external) | — | [Notification centre](#pat-notification-centre) |
| <span id="pat-system-widget"></span>[System widget](Public_Pattern_Register.md#pat-system-widget) · `pat-system-widget` | Platform pattern | Specialist scope (external) | Widgets (narrower); Top Shelf (narrower) | — |
| <span id="pat-multitasking"></span>[Multitasking](Public_Pattern_Register.md#pat-multitasking) · `pat-multitasking` | Platform pattern | Specialist scope (external) | — | — |

## Ambiguous terms

Do not select a contract from these words alone. Use the actual user task, state, modality and platform.

| Term | Candidate records | Decision boundary |
| --- | --- | --- |
| menu | [Site or app navigation](#pat-site-or-app-navigation); [Menu](#pat-menu); [Link disclosure menu](#pat-link-disclosure-menu) | Ordinary destination links, command menus and disclosure navigation have different semantics. |
| tab | [Tabs](#pat-tabs); [Tab-style navigation](#pat-tab-style-navigation) | A tab panel and a tab-styled page link are different interactions. |
| tabs | [Tabs](#pat-tabs); [Tab-style navigation](#pat-tab-style-navigation) | Choose in-context panels or distinct destinations from the actual task. |
| slider | [Slider](#pat-slider); [Carousel](#pat-carousel) | Value selection versus browsing a sequence of content. |
| toggle | [Toggle button](#pat-toggle-button); [Switch](#pat-switch); [Checkbox](#pat-checkbox); [Disclosure](#pat-disclosure) | A pressed tool, immediate setting, independent choice or show/hide control; determine the effect. |
| stepper | [Numeric stepper](#pat-numeric-stepper); [Step indicator](#pat-step-indicator) | Numeric increments versus position in a process. |
| progress indicator | [Progress bar or gauge](#pat-progress-bar-or-gauge); [Step indicator](#pat-step-indicator); [Loading feedback](#pat-loading-feedback) | Source terminology spans running work, steps and indeterminate feedback. |
| gauge | [Progress bar or gauge](#pat-progress-bar-or-gauge); [Meter](#pat-meter) | Task progress versus a bounded measurement. |
| grid | [Table](#pat-table); [Tree grid](#pat-tree-grid); [Interactive grid](#pat-interactive-grid); [Spreadsheet](#pat-spreadsheet) | Static table, hierarchical grid, interactive grid or editable spreadsheet. |
| notification | [Inline notice](#pat-inline-notice); [Page notice](#pat-page-notice); [Toast or snackbar](#pat-toast-or-snackbar); [Notification centre](#pat-notification-centre); [System notification](#pat-system-notification) | Inline or service-level notice, transient toast, history or OS notification. |
| notifications | [Inline notice](#pat-inline-notice); [Page notice](#pat-page-notice); [Toast or snackbar](#pat-toast-or-snackbar); [Notification centre](#pat-notification-centre); [System notification](#pat-system-notification) | Identify placement, persistence and authority before routing. |
| panel | [Disclosure popover](#pat-disclosure-popover); [Dialog](#pat-dialog); [Drawer or sheet](#pat-drawer-or-sheet); [Layout panel and split view](#pat-layout-panel-and-split-view) | Supplementary information, focused dialog, drawer or layout region. |
| card | [Visual option card](#pat-visual-option-card); [Card](#pat-card); [Hover card](#pat-hover-card) | Selectable option, content preview or hover-triggered supplementary information. |
| popover | [Disclosure popover](#pat-disclosure-popover); [Hover card](#pat-hover-card); [Toggletip](#pat-toggletip); [Dialog](#pat-dialog) | Presentation or opening mechanism does not determine interaction or modality. |
| fallback | [Contact service support](#pat-contact-service-support); [Service error page](#pat-service-error-page); [Partial service availability](#pat-partial-service-availability); [Conversational fallback](#pat-conversational-fallback) | Service recovery, support, degraded service or conversation recovery. |
| label | [Badge and status label](#pat-badge-and-status-label); [Field label](#pat-field-label) | Passive status display versus identifying an input. |
| section | [Content region](#pat-content-region); [Disclosure](#pat-disclosure) | A structural region versus an expandable region. |
| alert | [Inline notice](#pat-inline-notice); [Page notice](#pat-page-notice); [Dialog](#pat-dialog); [Toast or snackbar](#pat-toast-or-snackbar) | Identify scope, persistence, urgency and whether a response is required. |
| progress | [Progress bar or gauge](#pat-progress-bar-or-gauge); [Step indicator](#pat-step-indicator); [Loading feedback](#pat-loading-feedback) | Running work and journey position are different. |
| information panel | [Disclosure popover](#pat-disclosure-popover); [Drawer or sheet](#pat-drawer-or-sheet); [Layout panel and split view](#pat-layout-panel-and-split-view) | Related supplementary or layout panels may have different focus rules. |

## Maintenance

Source: [JSON register](Public_Pattern_Register.json).
Terms are deliberately curated rather than harvested from every named example. The JSON retains the supporting source evidence IDs and reciprocal related-record links.
See the [maintenance instructions](README.md) for validation and exact-term lookup.
