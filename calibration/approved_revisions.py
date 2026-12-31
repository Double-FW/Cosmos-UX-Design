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
CONTEXT_REVISION = "6e9098c7a36dc90ee1cdd3ec1d2887a8b49d2b3a"
APPROVED_REVISIONS = {
    "Information Panels.md": {
        "path": "patterns/information-panels/guide.md",
        "revision": CONTEXT_REVISION,
        "added_scenarios": [],
        "reason": "Phase 3 batch 3: explicit contextual-information choices, hover cards, toggletips and feature tours.",
    },
    "build-patterns/Information Panels.md": {
        "path": "patterns/information-panels/build.md",
        "revision": CONTEXT_REVISION,
        "added_scenarios": [
            "INFORMATION-PANELS-08", "INFORMATION-PANELS-09",
            "INFORMATION-PANELS-10", "INFORMATION-PANELS-11", "INFORMATION-PANELS-12",
        ],
        "reason": "Phase 3 batch 3: five planned contextual-information checks.",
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
        "revision": PROGRESS_REVISION,
        "added_scenarios": [],
        "reason": "Phase 3 batch 2: shared progress, loading and skeleton guidance.",
    },
    "build-patterns/Progress Indicators.md": {
        "path": "patterns/progress-indicators/build.md",
        "revision": PROGRESS_REVISION,
        "added_scenarios": ["PROGRESS-06", "PROGRESS-07", "PROGRESS-08", "PROGRESS-09"],
        "reason": "Phase 3 batch 2: four loading and recovery verification scenarios.",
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
