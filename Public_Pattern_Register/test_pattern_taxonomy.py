"""Regression tests for family routing and preservation of distinct tasks."""
import copy
import json
from pathlib import Path
import unittest

import sync_pattern_taxonomy as taxonomy
import sync_guidance_coverage as coverage_validator


class TaxonomyTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.data = json.loads(taxonomy.REGISTER.read_text(encoding="utf-8"))
        cls.risk = taxonomy.RISK_MD.read_text(encoding="utf-8")
        cls.index = taxonomy.validate(cls.data, cls.risk)

    def resolve(self, term):
        return taxonomy.resolve(term, *self.index)

    def test_media_family_preserves_distinct_records_and_coverage(self):
        family = self.resolve("Media player controls")
        self.assertEqual(family["status"], "family")
        self.assertEqual(family["family"]["id"], "fam-media-player-controls")
        self.assertEqual(set(family["family"]["member_pattern_ids"]), {
            "pat-video-player-controls", "pat-audio-player-controls",
            "pat-media-accessibility-controls",
        })
        self.assertEqual(self.resolve("pat-audio-player-controls")["record"]["guidance_coverage"]["status"], "covered")
        self.assertEqual(self.resolve("pat-media-accessibility-controls")["record"]["record_kind"], "capability")

    def test_progress_family_preserves_task_boundaries_and_skeleton_coverage(self):
        family = self.resolve("fam-progress-and-loading")
        self.assertEqual(set(family["family"]["member_pattern_ids"]), {
            "pat-progress-bar-or-gauge", "pat-loading-feedback",
            "pat-skeleton-placeholder",
        })
        skeleton = self.resolve("pat-skeleton-placeholder")["record"]["guidance_coverage"]
        self.assertEqual(skeleton["status"], "covered")
        self.assertEqual(skeleton["references"][0]["fragment"], "skeleton-placeholders")
        self.assertNotIn("pat-step-indicator", family["family"]["member_pattern_ids"])
        self.assertNotIn("pat-meter", family["family"]["member_pattern_ids"])

    def test_contextual_information_families_keep_distinct_behaviours(self):
        expected = {
            "fam-disclosure": {"pat-accordion", "pat-disclosure", "pat-tabs", "pat-text-truncation"},
            "fam-supplementary-information": {"pat-disclosure-popover", "pat-hover-card", "pat-tooltip", "pat-toggletip"},
            "fam-overlays-and-onboarding": {"pat-dialog", "pat-drawer-or-sheet", "pat-tour-or-coachmark"},
        }
        for family, members in expected.items():
            self.assertEqual(set(self.resolve(family)["family"]["member_pattern_ids"]), members)
            for pid in members:
                self.assertEqual(self.resolve(pid)["record"]["guidance_coverage"]["status"], "covered")
        for pid, fragment in {
            "pat-hover-card": "hover-cards-and-rich-previews",
            "pat-toggletip": "requested-help-toggletip",
            "pat-tour-or-coachmark": "feature-tours-and-coachmarks",
        }.items():
            self.assertEqual(self.resolve(pid)["record"]["guidance_coverage"]["references"][0]["fragment"], fragment)
        dialog = self.resolve("pat-dialog")["record"]["guidance_coverage"]["references"]
        self.assertEqual({ref["fragment"] for ref in dialog}, {"modal-dialog", "non-modal-dialogs"})

    def test_service_status_and_outcome_families(self):
        families = {
            "fam-notifications-and-status": {"pat-inline-notice", "pat-page-notice", "pat-toast-or-snackbar", "pat-notification-centre", "pat-live-announcement"},
            "fam-service-states": {"pat-empty-state", "pat-service-error-page", "pat-partial-service-availability"},
            "fam-confirmation-and-receipts": {"pat-confirmation-page", "pat-keep-a-submission-record"},
        }
        for family, ids in families.items():
            self.assertEqual(set(self.resolve(family)["family"]["member_pattern_ids"]), ids)
            for pid in ids:
                self.assertEqual(self.resolve(pid)["record"]["guidance_coverage"]["status"], "covered")
        for pid, fragment in {
            "pat-page-notice": "page-and-service-notices",
            "pat-empty-state": "empty-states",
            "pat-service-error-page": "service-error-pages",
            "pat-partial-service-availability": "partial-service-availability",
            "pat-confirmation-page": "confirmation-pages",
            "pat-keep-a-submission-record": "keep-a-submission-record",
        }.items():
            ref = self.resolve(pid)["record"]["guidance_coverage"]["references"][0]
            self.assertEqual(ref["path"], "patterns/notifications-and-status-messages/guide.md")
            self.assertEqual(ref["fragment"], fragment)

    def test_specialised_form_fields_and_recovery(self):
        cases = {
            "pat-specialised-input": ("practices/html-form-elements.md", "specialised-input-formats-and-units"),
            "pat-name-entry": ("practices/html-form-elements.md", "name-entry"),
            "pat-address-entry": ("practices/html-form-elements.md", "address-entry"),
            "pat-bank-detail-entry": ("practices/html-form-elements.md", "bank-detail-entry"),
            "pat-payment-card-entry": ("practices/html-form-elements.md", "payment-card-entry"),
            "pat-national-insurance-number-entry": ("practices/html-form-elements.md", "national-insurance-number-entry"),
            "pat-nhs-number-entry": ("practices/html-form-elements.md", "nhs-number-entry"),
            "pat-equality-information-entry": ("practices/html-form-elements.md", "equality-information-entry"),
            "pat-character-count": ("practices/forms.md", "character-and-word-counts"),
        }
        for pid, (path, fragment) in cases.items():
            record = self.resolve(pid)["record"]
            self.assertEqual(record["family_id"], "fam-form-fields")
            coverage = record["guidance_coverage"]
            self.assertEqual(coverage["status"], "covered")
            self.assertEqual((coverage["references"][0]["path"], coverage["references"][0]["fragment"]), (path, fragment))
        for pid in ("pat-field-validation", "pat-form-error-summary"):
            record = self.resolve(pid)["record"]
            self.assertEqual(record["family_id"], "fam-form-error-recovery")
            self.assertEqual(record["guidance_coverage"]["status"], "covered")

    def test_date_time_file_and_specialised_selection_coverage(self):
        cases = {
            "pat-segmented-control": ("practices/html-form-elements.md", "segmented-controls"),
            "pat-listbox": ("practices/html-form-elements.md", "standalone-listboxes"),
            "pat-dual-list-selector": ("practices/html-form-elements.md", "dual-list-selectors"),
            "pat-visual-option-card": ("practices/html-form-elements.md", "selectable-option-cards"),
            "pat-file-upload": ("practices/forms.md", "file-upload"),
            "pat-file-preview-and-management": ("practices/forms.md", "file-preview-and-management"),
            "pat-time-picker": ("patterns/calendars-and-date-pickers/guide.md", "time-entry-and-time-pickers"),
            "pat-date-and-time-picker": ("patterns/calendars-and-date-pickers/guide.md", "combined-date-and-time-selection"),
        }
        for pid, (path, fragment) in cases.items():
            coverage = self.resolve(pid)["record"]["guidance_coverage"]
            self.assertEqual(coverage["status"], "covered")
            self.assertEqual((coverage["references"][0]["path"], coverage["references"][0]["fragment"]), (path, fragment))
        for family, ids in {
            "fam-date-and-time": {"pat-date-entry", "pat-date-picker", "pat-time-picker", "pat-date-and-time-picker"},
            "fam-files": {"pat-file-upload", "pat-file-preview-and-management"},
        }.items():
            self.assertEqual(set(self.resolve(family)["family"]["member_pattern_ids"]), ids)
            for pid in ids:
                self.assertEqual(self.resolve(pid)["record"]["guidance_coverage"]["status"], "covered")
        for pid in ("pat-segmented-control", "pat-listbox", "pat-dual-list-selector", "pat-visual-option-card"):
            self.assertEqual(self.resolve(pid)["record"]["family_id"], "fam-selection")

    def test_command_family_coverage_and_boundaries(self):
        cases = {
            "pat-button-group": ("patterns/call-to-action/guide.md", "button-groups"),
            "pat-split-button": ("patterns/call-to-action/guide.md", "split-buttons"),
            "pat-menu": ("patterns/call-to-action/guide.md", "command-menus-and-menubars"),
            "pat-toolbar": ("patterns/call-to-action/guide.md", "toolbars"),
            "pat-search-command-palette": ("patterns/search/guide.md", "search-command-palettes"),
            "pat-overflow-controls": ("patterns/call-to-action/guide.md", "overflow-controls"),
            "pat-keyboard-shortcut-hint": ("practices/keyboard-navigation.md", "keyboard-shortcut-hints"),
            "pat-expandable-action-launcher": ("patterns/call-to-action/guide.md", "expandable-action-launchers"),
        }
        ids = set(self.resolve("fam-commands")["family"]["member_pattern_ids"])
        self.assertTrue(set(cases).issubset(ids))
        for pid, (path, fragment) in cases.items():
            record = self.resolve(pid)["record"]
            self.assertEqual(record["family_id"], "fam-commands")
            coverage = record["guidance_coverage"]
            self.assertEqual(coverage["status"], "covered")
            self.assertEqual((coverage["references"][0]["path"], coverage["references"][0]["fragment"]), (path, fragment))
        self.assertNotIn("pat-site-or-app-navigation", ids)
        self.assertNotIn("pat-segmented-control", ids)

    def test_navigation_and_page_structure_coverage(self):
        cases = {
            "pat-language-selection": ("patterns/global-navigation/guide.md", "language-selection", "fam-navigation"),
            "pat-app-launcher": ("patterns/global-navigation/guide.md", "app-launchers", "fam-navigation"),
            "pat-sign-language-content-discovery": ("patterns/global-navigation/guide.md", "sign-language-content-discovery", "fam-navigation"),
            "pat-alphabetical-index-page": ("patterns/global-navigation/guide.md", "alphabetical-index-pages", "fam-navigation"),
            "pat-topic-hub": ("patterns/global-navigation/guide.md", "topic-hubs", "fam-navigation"),
            "pat-page-and-app-shell": ("practices/page-structure.md", "page-and-app-shells", "fam-page-structure"),
            "pat-public-organisation-identifier": ("practices/page-structure.md", "public-organisation-identifiers", "fam-page-structure"),
            "pat-documentation-page": ("practices/page-structure.md", "documentation-pages", "fam-page-structure"),
        }
        for pid, (path, fragment, family) in cases.items():
            record = self.resolve(pid)["record"]
            self.assertEqual(record["family_id"], family)
            coverage = record["guidance_coverage"]
            self.assertEqual(coverage["status"], "covered")
            self.assertEqual((coverage["references"][0]["path"], coverage["references"][0]["fragment"]), (path, fragment))
        self.assertNotEqual(self.resolve("pat-app-launcher")["record"]["family_id"], self.resolve("pat-expandable-action-launcher")["record"]["family_id"])
        self.assertNotEqual(self.resolve("pat-sign-language-content-discovery")["record"]["family_id"], self.resolve("pat-media-accessibility-controls")["record"]["family_id"])

    def test_service_journey_and_review_coverage(self):
        cases = {
            "pat-eligibility-check": ("journeys/saving-and-resuming-a-task/guide.md", "eligibility-checks", "fam-service-journeys"),
            "pat-service-entry": ("journeys/saving-and-resuming-a-task/guide.md", "service-entry", "fam-service-journeys"),
            "pat-task-list": ("journeys/saving-and-resuming-a-task/guide.md", "task-lists", "fam-service-journeys"),
            "pat-multi-step-journey": ("journeys/saving-and-resuming-a-task/guide.md", "multi-step-journeys", "fam-service-journeys"),
            "pat-step-indicator": ("patterns/progress-indicators/guide.md", "step-indicators", "fam-service-journeys"),
            "pat-care-signposting": ("journeys/support-escalation-and-handoffs/guide.md", "care-signposting", "fam-service-journeys"),
            "pat-form-check-answers": ("journeys/showing-what-changed-before-confirmation/guide.md", "check-answers", "fam-review-and-confirm"),
            "pat-review-before-delegated-action": ("journeys/showing-what-changed-before-confirmation/guide.md", "review-before-delegated-action", "fam-review-and-confirm"),
        }
        for pid, (path, fragment, family) in cases.items():
            record = self.resolve(pid)["record"]
            self.assertEqual(record["family_id"], family)
            coverage = record["guidance_coverage"]
            self.assertEqual(coverage["status"], "covered")
            self.assertEqual((coverage["references"][0]["path"], coverage["references"][0]["fragment"]), (path, fragment))
        self.assertNotEqual(self.resolve("pat-step-indicator")["record"]["family_id"], self.resolve("pat-progress-bar-or-gauge")["record"]["family_id"])

    def test_editing_and_reversible_action_coverage(self):
        cases = {
            "pat-inline-edit": ("practices/forms.md", "inline-editing", "fam-editing"),
            "pat-rich-text-editor": ("practices/forms.md", "rich-text-editors", "fam-editing"),
            "pat-expression-builder": ("practices/forms.md", "expression-builders", "fam-editing"),
            "pat-token-field": ("patterns/combobox/guide.md", "token-fields", "fam-editing"),
            "pat-caret-triggered-suggestions": ("patterns/combobox/guide.md", "caret-triggered-suggestions", "fam-editing"),
            "pat-undo-and-redo": ("journeys/saving-and-resuming-a-task/guide.md", "undo-and-redo", "fam-editing"),
            "pat-save-changes": ("journeys/saving-and-resuming-a-task/guide.md", "save-changes", "fam-saving-and-resuming"),
            "pat-image-cropper": ("patterns/drag-and-drop/guide.md", "image-croppers", "fam-direct-manipulation"),
        }
        for pid, (path, fragment, family) in cases.items():
            record = self.resolve(pid)["record"]
            self.assertEqual(record["family_id"], family)
            coverage = record["guidance_coverage"]
            self.assertEqual(coverage["status"], "covered")
            self.assertEqual((coverage["references"][0]["path"], coverage["references"][0]["fragment"]), (path, fragment))
        self.assertNotEqual(self.resolve("pat-undo-and-redo")["record"]["family_id"], self.resolve("pat-save-changes")["record"]["family_id"])

    def test_collections_and_workspace_coverage(self):
        cases = {
            "pat-list": ("practices/page-structure.md", "lists-and-collections"),
            "pat-tree": ("patterns/data-tables/guide.md", "trees"),
            "pat-tree-grid": ("patterns/data-tables/guide.md", "tree-grids"),
            "pat-interactive-grid": ("patterns/data-tables/guide.md", "interactive-grids"),
            "pat-record-management": ("patterns/data-tables/guide.md", "record-management"),
            "pat-spreadsheet": ("patterns/data-tables/guide.md", "spreadsheets"),
            "pat-activity-feed-or-timeline": ("patterns/comments/guide.md", "activity-feeds-and-timelines"),
            "pat-kanban-board": ("patterns/drag-and-drop/guide.md", "kanban-boards"),
        }
        for pid, (path, fragment) in cases.items():
            record = self.resolve(pid)["record"]
            self.assertEqual(record["family_id"], "fam-collections")
            coverage = record["guidance_coverage"]
            self.assertEqual(coverage["status"], "covered")
            self.assertEqual((coverage["references"][0]["path"], coverage["references"][0]["fragment"]), (path, fragment))

    def test_identity_permissions_and_agent_control_coverage(self):
        cases = {
            "pat-exit-page-quickly": ("journeys/refusal-cancellation-and-exit/guide.md", "exit-this-page-quickly", "fam-refusal-and-exit"),
            "pat-contact-verification": ("journeys/authentication/guide.md", "contact-verification", "fam-authentication"),
            "pat-account-creation": ("journeys/authentication/guide.md", "account-creation", "fam-authentication"),
            "pat-consent-and-cookie-preferences": ("practices/informed-choice-and-preferences.md", "consent-and-cookie-preferences", "fam-consent-and-preferences"),
            "pat-contact-preferences": ("practices/informed-choice-and-preferences.md", "contact-preferences", "fam-consent-and-preferences"),
            "pat-permission-request": ("practices/informed-choice-and-preferences.md", "permission-requests", "fam-consent-and-preferences"),
            "pat-ai-disclosure": ("patterns/chatbots/guide.md", "ai-disclosure", "fam-agent-delegation"),
            "pat-task-delegation": ("journeys/support-escalation-and-handoffs/guide.md", "task-delegation", "fam-agent-delegation"),
        }
        for pid, (path, fragment, family) in cases.items():
            record = self.resolve(pid)["record"]
            self.assertEqual(record["family_id"], family)
            coverage = record["guidance_coverage"]
            self.assertEqual(coverage["status"], "covered")
            self.assertEqual((coverage["references"][0]["path"], coverage["references"][0]["fragment"]), (path, fragment))

    def test_layout_embedding_and_content_coverage(self):
        cases = {
            "pat-layout-panel-and-split-view": ("practices/layout.md", "layout-panels-and-split-views", "fam-layout-and-scrolling"),
            "pat-scroll-region": ("practices/layout.md", "scroll-regions", "fam-layout-and-scrolling"),
            "pat-embedded-content": ("practices/layout.md", "embedded-content", "fam-layout-and-scrolling"),
            "pat-sticky-content": ("practices/layout.md", "sticky-content", "fam-layout-and-scrolling"),
            "pat-pull-to-refresh": ("practices/dynamic-content.md", "pull-to-refresh", "fam-layout-and-scrolling"),
            "pat-separator": ("practices/layout.md", "separators", "fam-content-presentation"),
            "pat-code-example": ("practices/typography.md", "code-examples", "fam-content-presentation"),
            "pat-quote-or-callout-text": ("practices/making-important-information-stand-out.md", "quotes-and-callout-text", "fam-content-presentation"),
        }
        for pid, (path, fragment, family) in cases.items():
            record = self.resolve(pid)["record"]
            self.assertEqual(record["family_id"], family)
            coverage = record["guidance_coverage"]
            self.assertEqual(coverage["status"], "covered")
            self.assertEqual((coverage["references"][0]["path"], coverage["references"][0]["fragment"]), (path, fragment))

    def test_values_metadata_and_presentation_coverage(self):
        cases = {
            "pat-numeric-stepper": ("practices/html-form-elements.md", "numeric-stepper", "fam-values-and-measurement", "form-recovery-24"),
            "pat-colour-selection": ("practices/colour-contrast-and-meaning.md", "colour-selection", "fam-values-and-measurement", "form-recovery-25"),
            "pat-media-gallery": ("patterns/carousels-and-sliders/guide.md", "media-gallery", "fam-browsing-previews", "carousels-and-sliders-13"),
            "pat-avatar": ("practices/functional-alternative-text.md", "avatar", "fam-content-presentation", "badge-15"),
            "pat-tag-or-chip": ("patterns/badge/guide.md", "tag-or-chip", "fam-metadata-and-status-labels", "badge-16"),
            "pat-counter": ("patterns/badge/guide.md", "counter", "fam-metadata-and-status-labels", "badge-17"),
            "pat-meter": ("patterns/progress-indicators/guide.md", "meter", "fam-values-and-measurement", "progress-11"),
            "pat-content-currency-notice": ("patterns/metadata-strips/guide.md", "content-currency-notice", "fam-metadata-and-status-labels", "metadata-strips-05"),
        }
        for pid, (path, fragment, family, check) in cases.items():
            record = self.resolve(pid)["record"]
            self.assertEqual(record["family_id"], family)
            coverage = record["guidance_coverage"]
            self.assertEqual(coverage["status"], "covered")
            self.assertEqual((coverage["references"][0]["path"], coverage["references"][0]["fragment"]), (path, fragment))
            self.assertEqual(coverage["references"][1]["fragment"], check)

    def test_specialist_interactions_and_experiences_coverage(self):
        cases = {
            "pat-dashboard": ("patterns/charts-graphs-and-maps/guide.md", "dashboard", "fam-data-visualisation", "cgm-09"),
            "pat-trace-waterfall": ("patterns/charts-graphs-and-maps/guide.md", "trace-waterfall", "fam-data-visualisation", "cgm-10"),
            "pat-product-detail-page": ("journeys/baskets-and-checkout/guide.md", "product-detail-page", "fam-commerce", "baskets-and-checkout-09"),
            "pat-wishlist-price-update": ("journeys/baskets-and-checkout/guide.md", "wishlist-price-update", "fam-commerce", "baskets-and-checkout-10"),
            "pat-copy-control": ("patterns/share-tools/guide.md", "copy-control", "fam-sharing-and-output", "share-tools-09"),
            "pat-print": ("patterns/share-tools/guide.md", "print", "fam-sharing-and-output", "share-tools-10"),
            "pat-conversational-clarification": ("patterns/chatbots/guide.md", "conversational-clarification", "fam-conversation", "chatbots-13"),
        }
        for pid, (path, fragment, family, check) in cases.items():
            record = self.resolve(pid)["record"]
            self.assertEqual(record["family_id"], family)
            coverage = record["guidance_coverage"]
            self.assertEqual(coverage["status"], "covered")
            self.assertEqual((coverage["references"][0]["path"], coverage["references"][0]["fragment"]), (path, fragment))
            self.assertEqual(coverage["references"][1]["fragment"], check)

    def test_final_scope_is_resolved_without_inflating_coverage(self):
        expected = {"pat-system-quick-action", "pat-window", "pat-virtual-keyboard",
                    "pat-system-activity-surface", "pat-system-notification",
                    "pat-system-widget", "pat-multitasking"}
        by_id = coverage_validator.validate(self.data)
        specialist = {pid for pid, c in by_id.items() if c["status"] == "specialist"}
        self.assertEqual(specialist, expected)
        self.assertEqual(sum(c["status"] == "covered" for c in by_id.values()), 175)
        self.assertEqual(len(by_id), 182)
        self.assertFalse(any(c["status"] in {"gap", "partial", "scope_review"} for c in by_id.values()))
        for pid in expected:
            record = self.resolve(pid)["record"]
            self.assertEqual(record["record_kind"], "platform_pattern")
            self.assertEqual(record["family_id"], "fam-os-surfaces")
            self.assertTrue(record["guidance_coverage"]["scope_disposition"]["responsible_role"])
            self.assertTrue(all(ref["role"] == "dependency" for ref in record["guidance_coverage"]["references"]))
        summary = coverage_validator.summary(by_id)
        self.assertIn("175/175 (100.0%)", summary)
        self.assertIn("Specialist scope (external) | 7", summary)

    def test_specialist_requires_traceable_owner_and_no_coverage_claim(self):
        for mutation in ("owner", "source", "guidance", "missing_dependency"):
            with self.subTest(mutation=mutation):
                data = copy.deepcopy(self.data)
                c = next(p["guidance_coverage"] for p in data["patterns"] if p["id"] == "pat-window")
                if mutation == "owner":
                    c["scope_disposition"]["responsible_role"] = ""
                elif mutation == "source":
                    c["scope_disposition"]["source_evidence_ids"] = ["e0001"]
                elif mutation == "guidance":
                    c["references"][0]["role"] = "guidance"
                else:
                    c["references"] = []
                with self.assertRaises(ValueError):
                    coverage_validator.validate(data)

    def test_exact_existing_id_wins_over_ambiguous_names(self):
        for pid in self.index[0]:
            with self.subTest(pid=pid):
                self.assertEqual(self.resolve(pid)["record"]["id"], pid)

    def test_all_families_resolve(self):
        for fid, members in self.index[2].items():
            with self.subTest(fid=fid):
                self.assertEqual(self.resolve(fid)["family"]["member_pattern_ids"], members)

    def test_source_synonyms_and_narrower_terms(self):
        snackbar = self.resolve("SNACKBAR")
        self.assertEqual(snackbar["match_type"], "synonym")
        self.assertEqual(snackbar["record"]["id"], "pat-toast-or-snackbar")
        self.assertTrue(snackbar["evidence_ids"])
        spinner = self.resolve("Spinner")
        self.assertEqual(spinner["match_type"], "narrower_term")
        self.assertEqual(spinner["record"]["id"], "pat-loading-feedback")
        self.assertEqual(self.resolve("CommandPalette")["record"]["id"], "pat-search-command-palette")

    def test_ambiguous_terms_never_select_first_candidate(self):
        for label, expected in {
            "slider": {"pat-slider", "pat-carousel"},
            "menu": {"pat-menu", "pat-site-or-app-navigation", "pat-link-disclosure-menu"},
            "progress indicator": {"pat-progress-bar-or-gauge", "pat-step-indicator", "pat-loading-feedback"},
            "tabs": {"pat-tabs", "pat-tab-style-navigation"},
        }.items():
            with self.subTest(label=label):
                match = self.resolve(label)
                self.assertEqual(match["status"], "ambiguous")
                self.assertEqual({p["id"] for p in match["candidates"]}, expected)

    def test_unknown_term_not_guessed(self):
        self.assertEqual(self.resolve("sliderzzz")["status"], "not_found")

    def test_taxonomy_generated_views_are_current(self):
        patterns, families, members, ambiguities = self.index
        md = taxonomy.TAXONOMY.read_text(encoding="utf-8")
        self.assertEqual(md, taxonomy.render_taxonomy(self.data, patterns, families, members, ambiguities))
        public_md = taxonomy.PUBLIC_MD.read_text(encoding="utf-8")
        self.assertEqual(public_md, taxonomy.render_register(public_md, patterns, families))
        for pid in patterns:
            self.assertEqual(md.count(f'id="{pid}"'), 1)
            self.assertEqual(public_md.count(f'id="{pid}"'), 1)

    def test_invalid_family_rejected(self):
        bad = copy.deepcopy(self.data)
        bad["patterns"][0]["taxonomy"]["family_id"] = "fam-missing"
        with self.assertRaisesRegex(ValueError, "unknown family"):
            taxonomy.validate(bad, self.risk)

    def test_unrelated_evidence_rejected(self):
        bad = copy.deepcopy(self.data)
        p = next(p for p in bad["patterns"] if p["taxonomy"]["terms"])
        p["taxonomy"]["terms"][0]["evidence_ids"] = ["e-not-in-register"]
        with self.assertRaisesRegex(ValueError, "unrelated alias evidence"):
            taxonomy.validate(bad, self.risk)

    def test_unknown_risk_id_rejected(self):
        with self.assertRaisesRegex(ValueError, "Unknown pattern ID"):
            taxonomy.validate(self.data, self.risk + " pat-missing-risk-record")

    def test_duplicate_id_rejected(self):
        bad = copy.deepcopy(self.data)
        bad["patterns"].append(bad["patterns"][0])
        with self.assertRaisesRegex(ValueError, "Duplicate ID"):
            taxonomy.validate(bad, self.risk)

    def test_nonreciprocal_related_record_rejected(self):
        bad = copy.deepcopy(self.data)
        p = next(p for p in bad["patterns"] if p["taxonomy"]["related_pattern_ids"])
        target = p["taxonomy"]["related_pattern_ids"][0]
        peer = next(p for p in bad["patterns"] if p["id"] == target)
        peer["taxonomy"]["related_pattern_ids"].remove(p["id"])
        with self.assertRaisesRegex(ValueError, "non-reciprocal relation"):
            taxonomy.validate(bad, self.risk)


if __name__ == "__main__":
    unittest.main()
