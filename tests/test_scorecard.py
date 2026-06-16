import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from scorecard import (  # noqa: E402
    Scorecard, score_category, CATEGORIES, UPPER, LOWER,
    UPPER_BONUS_THRESHOLD, UPPER_BONUS_VALUE,
)


class TestUpperScoring(unittest.TestCase):
    def test_ones(self):
        self.assertEqual(score_category([1, 1, 3, 4, 5], "ones"), 2)

    def test_sixes(self):
        self.assertEqual(score_category([6, 6, 6, 4, 5], "sixes"), 18)

    def test_zero_when_no_match(self):
        self.assertEqual(score_category([2, 3, 4, 5, 6], "ones"), 0)


class TestLowerScoring(unittest.TestCase):
    def test_three_kind_yes(self):
        self.assertEqual(score_category([2, 2, 2, 5, 6], "three_kind"), 17)

    def test_three_kind_no(self):
        self.assertEqual(score_category([2, 2, 3, 4, 5], "three_kind"), 0)

    def test_four_kind_yes(self):
        self.assertEqual(score_category([5, 5, 5, 5, 1], "four_kind"), 21)

    def test_four_kind_no_with_three(self):
        self.assertEqual(score_category([5, 5, 5, 4, 1], "four_kind"), 0)

    def test_full_house(self):
        self.assertEqual(score_category([3, 3, 6, 6, 6], "full_house"), 25)

    def test_full_house_yahtzee_counts(self):
        self.assertEqual(score_category([4, 4, 4, 4, 4], "full_house"), 25)

    def test_full_house_not(self):
        self.assertEqual(score_category([3, 3, 6, 6, 1], "full_house"), 0)

    def test_small_straight(self):
        self.assertEqual(score_category([1, 2, 3, 4, 4], "small_straight"), 30)
        self.assertEqual(score_category([3, 4, 5, 6, 6], "small_straight"), 30)

    def test_small_straight_not(self):
        self.assertEqual(score_category([1, 2, 4, 5, 6], "small_straight"), 0)

    def test_large_straight(self):
        self.assertEqual(score_category([1, 2, 3, 4, 5], "large_straight"), 40)
        self.assertEqual(score_category([2, 3, 4, 5, 6], "large_straight"), 40)

    def test_large_straight_not(self):
        self.assertEqual(score_category([1, 2, 3, 4, 6], "large_straight"), 0)

    def test_yahtzee_yes(self):
        self.assertEqual(score_category([3, 3, 3, 3, 3], "yahtzee"), 50)

    def test_yahtzee_no(self):
        self.assertEqual(score_category([3, 3, 3, 3, 4], "yahtzee"), 0)

    def test_chance(self):
        self.assertEqual(score_category([1, 2, 3, 4, 5], "chance"), 15)


class TestScoreCategoryErrors(unittest.TestCase):
    def test_wrong_dice_count_raises(self):
        with self.assertRaises(ValueError):
            score_category([1, 2, 3], "chance")

    def test_unknown_category_raises(self):
        with self.assertRaises(ValueError):
            score_category([1, 2, 3, 4, 5], "no_such")


class TestScorecard(unittest.TestCase):
    def test_initial_empty(self):
        c = Scorecard()
        self.assertFalse(c.all_filled())
        self.assertEqual(c.grand_total(), 0)
        self.assertEqual(set(c.open_categories()), set(CATEGORIES))

    def test_assign_and_query(self):
        c = Scorecard()
        s = c.assign([5, 5, 5, 5, 5], "yahtzee")
        self.assertEqual(s, 50)
        self.assertTrue(c.is_filled("yahtzee"))
        self.assertFalse(c.can_use("yahtzee"))

    def test_assign_twice_raises(self):
        c = Scorecard()
        c.assign([1, 2, 3, 4, 5], "chance")
        with self.assertRaises(ValueError):
            c.assign([1, 1, 1, 1, 1], "chance")

    def test_upper_bonus_triggered(self):
        c = Scorecard()
        # max upper: 6*5+5*5+4*5+3*5+2*5+1*5 = far above 63; pick easy
        c.assign([1, 1, 1, 1, 1], "ones")    # 5
        c.assign([2, 2, 2, 2, 2], "twos")    # 10
        c.assign([3, 3, 3, 3, 3], "threes")  # 15
        c.assign([4, 4, 4, 4, 4], "fours")   # 20
        c.assign([5, 5, 5, 5, 5], "fives")   # 25  -> subtotal 75
        self.assertGreaterEqual(c.upper_subtotal(), UPPER_BONUS_THRESHOLD)
        self.assertEqual(c.upper_bonus(), UPPER_BONUS_VALUE)

    def test_upper_bonus_not_triggered(self):
        c = Scorecard()
        c.assign([1, 2, 3, 4, 5], "ones")  # only 1
        self.assertEqual(c.upper_bonus(), 0)

    def test_yahtzee_bonus_when_double_yahtzee(self):
        c = Scorecard()
        c.assign([5, 5, 5, 5, 5], "yahtzee")  # +50
        # Now another all-5s rolled, written into chance: should grant +100
        c.assign([5, 5, 5, 5, 5], "chance")
        self.assertEqual(c.yahtzee_bonus, 100)

    def test_no_yahtzee_bonus_if_first_yahtzee_was_zero(self):
        c = Scorecard()
        # Zero out yahtzee with non-5 dice
        c.assign([1, 2, 3, 4, 5], "yahtzee")  # 0
        c.assign([5, 5, 5, 5, 5], "chance")
        self.assertEqual(c.yahtzee_bonus, 0)

    def test_grand_total(self):
        c = Scorecard()
        c.assign([1, 1, 1, 1, 1], "ones")
        c.assign([2, 3, 4, 5, 6], "chance")
        self.assertEqual(c.grand_total(), 5 + 20)


if __name__ == "__main__":
    unittest.main()
