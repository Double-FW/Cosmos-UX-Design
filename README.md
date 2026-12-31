# Cosmos - UX Design System Documentation

Use the [human-readable catalogue](RAG%20Server%20Documentation/Human_Readable_Catalogue.md) to select owning guides and verification routes. It is a generated navigation aid, not independent evidence, and is excluded from RAG ingestion and dataset export. Follow the canonical sources at the same revision.

The dictionary definitions of "cosmos" are:

- The orderly universe: All of space and everything in it, seen as a structured, systematic whole rather than pure chaos.

- Order or harmony: A complex, self-contained, or well-arranged system.

Cosmos is an experimental design system governance framework that helps people and AI agents turn user tasks into inclusive web patterns and service journeys. The guides explain the behaviour people need, build companions turn that behaviour into briefs and scenarios, and the QA material helps teams check the result. Start with [About Cosmos](governance/About%20Cosmos.md) for a worked introduction to the method.

## Start as an agent or retrieval service

Cosmos is organised for agents designing, building and verifying web patterns and journeys. Each package owns its guide, build prompt, scenarios and verification together. Its `package.json` provides machine-readable section pointers and existing scenario IDs; the Markdown sources remain authoritative. Shared practices are in `practices/`, cross-pattern flows are in `journeys/`, and QA material remains in `qa/` and `testing-matrix/`.

```bash
python3 -B scripts/cosmos_packages.py list
python3 -B scripts/cosmos_packages.py get accordion
python3 -B scripts/cosmos_packages.py get search
python3 -B scripts/cosmos_packages.py journey interrupted-checkout
```

The JSON output provides source paths, exact sections, scenario IDs, verification and linked sources to inspect for applicability. Carry the original sequence in the verification notes when using split scenarios. Record the Cosmos revision used, distinguish planned from observed evidence, and seek human input or testing when the outcome requires it. This command is a local retrieval interface, not an MCP server. An MCP service can expose the same catalogue and package operations without changing their source of authority.

Standalone prompts retain links to `main` so they work when copied. Those links can change after the prompt is copied: for a reproducible build, retrieve the linked guidance at the recorded Cosmos commit. The pattern coverage document is a historical snapshot; use the package manifests for the current scenario inventory.

The former root and `build-patterns/` paths contain compatibility pages that link to the authoritative locations. [Path map](index/path-map.json) · [Machine calibration](calibration/machine-calibration.md) · [Export setup](huggingface/SETUP.md)

[RAG ingestion and assurance package](RAG%20Server%20Documentation/README.md) provides the opt-in, review-only pinned passage corpus, exact scenario IDs, companion verification pointers, task routes and reproducible retrieval evaluations. Use it alongside the existing package interface, not as proof of implementation or test execution. Default production retrieval remains empty.

## Public pattern register and scope

The [public pattern register](Public_Pattern_Register/Public_Pattern_Register.md) and [pattern taxonomy](Public_Pattern_Register/Public_Pattern_Taxonomy.md) are review-only discovery and coverage assessment aids. All 175 currently in-scope core user tasks have substantive Cosmos guidance; seven native OS surfaces retain specialist scope with explicit integration dependencies. These are not additional Cosmos implementation packages. Consult the target platform guidance and assign a native product owner when those surfaces enter a host task. Counts are editorial, not executed test or conformance results.

| Register measure | Final review (31 December 2026) |
| --- | ---: |
| Retained canonical pattern records | 182 |
| Pattern families | 38 |
| Reviewed terms | 129 |
| Covered in-scope records | 175 |
| Specialist native-platform records | 7 |
| Outstanding in-scope guidance gaps or partial records | 0 |
| Unresolved scope records | 0 |

A family groups related user tasks for discovery; a record may represent a distinct variant or capability. Multiple records can therefore use one owning guide and its companion rather than separate packages. Use the [taxonomy lookup and maintenance instructions](Public_Pattern_Register/README.md#maintain-the-pattern-taxonomy) before creating a new guide. See the [final scope disposition](Public_Pattern_Register/README.md#final-scope-disposition) for the assessment boundaries and current register maintenance rules.

## Guide index

- [Design Patterns](#design-patterns) — reusable components and service journeys.
- [Design Practices](#design-practices) — principles and techniques for designing accessible interfaces.

### Design Patterns

Reusable components and service journeys that help people complete a specific task.

#### Navigation and finding content

- [Breadcrumbs](patterns/breadcrumbs/guide.md) — show where the current page sits in the site hierarchy.
- [Filter and Sort](patterns/filter-and-sort/guide.md) — help people narrow results and change their order.
- [Global Navigation](patterns/global-navigation/guide.md) — help people reach main destinations and shared services, choose languages and apps, find signed content and navigate indexes and hubs.
- [Load More](patterns/load-more/guide.md) — let people request another batch of results and continue from where they stopped.
- [Mega Menu](patterns/mega-menu/guide.md) — organise groups of navigation links in expandable panels.
- [Numbered Pagination](patterns/numbered-pagination/guide.md) — let people open a known page of results and return without losing their query or filters.
- [Search](patterns/search/guide.md) — label search by scope and make suggestions or command palettes usable.
- [Site Menus](patterns/site-menus/guide.md) — help people find pages within a site or service.

#### Browsing and revealing content

- [Accordion](patterns/accordion/guide.md) — let people expand and scan related sections.
- [Cards](patterns/cards/guide.md) — group related content and actions into items people can browse.
- [Carousels and Sliders](patterns/carousels-and-sliders/guide.md) — paged slides, scrolling lists, value inputs and media galleries.
- [Disclosure](patterns/disclosure/guide.md) — show and hide supplementary content in place.
- [Expandable Content Previews](patterns/expandable-content-previews/guide.md) — let people reveal more content and resume reading where the preview ended.
- [Metadata Strips](patterns/metadata-strips/guide.md) — show supporting details such as source, publication time, review and supersession status, and duration.
- [Promotional Cards](patterns/promotional-cards/guide.md) — present featured content, a preview or a clear next action.
- [Tabs](patterns/tabs/guide.md) — let people switch between related panels.
- [Tooltips](patterns/tooltips/guide.md) — provide brief, non-interactive supplementary information without hiding labels.

#### Panels and dialogs

- [Drawer](patterns/drawer/guide.md) — non-modal side panels and modal drawers; companion checks for split views, scroll regions and sticky content.
- [Information Panels](patterns/information-panels/guide.md) — contextual panels, requested help, rich previews and optional feature tours; static content companion checks.
- [Dialogs (Modal Dialogs)](patterns/modal-dialogs/guide.md) — modal and non-modal focus, background access, dismissal and return.

#### Data, input and media controls

- [Calendars and Date Pickers](patterns/calendars-and-date-pickers/guide.md) — date entry, calendar selection and availability.
- [Data Tables](patterns/data-tables/guide.md) — native data tables, trees, tree grids, interactive grids, record management and spreadsheets.
- [Combobox](patterns/combobox/guide.md) — help people choose a value from suggestions, enter tokens and insert caret-triggered references.
- [Drag and Drop](patterns/drag-and-drop/guide.md) — accessible moves, reordering, image cropping, Kanban boards and alternatives to dragging.
- [Rating Stars](patterns/rating-stars/guide.md) — show the score and scale, or let people choose a rating.
- [Media Player Controls (Video Controls)](patterns/video-controls/guide.md) — make audio and video playback, seeking and applicable access services operable.

- [Switches and Toggle Buttons](patterns/switches-and-toggle-buttons/guide.md) — help people distinguish an on or off setting, a pressed tool and a command whose action changes.

#### Feedback, sharing and support

- [Badge](patterns/badge/guide.md) — show status, tags and counts; distinguish filters and removable selections.
- [Chatbots](patterns/chatbots/guide.md) — conversation, clarification before action, announcements, AI disclosure and alternative support.
- [Comments](patterns/comments/guide.md) — help people read, navigate and contribute to discussions, activity feeds and timelines.
- [Customer Surveys and Feedback](patterns/customer-surveys-and-feedback/guide.md) — accessible feedback throughout the customer journey.
- [Notifications and Status Messages](patterns/notifications-and-status-messages/guide.md) — make updates noticeable, actionable and available to revisit; cover service states, confirmed outcomes and submission records.
- [Progress and Loading Indicators (Progress Indicators)](patterns/progress-indicators/guide.md) — measured and unknown progress, loading feedback, spinners, skeletons, step indicators and recovery; distinct bounded meters.
- [Share Tools](patterns/share-tools/guide.md) — let people share a page, copy a specific value or print selected content.
- [Support, Escalation and Handoffs](journeys/support-escalation-and-handoffs/guide.md) — help people reach support, follow clinically approved care signposting, delegate bounded tasks and understand who owns the next step.

#### Transactions, choices and returning to a task

- [Authentication](journeys/authentication/guide.md) — account creation, contact verification, sign-in and account recovery.
- [Baskets and Checkout](journeys/baskets-and-checkout/guide.md) — product inspection, saved-item price review, basket editing, order review, payment and recovery.
- [Form Error Recovery](journeys/form-error-recovery/guide.md) — help people find, correct and resubmit form errors without losing valid answers.
- [Call to Action](patterns/call-to-action/guide.md) — help people recognise and use actions, including grouped commands, menus, toolbars, overflow and launchers.
- [Refusal, Cancellation and Exit](journeys/refusal-cancellation-and-exit/guide.md) — decline or revise choices, leave sensitive content quickly, leave a task or cancel a service.
- [Reminders and Saved Actions](journeys/reminders-and-saved-actions/guide.md) — optional reminders and a reliable route back.
- [Saving and Resuming a Task](journeys/saving-and-resuming-a-task/guide.md) — service entry, eligibility, task lists, multi-step journeys, saving changes, undo and redo, draft feedback, return routes and recovery.
- [Showing What Changed Before Confirmation](journeys/showing-what-changed-before-confirmation/guide.md) — check answers, review changed details and approve delegated actions before committing.

### Design Practices

Principles and techniques that apply across components, pages and journeys.

#### Page structure and navigation

- [Anchors and Links](practices/anchors-and-links.md) — make link destinations and behaviour clear.
- [Client-side Routing](practices/client-side-routing.md) — update page context and focus when the route changes.
- [Headings](practices/headings.md) — section labels, heading levels and heading navigation.
- [Landmarks](practices/landmarks.md) — roles, names and landmark navigation checks.
- [Layout](practices/layout.md) — meaningful visual, reading and keyboard order, split views, scroll regions, embeds, sticky content and separators.
- [Page Metadata](practices/page-metadata.md) — declare the title, language, text direction and viewport.
- [Page Structure](practices/page-structure.md) — document titles, page markup, skip links, page and app shells, public organisation identity, documentation pages, lists and collections.

#### Visual design and content

- [Charts, Graphs and Maps](patterns/charts-graphs-and-maps/guide.md) — data visualisation, structured alternatives, dashboards, trace waterfalls, routes and embedded-content checks.
- [Colour, contrast and meaning](practices/colour-contrast-and-meaning.md) — communicate without relying on colour alone and support user display settings.
- [Functional Alternative Text](practices/functional-alternative-text.md) — describe the purpose of an image in its context, including avatar identity and fallback.
- [Icons](practices/icons.md) — make icon meaning clear and support changes to display colours.
- [Infographics](practices/infographics.md) — communicate a graphic’s main finding and make supporting information available.
- [Motion and Animation](practices/motion-and-animation.md) — keep motion optional and respect reduced-motion preferences.
- [Typography](practices/typography.md) — readable type, spacing, text resizing and literal code examples.

#### Interaction and changes

- [Affordances, Signifiers and Design Conventions](practices/affordances-signifiers-and-design-conventions.md) — clues that help people recognise and predict actions.
- [Dynamic Content](practices/dynamic-content.md) — update content, focus and announcements appropriately, including pull to refresh.
- [Focus](practices/focus.md) — keep keyboard focus visible and manage where it moves.
- [Keyboard Navigation](practices/keyboard-navigation.md) — make tasks operable with a keyboard or equivalent input, with optional discoverable shortcuts.
- [Progressive Enhancement](practices/progressive-enhancement.md) — keep essential content and actions usable when enhancements fail.

#### Form design

- [Forms](practices/forms.md) — help people enter information, edit values and structured content, manage text limits and files, correct errors and submit.
- [HTML Form Elements](practices/html-form-elements.md) — use native fields, labels and instructions; support specialised formats, sensitive entry, numeric steppers and selection controls.
- [Labels](practices/labels.md) — give controls visible labels and meaningful accessible names.

#### Understanding and choice

- [Alternatives to Deceptive Patterns](practices/alternatives-to-deceptive-patterns.md) — find alternatives to designs that pressure, mislead or obstruct people.
- [ARIA and Screen Reader Usability](practices/aria-and-screen-reader-usability.md) — use ARIA to fill real semantic gaps and review the complete screen reader experience.
- [Visually Hidden Content](practices/visually-hidden-content.md) — choose how content is hidden and keep visibility, accessibility-tree exposure and focus behaviour consistent.
- [Designing the Screen Reader Journey](practices/designing-the-screen-reader-journey.md) — task-level review of reading, focus and feedback.
- [Informed Choice and Preferences](practices/informed-choice-and-preferences.md) — compare options, understand terms and control cookie, contact and resource permissions.
- [Making Important Information Stand Out](practices/making-important-information-stand-out.md) — visual emphasis, quotation and callout text, and screen reader announcements.

## Using the guides

Use a build companion to specify the behaviour you want, then use Cosmos QA to check that behaviour in your own product.

### Build a pattern

1. **Start with the task.** Find the pattern in the [Design Patterns index](#design-patterns). Read its introduction, variants and recommended behaviour. Choose the variant that helps the person complete the task and note its dependencies. For a journey with several patterns, record the entry point, completion condition and recovery routes before choosing the components.
2. **Open the build companion.** Follow **Build this pattern** in the guide or use the package catalogue. Copy the standalone prompt, including its Gherkin scenarios, into your implementation brief or agent session. Add the host product, scope, supported inputs, browsers and assistive technology, and any service or design-system constraints.
3. **Use the retrieval pack when a decision needs context.** Follow the named source sections to compare variants, find shared guidance or resolve an exception. Record the decision, source revision and any assumption that needs confirmation.
4. **Write the contract before implementation.** Use the [Component Semantics Contract template](contracts/Component%20Semantics%20Contract.md#contract-template) for each variant with distinct behaviour. Capture labels, names, roles, states, relationships, focus, feedback, fallback and recovery as applicable. Use the scenario IDs to connect the contract to the build and tests. Reconcile the contract with the interface that actually renders.

### Check the outcomes with Cosmos QA

1. **Select the checks.** Start with the companion’s verification plan and the owning guide’s **Testing Approach and ACT Scripts**. Open the pattern row in the [accessibility testing matrix](testing-matrix/README.md). Use its canonical references to confirm test IDs, scope and any WCAG relationship. Keep standards, design-system expectations and usability findings identifiable in the record.
2. **Confirm what applies.** Read the [targeted QA index](qa/README.md) and the linked procedures. Apply imported and local ACT-style checks only to the variants they cover. For a W3C ACT rule, confirm its published status, applicability and expected outcome. Add a host check for any outcome the existing tests only partly cover.
3. **Prepare the test.** For each applicable scenario, record a route or fixture, initial state, actions and observable expected result. Include relevant errors, recovery and fallback, and test the pattern both on its own and where it is used in a real task. Gherkin describes the intended result. To run it in a test runner, bind the steps to actions and assertions for your build.
4. **Choose who or what runs each check.** Use automation for repeatable assertions such as exposed state and focus destination. An agent can run those checks, collect evidence and flag discrepancies. Use human technical testing for actual assistive technology behaviour and judgements such as whether feedback is clear. Use representative tasks with users to assess discoverability, understanding and independent completion.
5. **Record and act on the evidence.** Keep the scenario and test IDs, build revision, variant, environment, method, expected and observed results, evidence and owner. Use the matrix’s result states and explain exclusions, blockers and uncertainty. Fix failed outcomes and retest the affected states. Give pending checks and decisions a named owner so they remain visible at release review.

For example, when building manual Tabs, check that the arrow keys move focus while selection stays put, Enter or Space changes the selected panel, and reverse keyboard entry reaches the selected tab. A browser test can assert those transitions. A tester using a supported screen reader can check whether the tab and panel are understandable during real navigation. [Tabs build companion](patterns/tabs/build.md) · [Tabs guide and tests](patterns/tabs/guide.md#testing-approach-and-act-scripts)

[Agent instructions for integrating Cosmos into delivery](AGENTS.md#integrate-cosmos-into-agent-led-delivery)

To evaluate how an agent applies these guides, use the [Cosmos calibration trial](calibration). It includes component and interrupted-journey prompts, assessor expectations and an evidence template. The calibration pack is maintained in the GitHub source repository and is not included in the curated Hugging Face export.

## Shared implementation guidance

| Topic | Implementation | Related checks or variations |
| --- | --- | --- |
| Dialogs | [Modal Dialogs](patterns/modal-dialogs/guide.md) — manage focus, dismissal and return when a task requires a dialog. | [Opening a dialog from a card](patterns/cards/guide.md#revealing-content-or-opening-a-dialog) — handle the transition from a card action into a dialog.<br>[Dynamic Content](practices/dynamic-content.md) — update content, focus and announcements appropriately. |
| Disclosure | [Disclosure](patterns/disclosure/guide.md) — show and hide supplementary content in place. | [Accordion](patterns/accordion/guide.md) — let people expand and scan related sections.<br>[Mega Menu](patterns/mega-menu/guide.md) — organise groups of navigation links in expandable panels. |
| Tooltips | [Tooltips](patterns/tooltips/guide.md) — show brief, non-interactive information associated with a trigger. | [Icons](practices/icons.md#tooltips) — keep icon-only control names available independently of a tooltip.<br>[Labels](practices/labels.md#icon-only-controls) — provide visible labels and accessible names. |
| Screen reader semantics | [ARIA and Screen Reader Usability](practices/aria-and-screen-reader-usability.md) — use ARIA to express genuine semantic needs and review the full screen reader experience. | [Labels](practices/labels.md) — align visible labels and accessible names.<br>[Designing the Screen Reader Journey](practices/designing-the-screen-reader-journey.md) — review task-level navigation, focus and feedback. |
| Hidden content | [Visually Hidden Content](practices/visually-hidden-content.md) — choose the intended visual and accessibility-tree state and manage focus. | [ARIA and Screen Reader Usability](practices/aria-and-screen-reader-usability.md) — apply ARIA only to express a real semantic need.<br>[Focus](practices/focus.md) — keep keyboard focus visible and manage where it moves.<br>[Disclosure](patterns/disclosure/guide.md) — implement an interactive open or closed state. |
| Search landmarks and controls | [Search](patterns/search/guide.md) — build a labelled search experience and manage suggestions and results. | [Page Structure](practices/page-structure.md#search) — use a search landmark in page structure.<br>[Labels](practices/labels.md) — provide a persistent field label and meaningful control names. |
| Forms | [HTML Form Elements](practices/html-form-elements.md) — use native fields and associate them with labels and instructions. | [Forms](practices/forms.md) — form validation and error recovery.<br>[Labels](practices/labels.md) — visible labels and accessible names. |
| Document titles, page markup and skip links | [Page Structure](practices/page-structure.md) — organise the page with a title, landmarks and a skip link. | [Page Metadata](practices/page-metadata.md) — declare the title, language, text direction and viewport.<br>[Keyboard Navigation](practices/keyboard-navigation.md) — make tasks operable with a keyboard or equivalent input. |
| Heading wording, levels and navigation | [Headings](practices/headings.md) — use headings to give the page a meaningful outline. | [Page Structure](practices/page-structure.md) — organise the page with a title, landmarks and a skip link. |
| Landmark roles, names and navigation | [Landmarks](practices/landmarks.md) — identify the main page regions for navigation. | [Page Structure](practices/page-structure.md) — organise the page with a title, landmarks and a skip link. |
| Resize and reflow | [Typography](practices/typography.md#responsiveness) — text resizing, zoom and reflow. | [Progressive Enhancement](practices/progressive-enhancement.md) — keep essential content and actions usable when enhancements fail. |

## Related Double-FW guidance

| If you need guidance on | Read |
| --- | --- |
| Cognitive design, familiarity and decision-making | [Cognitive UX Design](https://github.com/Double-FW/Cognitive-UX-Design/blob/main/Cognitive%20Design%20Principles.md) — apply ten principles for attention, memory and decision-making. |
| Consistent experiences across input and output modes | [Design Thinking: multimodal design (draft for review)](https://github.com/Double-FW/Design_Thinking/blob/main/methodology/multimodal-design/meaning-input-output-and-continuity.md) — preserve meaning and control across input and output modes. |
| Typography for products and brands | [Accessible Typography for UX and Brand Systems](https://github.com/Double-FW/Accessible-Typography-for-UX-and-Brand-Systems/blob/main/Accessible_Typography_for_UX_and_Brand_Systems.md) — choose and apply type that supports readability across products. |
| Accessible data visualisation and maps | [Inclusive Design of Charts, Graphs, Maps and Dynamic Complex Graphics](https://github.com/Double-FW/Accessible_Charts_Graphs_and_Maps/blob/main/Inclusive_Design_Charts_Maps_and_Complex_Graphics.md) — design visualisations with accessible ways to explore data and spatial information. |
| Chat interfaces, transcript navigation and announcements | [Inclusive Chatbot Interface Reference](https://github.com/Double-FW/Accessible-Chatbots/blob/main/Inclusive_Chatbot_Interface_Reference.md) — design chatbot controls, transcript navigation, feedback and handoffs. |
| Playback, media preferences and interface controls | [Accessible Interactive Media Control](https://github.com/Double-FW/Inclusive-Media-Interfaces/blob/main/Accessible_Interactive_Media_Control.md) — support flexible interaction and clear feedback for media playback. |
| Identifying patterns that undermine informed choice | [Deceptive Patterns and Inclusive Experience Evaluation](https://github.com/Double-FW/Deceptive_Patterns_and-Inclusive_Experience_Evaluation/blob/main/README.md) — identify and evaluate patterns that pressure or obstruct people. |
| Planning accessibility testing and recording evidence | [QA Accessibility Testing](https://github.com/Double-FW/QA_Accessibility_Testing/blob/main/README.md) — plan tests, map evidence and report accessibility outcomes. |

## Licence

See the [MIT licence](LICENSE) — copyright, contributor credits and terms of reuse.

## Agentic experience guidance

For patterns and journeys where an agent proposes, changes or completes actions, use the [LGIR+S Agentic Experience Principles](https://github.com/Double-FW/LGIR-S-Agentic-Experience-Principles) to consider legibility, governance, interpretation, robustness and satisfactory outcomes. LGIR+S is an editorial draft. Evaluate its relevance and outcomes with people affected by the experience.

## About the author
Gareth Ford Williams is a senior leader in accessibility and inclusive design and co-founder of Double FW Ltd. His work spans accessibility, UX, technical standards, assistive technology and inclusive media. At the BBC, he led accessibility and UX work and chaired standards governance, translating research and policy into practical guidance.

## About Double FW Ltd
Double FW Ltd is a UK accessibility and inclusive design consultancy. It helps organisations build accessibility into strategy, governance, brands, products, content and services. Its public repositories provide practical guidance for people and AI-assisted workflows.
