"""Scorecard with 13 standard categories and Yahtzee scoring rules."""
from collections import Counter
from typing import Dict, List, Optional, Sequence


# Category keys
ONES, TWOS, THREES, FOURS, FIVES, SIXES = "ones", "twos", "threes", "fours", "fives", "sixes"
THREE_KIND, FOUR_KIND = "three_kind", "four_kind"
FULL_HOUSE = "full_house"
SMALL_STRAIGHT, LARGE_STRAIGHT = "small_straight", "large_straight"
YAHTZEE = "yahtzee"
CHANCE = "chance"

UPPER = [ONES, TWOS, THREES, FOURS, FIVES, SIXES]
LOWER = [THREE_KIND, FOUR_KIND, FULL_HOUSE, SMALL_STRAIGHT, LARGE_STRAIGHT, YAHTZEE, CHANCE]
CATEGORIES = UPPER + LOWER

UPPER_BONUS_THRESHOLD = 63
UPPER_BONUS_VALUE = 35


def _upper_score(dice: Sequence[int], face: int) -> int:
    return sum(d for d in dice if d == face)


def score_category(dice: Sequence[int], category: str) -> int:
    """Return the score this dice combination would earn in `category`."""
    if len(dice) != 5:
        raise ValueError("need exactly 5 dice")
    counts = Counter(dice)
    if category == ONES:    return _upper_score(dice, 1)
    if category == TWOS:    return _upper_score(dice, 2)
    if category == THREES:  return _upper_score(dice, 3)
    if category == FOURS:   return _upper_score(dice, 4)
    if category == FIVES:   return _upper_score(dice, 5)
    if category == SIXES:   return _upper_score(dice, 6)
    if category == THREE_KIND:
        return sum(dice) if any(c >= 3 for c in counts.values()) else 0
    if category == FOUR_KIND:
        return sum(dice) if any(c >= 4 for c in counts.values()) else 0
    if category == FULL_HOUSE:
        vals = sorted(counts.values(), reverse=True)
        # 5-of-a-kind also counts as full house in many rule variants
        if vals == [3, 2] or vals == [5]:
            return 25
        return 0
    if category == SMALL_STRAIGHT:
        s = set(dice)
        for run in [{1,2,3,4}, {2,3,4,5}, {3,4,5,6}]:
            if run.issubset(s):
                return 30
        return 0
    if category == LARGE_STRAIGHT:
        s = set(dice)
        if s == {1,2,3,4,5} or s == {2,3,4,5,6}:
            return 40
        return 0
    if category == YAHTZEE:
        return 50 if max(counts.values()) == 5 else 0
    if category == CHANCE:
        return sum(dice)
    raise ValueError(f"unknown category {category}")


class Scorecard:
    def __init__(self):
        self.scores: Dict[str, Optional[int]] = {c: None for c in CATEGORIES}
        self.yahtzee_bonus: int = 0   # +100 per extra Yahtzee

    def is_filled(self, category: str) -> bool:
        return self.scores.get(category) is not None

    def can_use(self, category: str) -> bool:
        return category in self.scores and not self.is_filled(category)

    def open_categories(self) -> List[str]:
        return [c for c in CATEGORIES if not self.is_filled(c)]

    def all_filled(self) -> bool:
        return all(v is not None for v in self.scores.values())

    def assign(self, dice: Sequence[int], category: str) -> int:
        if not self.can_use(category):
            raise ValueError(f"category {category} already used")
        s = score_category(dice, category)
        self.scores[category] = s
        # Yahtzee bonus rule: if you already scored 50 in YAHTZEE and roll another 5-of-a-kind,
        # add +100 bonus regardless of which other category you fill with it.
        if (
            category != YAHTZEE
            and self.scores.get(YAHTZEE) == 50
            and Counter(dice).most_common(1)[0][1] == 5
        ):
            self.yahtzee_bonus += 100
        return s

    def upper_subtotal(self) -> int:
        return sum((self.scores[c] or 0) for c in UPPER)

    def upper_bonus(self) -> int:
        return UPPER_BONUS_VALUE if self.upper_subtotal() >= UPPER_BONUS_THRESHOLD else 0

    def lower_subtotal(self) -> int:
        return sum((self.scores[c] or 0) for c in LOWER)

    def grand_total(self) -> int:
        return self.upper_subtotal() + self.upper_bonus() + self.lower_subtotal() + self.yahtzee_bonus
