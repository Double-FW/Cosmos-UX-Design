"""Guard exact exclusions for generated, non-authoritative navigation views."""
import sys
import unittest
from pathlib import Path
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import build_reference as b

TAXONOMY = "Public_Pattern_Register/Public_Pattern_Taxonomy.md"
NEIGHBOUR = "Public_Pattern_Register/Unreviewed_Guidance.md"
SIMILAR = TAXONOMY + ".md"


class GeneratedNavigationSelection(unittest.TestCase):
    def test_generated_view_excluded_exactly(self):
        paths = [TAXONOMY, NEIGHBOUR, SIMILAR, "patterns/accordion/guide.md"]
        with patch.object(b, "git", return_value=("\0".join(paths) + "\0").encode()):
            candidates = b.candidates("HEAD")
        self.assertNotIn(TAXONOMY, candidates)
        self.assertIn(NEIGHBOUR, candidates)
        self.assertIn(SIMILAR, candidates)
        self.assertIn("patterns/accordion/guide.md", candidates)

    def test_absent_generated_view_does_not_change_historical_selection(self):
        paths = [NEIGHBOUR, "patterns/accordion/guide.md"]
        with patch.object(b, "git", return_value=("\0".join(paths) + "\0").encode()):
            historical = b.candidates("pinned-revision")
        with patch.object(b, "git", return_value=("\0".join(paths + [TAXONOMY]) + "\0").encode()):
            current = b.candidates("HEAD")
        self.assertEqual(historical, current)

    def test_unreviewed_adjacent_guidance_still_fails_build(self):
        approved = {s["path"] for s in b.CONFIG["sources"]} | set(b.CONFIG["reviewed_exclusions"])
        paths = sorted(approved | {TAXONOMY, NEIGHBOUR})
        def fake_git(*args):
            if args[0] == "rev-parse":
                return b"test-revision\n"
            if args[0] == "ls-tree":
                return ("\0".join(paths) + "\0").encode()
            raise AssertionError(args)
        with patch.object(b, "git", side_effect=fake_git):
            with self.assertRaisesRegex(ValueError, NEIGHBOUR):
                b.build("HEAD")


if __name__ == "__main__":
    unittest.main()
