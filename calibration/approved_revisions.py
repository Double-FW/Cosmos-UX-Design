"""Exact, reviewable updates to the historical migration calibration baseline.

The original baseline and compatibility stubs remain pinned. Each intentional
content revision names its original path, current path, immutable commit and
added scenario IDs; only that exact source may replace the comparison target.
"""
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
MEDIA_REVISION = "0857df7140a72b90127471abc49e1731ebbd5ce3"
APPROVED_REVISIONS = {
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
