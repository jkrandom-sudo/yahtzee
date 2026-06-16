import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from ai import best_category, recommend_holds  # noqa: E402
from scorecard import Scorecard  # noqa: E402


class TestBestCategory(unittest.TestCase):
    def test_picks_yahtzee_when_available(self):
        c = Scorecard()
        cat, pts = best_category([5, 5, 5, 5, 5], c)
        self.assertEqual(cat, "yahtzee")
        self.assertEqual(pts, 50)

    def test_picks_large_straight(self):
        c = Scorecard()
        cat, pts = best_category([1, 2, 3, 4, 5], c)
        self.assertEqual(cat, "large_straight")
        self.assertEqual(pts, 40)

    def test_skips_filled_categories(self):
        c = Scorecard()
        c.assign([5, 5, 5, 5, 5], "yahtzee")
        cat, _ = best_category([5, 5, 5, 5, 5], c)
        self.assertNotEqual(cat, "yahtzee")

    def test_falls_back_to_chance(self):
        c = Scorecard()
        # No bonus shapes — best is upper or chance
        cat, pts = best_category([1, 2, 4, 5, 6], c)
        self.assertGreater(pts, 0)

    def test_empty_card_raises(self):
        c = Scorecard()
        for cat in list(c.scores.keys()):
            c.scores[cat] = 0
        with self.assertRaises(ValueError):
            best_category([1, 2, 3, 4, 5], c)


class TestRecommendHolds(unittest.TestCase):
    def test_holds_majority_face(self):
        # Three 5s -> hold all of them
        holds = recommend_holds([5, 5, 5, 1, 2])
        self.assertEqual(set(holds), {0, 1, 2})

    def test_no_repeats_keeps_highest_die(self):
        holds = recommend_holds([1, 2, 3, 4, 5])
        self.assertEqual(holds, [4])

    def test_empty_returns_empty(self):
        self.assertEqual(recommend_holds([]), [])


if __name__ == "__main__":
    unittest.main()
