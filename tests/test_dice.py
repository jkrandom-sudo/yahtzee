import random
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from dice import Dice  # noqa: E402


class TestDice(unittest.TestCase):
    def test_initial_state(self):
        d = Dice()
        self.assertEqual(d.values, [1, 1, 1, 1, 1])
        self.assertEqual(d.held, [False] * 5)
        self.assertEqual(d.rolls_used, 0)

    def test_roll_increments_count(self):
        d = Dice(rng=random.Random(0))
        self.assertTrue(d.roll())
        self.assertEqual(d.rolls_used, 1)

    def test_roll_within_face_range(self):
        d = Dice(rng=random.Random(0))
        for _ in range(3):
            d.roll()
            for v in d.values:
                self.assertTrue(1 <= v <= 6)

    def test_max_rolls_enforced(self):
        d = Dice(rng=random.Random(0))
        d.roll(); d.roll(); d.roll()
        self.assertFalse(d.roll())
        self.assertEqual(d.rolls_used, 3)

    def test_held_dice_dont_change(self):
        d = Dice(rng=random.Random(42))
        d.roll()
        snapshot = list(d.values)
        d.held = [True] * 5
        d.roll()
        self.assertEqual(d.values, snapshot)

    def test_toggle_hold_after_roll(self):
        d = Dice(rng=random.Random(0))
        # Cannot hold before any roll
        self.assertFalse(d.toggle_hold(0))
        d.roll()
        self.assertTrue(d.toggle_hold(2))
        self.assertTrue(d.held[2])
        self.assertTrue(d.toggle_hold(2))
        self.assertFalse(d.held[2])

    def test_toggle_hold_invalid_index(self):
        d = Dice(rng=random.Random(0))
        d.roll()
        self.assertFalse(d.toggle_hold(-1))
        self.assertFalse(d.toggle_hold(5))

    def test_set_held(self):
        d = Dice(rng=random.Random(0))
        d.set_held([0, 2, 4])
        self.assertEqual(d.held, [True, False, True, False, True])

    def test_reset(self):
        d = Dice(rng=random.Random(0))
        d.roll(); d.held = [True] * 5
        d.reset()
        self.assertEqual(d.values, [1] * 5)
        self.assertEqual(d.rolls_used, 0)
        self.assertEqual(d.held, [False] * 5)

    def test_can_roll(self):
        d = Dice(rng=random.Random(0))
        self.assertTrue(d.can_roll())
        d.roll(); d.roll(); d.roll()
        self.assertFalse(d.can_roll())


if __name__ == "__main__":
    unittest.main()
