"""Exact, reviewable updates to the historical migration calibration baseline.

The original baseline and compatibility stubs remain pinned. Each intentional
content revision names its original path, current path, immutable commit and
added scenario IDs; only that exact source may replace the comparison target.
"""
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
MEDIA_REVISION = "0857df7140a72b90127471abc49e1731ebbd5ce3"
PROGRESS_REVISION = "485846e421027abcef0c6cd53e5546017d261d16"
APPROVED_REVISIONS = {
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
