"""Greedy AI hint helper — for the user, not a separate player.

Picks the open category that scores highest given the current dice.
Also recommends which dice to hold for the next roll.
"""
from collections import Counter
from typing import List, Sequence, Tuple

from scorecard import Scorecard, score_category, CATEGORIES, UPPER


def best_category(dice: Sequence[int], card: Scorecard) -> Tuple[str, int]:
    """Among open categories, return (category, score) maximizing immediate score.

    Tiebreak: prefer upper if the dice naturally hit that face; otherwise prefer lower bonus shapes
    (yahtzee > large_straight > small_straight > full_house > four_kind > three_kind > chance).
    """
    open_cats = card.open_categories()
    if not open_cats:
        raise ValueError("no open categories")
    best = None
    best_score = -1
    priority = {c: i for i, c in enumerate(reversed([
        "chance", "three_kind", "four_kind", "full_house",
        "small_straight", "large_straight", "yahtzee",
        "ones", "twos", "threes", "fours", "fives", "sixes",
    ]))}
    for c in open_cats:
        s = score_category(dice, c)
        if s > best_score or (s == best_score and priority.get(c, 0) > priority.get(best, 0)):
            best, best_score = c, s
    return best, best_score


def recommend_holds(dice: Sequence[int]) -> List[int]:
    """Recommend dice indices to hold: keep the most-frequent face."""
    if not dice:
        return []
    counts = Counter(dice)
    face, count = counts.most_common(1)[0]
    if count <= 1:
        # Nothing repeats; keep highest die for upper-section value
        max_val = max(dice)
        return [i for i, v in enumerate(dice) if v == max_val][:1]
    return [i for i, v in enumerate(dice) if v == face]
