"""Exact, reviewable updates to the historical migration calibration baseline.

The original baseline and compatibility stubs remain pinned. Each intentional
content revision names its original path, current path, immutable commit and
added scenario IDs; only that exact source may replace the comparison target.
"""
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
# PR #150 was merged without retaining the source commit as an ancestor.
# Both media blobs were verified identical at the merged main revision.
MEDIA_REVISION = "6a7794daa4b42d6af76b14af373eadeeef5ed221"
# PR #151 was squash-merged; its three approved blobs were verified identical on main.
PROGRESS_REVISION = "7a16053fdd4d43ce2514740bd62df79f6279b1f7"
# PR #152 was squash-merged; all four approved blobs were verified identical on main.
CONTEXT_REVISION = "0e02f95bf12b6d1e9f3ca4fd9ff5563d265bad2c"
# PR #153 was squash-merged; both approved blobs were verified identical on main.
STATUS_REVISION = "63bc1f014f57f6b6f8c3242be68f7c93a7d4b186"
# Batch 6 supersedes the four batch 5 form source files (verified identical on merged main).
# PR #155 was squash-merged; all six approved form/date blobs were verified identical on main.
FORM_REVISION = "b668884715aca1f82d4d2b1c9947f058c65b5abe"
DATE_REVISION = "b668884715aca1f82d4d2b1c9947f058c65b5abe"
# PR #156 was squash-merged; all five approved blobs were verified identical on main.
COMMAND_REVISION = "67301e672a8789417aa5c73e297f3237af42599f"
# PR #157 was squash-merged; all three approved blobs were verified identical on main.
NAV_REVISION = "f196cb3d8bf48c45172c530ca4619c236e65c74c"
# PR #158 was squash-merged; all ten approved blobs were verified identical on main.
SERVICE_REVISION = "82232ac1336ef9041b57f0fb5d67e17f4d6f87ec"
# PR #159 was squash-merged; all nine approved source blobs match merged main.
EDIT_REVISION = "6bbcad2df0dd7a19a308105191813f6ceb3e4eed"
# PR #160 was squash-merged; all seven approved source blobs match merged main.
COLLECTION_REVISION = "50c09dfe81f6485dac80baadd6973645778152a7"
# PR #161 was squash-merged; all nine approved source blobs match merged main.
IDENTITY_REVISION = "08c39a37be65edd1f32bd045a17aff1c4db256d2"
# PR #162 was squash-merged; all twelve approved source blobs match merged main.
LAYOUT_REVISION = "cc1ee066f8696077a9f55b8ecdf6c918728c43df"
# PR #163 was squash-merged; all thirteen approved source blobs match merged main.
VALUE_REVISION = "de6d40d6f2a0af81c54376c3b6c6a814ba242b43"
# PR #164 was squash-merged; all eight approved source blobs match merged main.
SPECIALIST_REVISION = "ab89ae8d394ad5bb775a813e87e2e2eb8172275a"
# PR #165 was squash-merged; the approved Tabs build blob matches the merged main tree.
ASSURANCE_REVISION = "cc771567e8b1cc8189940b5e42b3152588487e9c"
APPROVED_REVISIONS = {
    "build-patterns/Tabs.md": {
        "path": "patterns/tabs/build.md",
        "revision": ASSURANCE_REVISION,
        "added_scenarios": [],
        "reason": "Phase 3 batch 16: explicit verification row for existing TABS-HISTORY-11; no scenario additions or wording changes.",
    },
    "Baskets and Checkout.md": {
        "path": "journeys/baskets-and-checkout/guide.md",
        "revision": SPECIALIST_REVISION,
        "added_scenarios": [],
        "reason": "Phase 3 batch 15: specialist interactions and experiences guidance and verification.",
    },
    "build-patterns/Baskets and Checkout.md": {
        "path": "journeys/baskets-and-checkout/build.md",
        "revision": SPECIALIST_REVISION,
        "added_scenarios": ["BASKETS-AND-CHECKOUT-09", "BASKETS-AND-CHECKOUT-10"],
        "reason": "Phase 3 batch 15: specialist interactions and experiences guidance and verification.",
    },
    "Share Tools.md": {
        "path": "patterns/share-tools/guide.md",
        "revision": SPECIALIST_REVISION,
        "added_scenarios": [],
        "reason": "Phase 3 batch 15: specialist interactions and experiences guidance and verification.",
    },
    "build-patterns/Share Tools.md": {
        "path": "patterns/share-tools/build.md",
        "revision": SPECIALIST_REVISION,
        "added_scenarios": ["SHARE-TOOLS-09", "SHARE-TOOLS-10"],
        "reason": "Phase 3 batch 15: specialist interactions and experiences guidance and verification.",
    },
    "Badge.md": {
        "path": "patterns/badge/guide.md",
        "revision": VALUE_REVISION,
        "added_scenarios": [],
        "reason": "Phase 3 batch 14: values, metadata and presentation guidance and verification.",
    },
    "build-patterns/Badge.md": {
        "path": "patterns/badge/build.md",
        "revision": VALUE_REVISION,
        "added_scenarios": ["BADGE-15", "BADGE-16", "BADGE-17"],
        "reason": "Phase 3 batch 14: values, metadata and presentation guidance and verification.",
    },
    "Carousels and Sliders.md": {
        "path": "patterns/carousels-and-sliders/guide.md",
        "revision": VALUE_REVISION,
        "added_scenarios": [],
        "reason": "Phase 3 batch 14: values, metadata and presentation guidance and verification.",
    },
    "build-patterns/Carousels and Sliders.md": {
        "path": "patterns/carousels-and-sliders/build.md",
        "revision": VALUE_REVISION,
        "added_scenarios": ["CAROUSELS-AND-SLIDERS-13"],
        "reason": "Phase 3 batch 14: values, metadata and presentation guidance and verification.",
    },
    "Metadata Strips.md": {
        "path": "patterns/metadata-strips/guide.md",
        "revision": VALUE_REVISION,
        "added_scenarios": [],
        "reason": "Phase 3 batch 14: values, metadata and presentation guidance and verification.",
    },
    "build-patterns/Metadata Strips.md": {
        "path": "patterns/metadata-strips/build.md",
        "revision": VALUE_REVISION,
        "added_scenarios": ["METADATA-STRIPS-05"],
        "reason": "Phase 3 batch 14: values, metadata and presentation guidance and verification.",
    },
    "Colour, Contrast and Meaning.md": {
        "path": "practices/colour-contrast-and-meaning.md",
        "revision": VALUE_REVISION,
        "added_scenarios": [],
        "reason": "Phase 3 batch 14: values, metadata and presentation guidance and verification.",
    },
    "Functional Alternative Text.md": {
        "path": "practices/functional-alternative-text.md",
        "revision": VALUE_REVISION,
        "added_scenarios": [],
        "reason": "Phase 3 batch 14: values, metadata and presentation guidance and verification.",
    },
    "Layout.md": {
        "path": "practices/layout.md",
        "revision": LAYOUT_REVISION,
        "added_scenarios": [],
        "reason": "Phase 3 batch 13: layout, embedding and content presentation guidance and checks.",
    },
    "Dynamic Content.md": {
        "path": "practices/dynamic-content.md",
        "revision": LAYOUT_REVISION,
        "added_scenarios": [],
        "reason": "Phase 3 batch 13: layout, embedding and content presentation guidance and checks.",
    },
    "Typography.md": {
        "path": "practices/typography.md",
        "revision": LAYOUT_REVISION,
        "added_scenarios": [],
        "reason": "Phase 3 batch 13: layout, embedding and content presentation guidance and checks.",
    },
    "Making Important Information Stand Out.md": {
        "path": "practices/making-important-information-stand-out.md",
        "revision": LAYOUT_REVISION,
        "added_scenarios": [],
        "reason": "Phase 3 batch 13: layout, embedding and content presentation guidance and checks.",
    },
    "Drawer.md": {
        "path": "patterns/drawer/guide.md",
        "revision": LAYOUT_REVISION,
        "added_scenarios": [],
        "reason": "Phase 3 batch 13: layout, embedding and content presentation guidance and checks.",
    },
    "build-patterns/Drawer.md": {
        "path": "patterns/drawer/build.md",
        "revision": LAYOUT_REVISION,
        "added_scenarios": ["DRAWER-10", "DRAWER-11", "DRAWER-12"],
        "reason": "Phase 3 batch 13: layout, embedding and content presentation guidance and checks.",
    },
    "Charts, Graphs and Maps.md": {
        "path": "patterns/charts-graphs-and-maps/guide.md",
        "revision": SPECIALIST_REVISION,
        "added_scenarios": [],
        "reason": "Phase 3 batch 15: specialist interactions and experiences; retains previous approved wording and scenario additions.",
    },
    "build-patterns/Charts, Graphs and Maps.md": {
        "path": "patterns/charts-graphs-and-maps/build.md",
        "revision": SPECIALIST_REVISION,
        "added_scenarios": ["CGM-08", "CGM-09", "CGM-10"],
        "reason": "Phase 3 batch 15: specialist interactions and experiences; retains previous approved wording and scenario additions.",
    },
    "Authentication.md": {
        "path": "journeys/authentication/guide.md",
        "revision": IDENTITY_REVISION,
        "added_scenarios": [],
        "reason": "Phase 3 batch 12: identity, permissions and user control; Authentication retains title-based IDs.",
    },
    "build-patterns/Authentication.md": {
        "path": "journeys/authentication/build.md",
        "revision": IDENTITY_REVISION,
        "added_scenarios": [],
        "reason": "Phase 3 batch 12: identity, permissions and user control; Authentication retains title-based IDs.",
    },
    "Refusal, Cancellation and Exit.md": {
        "path": "journeys/refusal-cancellation-and-exit/guide.md",
        "revision": IDENTITY_REVISION,
        "added_scenarios": [],
        "reason": "Phase 3 batch 12: identity, permissions and user control; Authentication retains title-based IDs.",
    },
    "build-patterns/Refusal, Cancellation and Exit.md": {
        "path": "journeys/refusal-cancellation-and-exit/build.md",
        "revision": IDENTITY_REVISION,
        "added_scenarios": ["REFUSAL-CANCELLATION-AND-EXIT-04", "REFUSAL-CANCELLATION-AND-EXIT-05", "REFUSAL-CANCELLATION-AND-EXIT-06", "REFUSAL-CANCELLATION-AND-EXIT-07"],
        "reason": "Phase 3 batch 12: identity, permissions and user control; Authentication retains title-based IDs.",
    },
    "Chatbots.md": {
        "path": "patterns/chatbots/guide.md",
        "revision": SPECIALIST_REVISION,
        "added_scenarios": [],
        "reason": "Phase 3 batch 15: specialist interactions and experiences; retains previous approved wording and scenario additions.",
    },
    "build-patterns/Chatbots.md": {
        "path": "patterns/chatbots/build.md",
        "revision": SPECIALIST_REVISION,
        "added_scenarios": ["CHATBOTS-12", "CHATBOTS-13"],
        "reason": "Phase 3 batch 15: specialist interactions and experiences; retains previous approved wording and scenario additions.",
    },
    "Informed Choice and Preferences.md": {
        "path": "practices/informed-choice-and-preferences.md",
        "revision": IDENTITY_REVISION,
        "added_scenarios": [],
        "reason": "Phase 3 batch 12: identity, permissions and user control; Authentication retains title-based IDs.",
    },
    "Data Tables.md": {
        "path": "patterns/data-tables/guide.md",
        "revision": COLLECTION_REVISION,
        "added_scenarios": [],
        "reason": "Phase 3 batch 11: collection and workspace contracts and acceptance checks.",
    },
    "build-patterns/Data Tables.md": {
        "path": "patterns/data-tables/build.md",
        "revision": COLLECTION_REVISION,
        "added_scenarios": ["DATA-TABLES-18", "DATA-TABLES-19", "DATA-TABLES-20", "DATA-TABLES-21", "DATA-TABLES-22", "DATA-TABLES-23"],
        "reason": "Phase 3 batch 11: collection and workspace contracts and acceptance checks.",
    },
    "Comments.md": {
        "path": "patterns/comments/guide.md",
        "revision": COLLECTION_REVISION,
        "added_scenarios": [],
        "reason": "Phase 3 batch 11: collection and workspace contracts and acceptance checks.",
    },
    "build-patterns/Comments.md": {
        "path": "patterns/comments/build.md",
        "revision": COLLECTION_REVISION,
        "added_scenarios": ["COMMENTS-16"],
        "reason": "Phase 3 batch 11: collection and workspace contracts and acceptance checks.",
    },
    "build-patterns/Drag and Drop.md": {
        "path": "patterns/drag-and-drop/build.md",
        "revision": COLLECTION_REVISION,
        "added_scenarios": ["DRAG-AND-DROP-08", "DRAG-AND-DROP-09"],
        "reason": "Phase 3 batch 11: collection/workspace guidance and verification; retains prior approved changes.",
    },
    "Drag and Drop.md": {
        "path": "patterns/drag-and-drop/guide.md",
        "revision": COLLECTION_REVISION,
        "added_scenarios": [],
        "reason": "Phase 3 batch 11: collection/workspace guidance and verification; retains prior approved changes.",
    },
    "build-patterns/Combobox.md": {
        "path": "patterns/combobox/build.md",
        "revision": EDIT_REVISION,
        "added_scenarios": ["COMBOBOX-07", "COMBOBOX-08"],
        "reason": "Phase 3 batch 10: two token and caret insertion checks.",
    },
    "Combobox.md": {
        "path": "patterns/combobox/guide.md",
        "revision": EDIT_REVISION,
        "added_scenarios": [],
        "reason": "Phase 3 batch 10: token fields and caret-triggered suggestions.",
    },
    "build-patterns/Showing What Changed Before Confirmation.md": {
        "path": "journeys/showing-what-changed-before-confirmation/build.md",
        "revision": SERVICE_REVISION,
        "added_scenarios": ["SHOWING-WHAT-CHANGED-BEFORE-CONFIRMATION-06", "SHOWING-WHAT-CHANGED-BEFORE-CONFIRMATION-07"],
        "reason": "Phase 3 batch 9: two review and commitment checks.",
    },
    "Showing What Changed Before Confirmation.md": {
        "path": "journeys/showing-what-changed-before-confirmation/guide.md",
        "revision": SERVICE_REVISION,
        "added_scenarios": [],
        "reason": "Phase 3 batch 9: check answers and review before delegated action.",
    },
    "build-patterns/Support, Escalation and Handoffs.md": {
        "path": "journeys/support-escalation-and-handoffs/build.md",
        "revision": IDENTITY_REVISION,
        "added_scenarios": ["SUPPORT-ESCALATION-AND-HANDOFFS-04", "SUPPORT-ESCALATION-AND-HANDOFFS-05"],
        "reason": "Phase 3 batch 12: bounded delegation; retains previous care signposting changes.",
    },
    "Support, Escalation and Handoffs.md": {
        "path": "journeys/support-escalation-and-handoffs/guide.md",
        "revision": IDENTITY_REVISION,
        "added_scenarios": [],
        "reason": "Phase 3 batch 12: bounded delegation; retains previous care signposting changes.",
    },
    "build-patterns/Saving and Resuming a Task.md": {
        "path": "journeys/saving-and-resuming-a-task/build.md",
        "revision": EDIT_REVISION,
        "added_scenarios": ["SAVING-AND-RESUMING-A-TASK-08", "SAVING-AND-RESUMING-A-TASK-09", "SAVING-AND-RESUMING-A-TASK-10", "SAVING-AND-RESUMING-A-TASK-11", "SAVING-AND-RESUMING-A-TASK-12", "SAVING-AND-RESUMING-A-TASK-13"],
        "reason": "Phase 3 batches 9–10: service progression, undo/redo and save changes checks.",
    },
    "Saving and Resuming a Task.md": {
        "path": "journeys/saving-and-resuming-a-task/guide.md",
        "revision": EDIT_REVISION,
        "added_scenarios": [],
        "reason": "Phase 3 batches 9–10: eligibility, service entry, task progression, undo/redo and save changes.",
    },
    "Global Navigation.md": {
        "path": "patterns/global-navigation/guide.md",
        "revision": NAV_REVISION,
        "added_scenarios": [],
        "reason": "Phase 3 batch 8: language, app launcher, sign-language discovery, index and hub guidance.",
    },
    "build-patterns/Global Navigation.md": {
        "path": "patterns/global-navigation/build.md",
        "revision": NAV_REVISION,
        "added_scenarios": [
            "GLOBAL-NAVIGATION-13", "GLOBAL-NAVIGATION-14", "GLOBAL-NAVIGATION-15", "GLOBAL-NAVIGATION-16",
            "GLOBAL-NAVIGATION-17", "GLOBAL-NAVIGATION-18", "GLOBAL-NAVIGATION-19", "GLOBAL-NAVIGATION-20",
        ],
        "reason": "Phase 3 batch 8: eight navigation and page composition verification scenarios.",
    },
    "Page_Structure.md": {
        "path": "practices/page-structure.md",
        "revision": COLLECTION_REVISION,
        "added_scenarios": [],
        "reason": "Phase 3 batch 11: collection/workspace guidance and verification; retains prior approved changes.",
    },
    "Call to Action.md": {
        "path": "patterns/call-to-action/guide.md",
        "revision": COMMAND_REVISION,
        "added_scenarios": [],
        "reason": "Phase 3 batch 7: grouped actions, split buttons, command menus, toolbar, overflow and launchers.",
    },
    "build-patterns/Call to Action.md": {
        "path": "patterns/call-to-action/build.md",
        "revision": COMMAND_REVISION,
        "added_scenarios": [
            "CALL-TO-ACTION-06", "CALL-TO-ACTION-07", "CALL-TO-ACTION-08",
            "CALL-TO-ACTION-09", "CALL-TO-ACTION-10", "CALL-TO-ACTION-11", "CALL-TO-ACTION-12",
        ],
        "reason": "Phase 3 batch 7: seven action and shortcut checks.",
    },
    "Search.md": {
        "path": "patterns/search/guide.md",
        "revision": SERVICE_REVISION,
        "added_scenarios": [],
        "reason": "Phase 3 batches 7 and 9: command palette, deliberate command execution and independent touch suggestion navigation.",
    },
    "build-patterns/Search.md": {
        "path": "patterns/search/build.md",
        "revision": SERVICE_REVISION,
        "added_scenarios": ["SEARCH-13", "SEARCH-14"],
        "reason": "Phase 3 batches 7 and 9: command palette checks and explicit no duplicate search submission on touch suggestion.",
    },
    "Keyboard Navigation.md": {
        "path": "practices/keyboard-navigation.md",
        "revision": COMMAND_REVISION,
        "added_scenarios": [],
        "reason": "Phase 3 batch 7: optional and discoverable shortcut hints.",
    },
    "Calendars and Date Pickers.md": {
        "path": "patterns/calendars-and-date-pickers/guide.md",
        "revision": DATE_REVISION,
        "added_scenarios": [],
        "reason": "Phase 3 batch 6: time entry, combined date/time, availability and time zone.",
    },
    "build-patterns/Calendars and Date Pickers.md": {
        "path": "patterns/calendars-and-date-pickers/build.md",
        "revision": DATE_REVISION,
        "added_scenarios": ["CALENDARS-AND-DATE-PICKERS-09", "CALENDARS-AND-DATE-PICKERS-10"],
        "reason": "Phase 3 batch 6: two time and combined date/time checks.",
    },
    "HTML Form Elements.md": {
        "path": "practices/html-form-elements.md",
        "revision": VALUE_REVISION,
        "added_scenarios": [],
        "reason": "Phase 3 batch 14: values, metadata and presentation; retains previous approved wording and scenario additions.",
    },
    "Forms.md": {
        "path": "practices/forms.md",
        "revision": EDIT_REVISION,
        "added_scenarios": [],
        "reason": "Phase 3 batches 5–6 and 10: character and word limits, file management and structured editing.",
    },
    "Form Error Recovery.md": {
        "path": "journeys/form-error-recovery/guide.md",
        "revision": VALUE_REVISION,
        "added_scenarios": [],
        "reason": "Phase 3 batch 14: values, metadata and presentation; retains previous approved wording and scenario additions.",
    },
    "build-patterns/Form Error Recovery.md": {
        "path": "journeys/form-error-recovery/build.md",
        "revision": VALUE_REVISION,
        "added_scenarios": ["FORM-RECOVERY-06", "FORM-RECOVERY-07", "FORM-RECOVERY-08", "FORM-RECOVERY-09", "FORM-RECOVERY-10", "FORM-RECOVERY-11", "FORM-RECOVERY-12", "FORM-RECOVERY-13", "FORM-RECOVERY-14", "FORM-RECOVERY-15", "FORM-RECOVERY-16", "FORM-RECOVERY-17", "FORM-RECOVERY-18", "FORM-RECOVERY-19", "FORM-RECOVERY-20", "FORM-RECOVERY-21", "FORM-RECOVERY-22", "FORM-RECOVERY-23", "FORM-RECOVERY-24", "FORM-RECOVERY-25"],
        "reason": "Phase 3 batch 14: values, metadata and presentation; retains previous approved wording and scenario additions.",
    },
    "Notifications and Status Messages.md": {
        "path": "patterns/notifications-and-status-messages/guide.md",
        "revision": LAYOUT_REVISION,
        "added_scenarios": [],
        "reason": "Phase 3 batch 13: layout/content variant and acceptance checks; preserves previously approved guidance and scenarios.",
    },
    "build-patterns/Notifications and Status Messages.md": {
        "path": "patterns/notifications-and-status-messages/build.md",
        "revision": LAYOUT_REVISION,
        "added_scenarios": [
            "NOTIFICATIONS-AND-STATUS-MESSAGES-13", "NOTIFICATIONS-AND-STATUS-MESSAGES-14",
            "NOTIFICATIONS-AND-STATUS-MESSAGES-15", "NOTIFICATIONS-AND-STATUS-MESSAGES-16",
            "NOTIFICATIONS-AND-STATUS-MESSAGES-17", "NOTIFICATIONS-AND-STATUS-MESSAGES-18",
            "NOTIFICATIONS-AND-STATUS-MESSAGES-19", "NOTIFICATIONS-AND-STATUS-MESSAGES-20",
        ],
        "reason": "Phase 3 batch 13: layout/content variant and acceptance checks; preserves previously approved guidance and scenarios.",
    },
    "Information Panels.md": {
        "path": "patterns/information-panels/guide.md",
        "revision": LAYOUT_REVISION,
        "added_scenarios": [],
        "reason": "Phase 3 batch 13: layout/content variant and acceptance checks; preserves previously approved guidance and scenarios.",
    },
    "build-patterns/Information Panels.md": {
        "path": "patterns/information-panels/build.md",
        "revision": LAYOUT_REVISION,
        "added_scenarios": [
            "INFORMATION-PANELS-08", "INFORMATION-PANELS-09",
            "INFORMATION-PANELS-10", "INFORMATION-PANELS-11", "INFORMATION-PANELS-12", "INFORMATION-PANELS-13", "INFORMATION-PANELS-14", "INFORMATION-PANELS-15",
        ],
        "reason": "Phase 3 batch 13: layout/content variant and acceptance checks; preserves previously approved guidance and scenarios.",
    },
    "Modal Dialogs.md": {
        "path": "patterns/modal-dialogs/guide.md",
        "revision": CONTEXT_REVISION,
        "added_scenarios": [],
        "reason": "Phase 3 batch 3: explicitly non-modal dialog contract.",
    },
    "build-patterns/Modal Dialogs.md": {
        "path": "patterns/modal-dialogs/build.md",
        "revision": CONTEXT_REVISION,
        "added_scenarios": ["MODAL-DIALOGS-12", "MODAL-DIALOGS-13"],
        "reason": "Phase 3 batch 3: two planned non-modal-dialog checks.",
    },
    "Visually Hidden Content.md": {
        "path": "practices/visually-hidden-content.md",
        "revision": PROGRESS_REVISION,
        "added_scenarios": [],
        "reason": "Phase 3 batch 2: distinguish decorative skeletons from meaningful visually hidden content.",
    },
    "Progress Indicators.md": {
        "path": "patterns/progress-indicators/guide.md",
        "revision": VALUE_REVISION,
        "added_scenarios": [],
        "reason": "Phase 3 batch 14: values, metadata and presentation; retains previous approved wording and scenario additions.",
    },
    "build-patterns/Progress Indicators.md": {
        "path": "patterns/progress-indicators/build.md",
        "revision": VALUE_REVISION,
        "added_scenarios": ["PROGRESS-06", "PROGRESS-07", "PROGRESS-08", "PROGRESS-09", "PROGRESS-10", "PROGRESS-11"],
        "reason": "Phase 3 batch 14: values, metadata and presentation; retains previous approved wording and scenario additions.",
    },
    "Video Controls.md": {
        "path": "patterns/video-controls/guide.md",
        "revision": MEDIA_REVISION,
        "added_scenarios": [],
        "reason": "PR #150: shared audio/video guidance and applicable access services.",
    },
    "build-patterns/Video Controls.md": {
        "path": "patterns/video-controls/build.md",
        "revision": MEDIA_REVISION,
        "added_scenarios": [
            "VIDEO-CONTROLS-27", "VIDEO-CONTROLS-28",
            "VIDEO-CONTROLS-29", "VIDEO-CONTROLS-30",
        ],
        "reason": "PR #150: four audio and access-service verification scenarios.",
    },
}


def approved_source(old, new):
    """Read the reviewed content from an ancestral commit, not the worktree."""
    change = APPROVED_REVISIONS.get(old)
    if change is None:
        return None
    if new != change["path"]:
        raise ValueError(f"Approved revision path mismatch: {old}")
    revision = change["revision"]
    subprocess.run(
        ["git", "-C", str(ROOT), "merge-base", "--is-ancestor", revision, "HEAD"],
        check=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE,
    )
    return subprocess.check_output(
        ["git", "-C", str(ROOT), "show", f"{revision}:{new}"],
        stderr=subprocess.PIPE, text=True,
    )
