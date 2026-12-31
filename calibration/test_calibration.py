"""Exercise the historical calibration guards without editing repository guidance."""
import contextlib
import io
import json
from pathlib import Path
import sys
import unittest
from unittest.mock import patch

import calibrate_architecture as architecture
import check_migrated_links as links

BASELINE = "793c086e438804931e0a379816cbf7cacbf30aa0"
ROOT = Path(__file__).resolve().parents[1]


class CalibrationTests(unittest.TestCase):
    def invoke(self, module, baseline=BASELINE):
        output = io.StringIO()
        with patch.object(sys, "argv", [module.__file__, "--baseline-ref", baseline]):
            with contextlib.redirect_stdout(output):
                code = module.main()
        return code, output.getvalue()

    def altered(self, module, relative, change):
        original = Path.read_text
        target = ROOT / relative

        def read(path, *args, **kwargs):
            text = original(path, *args, **kwargs)
            return change(text) if path == target else text

        with patch.object(Path, "read_text", read):
            return self.invoke(module)

    def test_current_architecture_and_historical_anchors(self):
        code, output = self.invoke(architecture)
        self.assertEqual(code, 0, output)
        report = json.loads(output)
        self.assertEqual(report["historical_stubs_checked"], report["mapped_sources"])
        self.assertEqual(report["build_scenarios"], 390)
        self.assertEqual(report["current_build_scenarios"], 499)

    def test_approved_navigation_wording_still_guarded(self):
        code, output = self.altered(
            architecture, "patterns/global-navigation/guide.md",
            lambda text: text + "\nUnapproved navigation wording.\n")
        self.assertNotEqual(code, 0)
        self.assertIn("Source wording differs: Global Navigation.md", output)

    def test_approved_new_navigation_scenario_still_guarded(self):
        code, output = self.altered(
            architecture, "patterns/global-navigation/build.md",
            lambda text: text.replace("@GLOBAL-NAVIGATION-20", "@UNEXPECTED-20", 1))
        self.assertNotEqual(code, 0)
        self.assertIn("Scenario tags differ: build-patterns/Global Navigation.md", output)

    def test_approved_page_structure_link_still_guarded(self):
        code, output = self.altered(
            links, "practices/page-structure.md",
            lambda text: text.replace("https://designsystem.digital.gov/components/identifier/",
                                      "https://example.invalid/unapproved", 1))
        self.assertNotEqual(code, 0)
        self.assertIn("Page_Structure.md link", output)

    def test_approved_service_journey_wording_still_guarded(self):
        code, output = self.altered(
            architecture, "journeys/saving-and-resuming-a-task/guide.md",
            lambda text: text + "\nUnapproved eligibility wording.\n")
        self.assertNotEqual(code, 0)
        self.assertIn("Source wording differs: Saving and Resuming a Task.md", output)

    def test_approved_delegated_action_scenario_still_guarded(self):
        code, output = self.altered(
            architecture, "journeys/showing-what-changed-before-confirmation/build.md",
            lambda text: text.replace("@SHOWING-WHAT-CHANGED-BEFORE-CONFIRMATION-07", "@UNEXPECTED-07", 1))
        self.assertNotEqual(code, 0)
        self.assertIn("Scenario tags differ: build-patterns/Showing What Changed Before Confirmation.md", output)

    def test_approved_care_signposting_link_still_guarded(self):
        code, output = self.altered(
            links, "journeys/support-escalation-and-handoffs/guide.md",
            lambda text: text.replace("https://service-manual.nhs.uk/design-system/patterns/help-users-decide-when-and-where-to-get-care",
                                      "https://example.invalid/unapproved", 1))
        self.assertNotEqual(code, 0)
        self.assertIn("Support, Escalation and Handoffs.md link", output)

    def test_approved_editing_wording_still_guarded(self):
        code, output = self.altered(
            architecture, "practices/forms.md",
            lambda text: text + "\nUnapproved rich text editing wording.\n")
        self.assertNotEqual(code, 0)
        self.assertIn("Source wording differs: Forms.md", output)

    def test_approved_caret_scenario_still_guarded(self):
        code, output = self.altered(
            architecture, "patterns/combobox/build.md",
            lambda text: text.replace("@COMBOBOX-08", "@UNEXPECTED-08", 1))
        self.assertNotEqual(code, 0)
        self.assertIn("Scenario tags differ: build-patterns/Combobox.md", output)

    def test_approved_crop_link_still_guarded(self):
        code, output = self.altered(
            links, "patterns/drag-and-drop/guide.md",
            lambda text: text.replace("guide.md#undo-and-redo", "guide.md#unapproved", 1))
        self.assertNotEqual(code, 0)
        self.assertIn("Drag and Drop.md link", output)

    def test_approved_collection_wording_still_guarded(self):
        code, output = self.altered(
            architecture, "patterns/data-tables/guide.md",
            lambda text: text + "\nUnapproved collection wording.\n")
        self.assertNotEqual(code, 0)
        self.assertIn("Source wording differs: Data Tables.md", output)

    def test_approved_workspace_scenario_still_guarded(self):
        code, output = self.altered(
            architecture, "patterns/data-tables/build.md",
            lambda text: text.replace("@DATA-TABLES-23", "@UNEXPECTED-23", 1))
        self.assertNotEqual(code, 0)
        self.assertIn("Scenario tags differ: build-patterns/Data Tables.md", output)

    def test_approved_feed_link_still_guarded(self):
        code, output = self.altered(
            links, "patterns/comments/guide.md",
            lambda text: text.replace("https://www.w3.org/WAI/ARIA/apg/patterns/feed/",
                                      "https://example.invalid/unapproved", 1))
        self.assertNotEqual(code, 0)
        self.assertIn("Comments.md link", output)

    def test_approved_account_creation_title_id_still_guarded(self):
        code, output = self.altered(
            architecture, "journeys/authentication/build.md",
            lambda text: text.replace("Scenario: AUTH-P2-16", "Scenario: UNEXPECTED-16", 1))
        self.assertNotEqual(code, 0)
        self.assertIn("Source wording differs: build-patterns/Authentication.md", output)

    def test_approved_permission_wording_still_guarded(self):
        code, output = self.altered(
            architecture, "practices/informed-choice-and-preferences.md",
            lambda text: text + "\nUnapproved permission wording.\n")
        self.assertNotEqual(code, 0)
        self.assertIn("Source wording differs: Informed Choice and Preferences.md", output)

    def test_approved_delegation_scenario_still_guarded(self):
        code, output = self.altered(
            architecture, "journeys/support-escalation-and-handoffs/build.md",
            lambda text: text.replace("@SUPPORT-ESCALATION-AND-HANDOFFS-05", "@UNEXPECTED-05", 1))
        self.assertNotEqual(code, 0)
        self.assertIn("Scenario tags differ: build-patterns/Support, Escalation and Handoffs.md", output)

    def test_approved_exit_source_still_guarded(self):
        code, output = self.altered(
            links, "journeys/refusal-cancellation-and-exit/guide.md",
            lambda text: text.replace("https://design-system.service.gov.uk/components/exit-this-page/",
                                      "https://example.invalid/unapproved", 1))
        self.assertNotEqual(code, 0)
        self.assertIn("Refusal, Cancellation and Exit.md link", output)

    def test_approved_split_view_wording_still_guarded(self):
        code, output = self.altered(
            architecture, "practices/layout.md",
            lambda text: text + "\nUnapproved layout wording.\n")
        self.assertNotEqual(code, 0)
        self.assertIn("Source wording differs: Layout.md", output)

    def test_approved_embed_scenario_still_guarded(self):
        code, output = self.altered(
            architecture, "patterns/charts-graphs-and-maps/build.md",
            lambda text: text.replace("@CGM-08", "@UNEXPECTED-08", 1))
        self.assertNotEqual(code, 0)
        self.assertIn("Scenario tags differ: build-patterns/Charts, Graphs and Maps.md", output)

    def test_approved_refresh_scenario_still_guarded(self):
        code, output = self.altered(
            architecture, "patterns/notifications-and-status-messages/build.md",
            lambda text: text.replace("@NOTIFICATIONS-AND-STATUS-MESSAGES-20", "@UNEXPECTED-20", 1))
        self.assertNotEqual(code, 0)
        self.assertIn("Scenario tags differ: build-patterns/Notifications and Status Messages.md", output)

    def test_approved_code_source_still_guarded(self):
        code, output = self.altered(
            links, "practices/typography.md",
            lambda text: text.replace("https://html.spec.whatwg.org/multipage/text-level-semantics.html#the-code-element",
                                      "https://example.invalid/unapproved", 1))
        self.assertNotEqual(code, 0)
        self.assertIn("Typography.md link", output)

    def test_approved_colour_selection_wording_still_guarded(self):
        code, output = self.altered(
            architecture, "practices/colour-contrast-and-meaning.md",
            lambda text: text + "\nUnapproved colour wording.\n")
        self.assertNotEqual(code, 0)
        self.assertIn("Source wording differs: Colour, Contrast and Meaning.md", output)

    def test_approved_meter_scenario_still_guarded(self):
        code, output = self.altered(
            architecture, "patterns/progress-indicators/build.md",
            lambda text: text.replace("@PROGRESS-11", "@UNEXPECTED-11", 1))
        self.assertNotEqual(code, 0)
        self.assertIn("Scenario tags differ: build-patterns/Progress Indicators.md", output)

    def test_approved_tag_scenario_still_guarded(self):
        code, output = self.altered(
            architecture, "patterns/badge/build.md",
            lambda text: text.replace("@BADGE-16", "@UNEXPECTED-16", 1))
        self.assertNotEqual(code, 0)
        self.assertIn("Scenario tags differ: build-patterns/Badge.md", output)

    def test_approved_dashboard_wording_still_guarded(self):
        code, output = self.altered(
            architecture, "patterns/charts-graphs-and-maps/guide.md",
            lambda text: text + "\nUnapproved dashboard wording.\n")
        self.assertNotEqual(code, 0)
        self.assertIn("Source wording differs: Charts, Graphs and Maps.md", output)

    def test_approved_print_scenario_still_guarded(self):
        code, output = self.altered(
            architecture, "patterns/share-tools/build.md",
            lambda text: text.replace("@SHARE-TOOLS-10", "@UNEXPECTED-10", 1))
        self.assertNotEqual(code, 0)
        self.assertIn("Scenario tags differ: build-patterns/Share Tools.md", output)

    def test_approved_clarification_scenario_still_guarded(self):
        code, output = self.altered(
            architecture, "patterns/chatbots/build.md",
            lambda text: text.replace("@CHATBOTS-13", "@UNEXPECTED-13", 1))
        self.assertNotEqual(code, 0)
        self.assertIn("Scenario tags differ: build-patterns/Chatbots.md", output)

    def test_approved_tab_history_binding_still_guarded(self):
        code, output = self.altered(
            architecture, "patterns/tabs/build.md",
            lambda text: text.replace("| TABS-HISTORY-11 | Cosmos direct links", "| TABS-HISTORY-11 | Unapproved check", 1))
        self.assertNotEqual(code, 0)
        self.assertIn("Source wording differs: build-patterns/Tabs.md", output)

    def test_current_links(self):
        code, output = self.invoke(links)
        self.assertEqual(code, 0, output)
        self.assertIn("documented exceptions 2; problems 0", output)

    def test_wrong_baseline_is_blocked(self):
        for module in (architecture, links):
            with self.subTest(module=module.__name__):
                code, output = self.invoke(module, "HEAD")
                self.assertNotEqual(code, 0)
                self.assertIn("blocked", output)

    def test_removed_scenario_is_rejected(self):
        code, output = self.altered(
            architecture, "patterns/accordion/build.md",
            lambda text: text.replace("@ACCORDION-01", "@UNEXPECTED-01", 1))
        self.assertNotEqual(code, 0)
        self.assertIn("Scenario tags differ", output)

    def test_unrelated_wording_is_rejected(self):
        code, output = self.altered(
            architecture, "patterns/accordion/guide.md",
            lambda text: text + "\nUnapproved wording.\n")
        self.assertNotEqual(code, 0)
        self.assertIn("Source wording differs", output)

    def test_approved_media_wording_still_guarded(self):
        code, output = self.altered(
            architecture, "patterns/video-controls/guide.md",
            lambda text: text + "\nUnapproved media wording.\n")
        self.assertNotEqual(code, 0)
        self.assertIn("Source wording differs: Video Controls.md", output)

    def test_approved_new_media_scenario_still_guarded(self):
        code, output = self.altered(
            architecture, "patterns/video-controls/build.md",
            lambda text: text.replace("@VIDEO-CONTROLS-30", "@UNEXPECTED-30", 1))
        self.assertNotEqual(code, 0)
        self.assertIn("Scenario tags differ: build-patterns/Video Controls.md", output)

    def test_approved_media_link_still_guarded(self):
        code, output = self.altered(
            links, "patterns/video-controls/guide.md",
            lambda text: text.replace("Accessible_Web_Video_Player_Controls.md",
                                      "unapproved-destination.md", 1))
        self.assertNotEqual(code, 0)
        self.assertIn("Video Controls.md link", output)

    def test_approved_media_path_cannot_move(self):
        from approved_revisions import approved_source
        with self.assertRaisesRegex(ValueError, "path mismatch"):
            approved_source("Video Controls.md", "patterns/accordion/guide.md")

    def test_approved_progress_wording_still_guarded(self):
        code, output = self.altered(
            architecture, "patterns/progress-indicators/guide.md",
            lambda text: text + "\nUnapproved loading wording.\n")
        self.assertNotEqual(code, 0)
        self.assertIn("Source wording differs: Progress Indicators.md", output)

    def test_approved_new_progress_scenario_still_guarded(self):
        code, output = self.altered(
            architecture, "patterns/progress-indicators/build.md",
            lambda text: text.replace("@PROGRESS-09", "@UNEXPECTED-09", 1))
        self.assertNotEqual(code, 0)
        self.assertIn("Scenario tags differ: build-patterns/Progress Indicators.md", output)

    def test_approved_progress_link_still_guarded(self):
        code, output = self.altered(
            links, "patterns/progress-indicators/guide.md",
            lambda text: text.replace("https://www.w3.org/TR/wai-aria-1.2/#aria-busy",
                                      "https://example.invalid/unapproved", 1))
        self.assertNotEqual(code, 0)
        self.assertIn("Progress Indicators.md link", output)

    def test_approved_visibility_wording_still_guarded(self):
        code, output = self.altered(
            architecture, "practices/visually-hidden-content.md",
            lambda text: text + "\nUnapproved visibility wording.\n")
        self.assertNotEqual(code, 0)
        self.assertIn("Source wording differs: Visually Hidden Content.md", output)

    def test_approved_information_panel_wording_still_guarded(self):
        code, output = self.altered(
            architecture, "patterns/information-panels/guide.md",
            lambda text: text + "\nUnapproved panel wording.\n")
        self.assertNotEqual(code, 0)
        self.assertIn("Source wording differs: Information Panels.md", output)

    def test_approved_new_information_panel_scenario_still_guarded(self):
        code, output = self.altered(
            architecture, "patterns/information-panels/build.md",
            lambda text: text.replace("@INFORMATION-PANELS-12", "@UNEXPECTED-12", 1))
        self.assertNotEqual(code, 0)
        self.assertIn("Scenario tags differ: build-patterns/Information Panels.md", output)

    def test_approved_new_dialog_scenario_still_guarded(self):
        code, output = self.altered(
            architecture, "patterns/modal-dialogs/build.md",
            lambda text: text.replace("@MODAL-DIALOGS-13", "@UNEXPECTED-13", 1))
        self.assertNotEqual(code, 0)
        self.assertIn("Scenario tags differ: build-patterns/Modal Dialogs.md", output)

    def test_approved_information_panel_link_still_guarded(self):
        code, output = self.altered(
            links, "patterns/information-panels/guide.md",
            lambda text: text.replace("../expandable-content-previews/guide.md",
                                      "../accordion/guide.md", 1))
        self.assertNotEqual(code, 0)
        self.assertIn("Information Panels.md link", output)

    def test_approved_service_status_wording_still_guarded(self):
        code, output = self.altered(
            architecture, "patterns/notifications-and-status-messages/guide.md",
            lambda text: text + "\nUnapproved status wording.\n")
        self.assertNotEqual(code, 0)
        self.assertIn("Source wording differs: Notifications and Status Messages.md", output)

    def test_approved_new_service_status_scenario_still_guarded(self):
        code, output = self.altered(
            architecture, "patterns/notifications-and-status-messages/build.md",
            lambda text: text.replace("@NOTIFICATIONS-AND-STATUS-MESSAGES-19", "@UNEXPECTED-19", 1))
        self.assertNotEqual(code, 0)
        self.assertIn("Scenario tags differ: build-patterns/Notifications and Status Messages.md", output)

    def test_approved_service_status_link_still_guarded(self):
        code, output = self.altered(
            links, "patterns/notifications-and-status-messages/guide.md",
            lambda text: text.replace("../../journeys/baskets-and-checkout/guide.md#confirm-or-recover",
                                      "https://example.invalid/unapproved", 1))
        self.assertNotEqual(code, 0)
        self.assertIn("Notifications and Status Messages.md link", output)

    def test_approved_specialised_form_wording_still_guarded(self):
        code, output = self.altered(
            architecture, "practices/html-form-elements.md",
            lambda text: text + "\nUnapproved specialised field wording.\n")
        self.assertNotEqual(code, 0)
        self.assertIn("Source wording differs: HTML Form Elements.md", output)

    def test_approved_character_count_wording_still_guarded(self):
        code, output = self.altered(
            architecture, "practices/forms.md",
            lambda text: text + "\nUnapproved character count wording.\n")
        self.assertNotEqual(code, 0)
        self.assertIn("Source wording differs: Forms.md", output)

    def test_approved_new_form_recovery_scenario_still_guarded(self):
        code, output = self.altered(
            architecture, "journeys/form-error-recovery/build.md",
            lambda text: text.replace("@FORM-RECOVERY-14", "@UNEXPECTED-14", 1))
        self.assertNotEqual(code, 0)
        self.assertIn("Scenario tags differ: build-patterns/Form Error Recovery.md", output)

    def test_approved_specialised_form_link_still_guarded(self):
        code, output = self.altered(
            links, "practices/html-form-elements.md",
            lambda text: text.replace("https://design-system.service.gov.uk/patterns/national-insurance-numbers/",
                                      "https://example.invalid/unapproved", 1))
        self.assertNotEqual(code, 0)
        self.assertIn("HTML Form Elements.md link", output)

    def test_approved_time_wording_still_guarded(self):
        code, output = self.altered(
            architecture, "patterns/calendars-and-date-pickers/guide.md",
            lambda text: text + "\nUnapproved time wording.\n")
        self.assertNotEqual(code, 0)
        self.assertIn("Source wording differs: Calendars and Date Pickers.md", output)

    def test_approved_new_date_time_scenario_still_guarded(self):
        code, output = self.altered(
            architecture, "patterns/calendars-and-date-pickers/build.md",
            lambda text: text.replace("@CALENDARS-AND-DATE-PICKERS-10", "@UNEXPECTED-10", 1))
        self.assertNotEqual(code, 0)
        self.assertIn("Scenario tags differ: build-patterns/Calendars and Date Pickers.md", output)

    def test_approved_new_attachment_recovery_scenario_still_guarded(self):
        code, output = self.altered(
            architecture, "journeys/form-error-recovery/build.md",
            lambda text: text.replace("@FORM-RECOVERY-20", "@UNEXPECTED-20", 1))
        self.assertNotEqual(code, 0)
        self.assertIn("Scenario tags differ: build-patterns/Form Error Recovery.md", output)

    def test_approved_selection_link_still_guarded(self):
        code, output = self.altered(
            links, "practices/html-form-elements.md",
            lambda text: text.replace("https://www.w3.org/WAI/ARIA/apg/patterns/listbox/",
                                      "https://example.invalid/unapproved", 1))
        self.assertNotEqual(code, 0)
        self.assertIn("HTML Form Elements.md link", output)

    def test_approved_command_wording_still_guarded(self):
        code, output = self.altered(
            architecture, "patterns/call-to-action/guide.md",
            lambda text: text + "\nUnapproved command wording.\n")
        self.assertNotEqual(code, 0)
        self.assertIn("Source wording differs: Call to Action.md", output)

    def test_approved_new_command_scenario_still_guarded(self):
        code, output = self.altered(
            architecture, "patterns/call-to-action/build.md",
            lambda text: text.replace("@CALL-TO-ACTION-12", "@UNEXPECTED-12", 1))
        self.assertNotEqual(code, 0)
        self.assertIn("Scenario tags differ: build-patterns/Call to Action.md", output)

    def test_approved_new_palette_scenario_still_guarded(self):
        code, output = self.altered(
            architecture, "patterns/search/build.md",
            lambda text: text.replace("@SEARCH-14", "@UNEXPECTED-14", 1))
        self.assertNotEqual(code, 0)
        self.assertIn("Scenario tags differ: build-patterns/Search.md", output)

    def test_approved_shortcut_link_still_guarded(self):
        code, output = self.altered(
            links, "practices/keyboard-navigation.md",
            lambda text: text.replace("https://www.w3.org/TR/wai-aria-1.2/#aria-keyshortcuts",
                                      "https://example.invalid/unapproved", 1))
        self.assertNotEqual(code, 0)
        self.assertIn("Keyboard Navigation.md link", output)

    def test_already_approved_migration_duplicate_is_rejected(self):
        code, output = self.altered(
            links, "journeys/baskets-and-checkout/guide.md",
            lambda text: text + "\n[Duplicate](https://github.com/Double-FW/Design_Thinking/blob/main/applications/customer-and-commercial-experience/whole-relationship.md)\n")
        self.assertNotEqual(code, 0)
        self.assertIn("Expected exactly one documented migration", output)

    def test_unapproved_external_link_is_rejected(self):
        code, output = self.altered(
            links, "journeys/baskets-and-checkout/guide.md",
            lambda text: text.replace(
                "whole-relationship.md", "unapproved-destination.md", 1))
        self.assertNotEqual(code, 0)
        self.assertIn("Expected exactly one documented migration", output)

    def test_missing_canonical_source_is_rejected(self):
        original = Path.read_text
        target = ROOT / "patterns/accordion/guide.md"

        def read(path, *args, **kwargs):
            if path == target:
                raise FileNotFoundError(path)
            return original(path, *args, **kwargs)

        with patch.object(Path, "read_text", read):
            code, output = self.invoke(architecture)
        self.assertNotEqual(code, 0)
        self.assertIn("Missing mapped source Accordion.md", output)


if __name__ == "__main__":
    unittest.main()
