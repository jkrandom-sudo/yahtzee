"""Dice rolling and hold mechanics."""
import random
from typing import List, Optional, Sequence


class Dice:
    """5 dice; each can be held between rolls. A turn allows up to 3 rolls."""

    NUM_DICE = 5
    MAX_ROLLS = 3

    def __init__(self, rng: Optional[random.Random] = None):
        self.rng = rng or random.Random()
        self.values: List[int] = [1] * self.NUM_DICE
        self.held: List[bool] = [False] * self.NUM_DICE
        self.rolls_used: int = 0

    def reset(self) -> None:
        self.values = [1] * self.NUM_DICE
        self.held = [False] * self.NUM_DICE
        self.rolls_used = 0

    def roll(self) -> bool:
        """Roll all unheld dice. Returns True on success, False if out of rolls."""
        if self.rolls_used >= self.MAX_ROLLS:
            return False
        for i in range(self.NUM_DICE):
            if not self.held[i]:
                self.values[i] = self.rng.randint(1, 6)
        self.rolls_used += 1
        return True

    def toggle_hold(self, index: int) -> bool:
        if not (0 <= index < self.NUM_DICE):
            return False
        # Cannot hold before first roll (still default 1s)
        if self.rolls_used == 0:
            return False
        self.held[index] = not self.held[index]
        return True

    def set_held(self, indices: Sequence[int]) -> None:
        self.held = [False] * self.NUM_DICE
        for i in indices:
            if 0 <= i < self.NUM_DICE:
                self.held[i] = True

    def can_roll(self) -> bool:
        return self.rolls_used < self.MAX_ROLLS

    def __repr__(self) -> str:
        return f"Dice(values={self.values}, held={self.held}, rolls={self.rolls_used})"
