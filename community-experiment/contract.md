# Component semantics contract


Copy the record into the host’s design system or component documentation. Replace placeholders with the variant’s behaviour. Use `null` for an unresolved value and explain what would resolve it under `review_notes`. Use an empty list when a reviewed list has no applicable items. The fields form a reusable YAML structure. The host can add its own fields and validation.

```yaml
schema_version: "1.0"
component_id: "<stable component ID>"
variant_id: "<stable variant ID>"
status: "draft"
task: "<what the person needs to do>"
scope:
  platform: "web"
  applies_when: "<applicability condition>"
  dependencies: []
  supported_environments: null
sources:
  - kind: "cosmos_guidance"
    location: "<owning guide section>"
elements:
  - id: "<element ID within the contract>"
    native_element: "<element or host equivalent>"
    exposed_role: "<role interop expectation, where applicable>"
    visible_label: null
    accessible_name: null
    accessible_description: null
    relationships: []
initial_state: "<state ID>"
states:
  - id: "<state ID>"
    programmatic_state: {}
    visibility: "<what is visible>"
    accessibility_tree: "<what is exposed>"
    tab_sequence: "<what Tab and Shift+Tab can reach>"
transitions:
  - from: "<state ID>"
    action: "<trigger and input or event>"
    to: "<state ID>"
    focus: "<where focus remains or moves>"
    feedback: "<visible and programmatic outcome>"
fallback:
  scripts_unavailable: null
  css_unavailable: null
checks:
  - id: "<stable check ID>"
    action: "<starting state and repeatable steps>"
    expected: "<observable result>"
    method: "<automated, assisted, manual or participant research>"
    source: "<guide section, procedure or canonical QA ID>"
    standards_relationships: []
    result_status: "not run"
review_notes: []
```
