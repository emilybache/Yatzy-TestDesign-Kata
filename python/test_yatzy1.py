"""
Approval tests of yatzy1, using ApprovalTests.Python.

Run with:  python -m pytest
"""
from approvaltests import verify
from approvaltests.combination_approvals import verify_all_combinations

from yatzy1 import score

ROLLS = [
    [2, 3, 4, 5, 1],
    [4, 3, 4, 5, 1],
    [3, 3, 3, 3, 3],
    [2, 2, 1, 1, 1],
    [2, 6, 5, 6, 5],
    [2, 6, 5, 3, 4],
]

CATEGORY_NAMES = {
    "chance": "Chance", "yatzy": "Yatzy",
    "ones": "Ones", "twos": "Twos", "threes": "Threes", "fours": "Fours", "fives": "Fives", "sixes": "Sixes",
    "pair": "Pair", "twopairs": "Two Pairs", "threeofakind": "Three of a kind", "fourofakind": "Four of a kind",
    "smallstraight": "Small Straight", "largestraight": "Large Straight", "fullhouse": "Full House",
}


def print_scores(rolls):
    text = ""
    for dice in rolls:
        text += f"Roll {dice}\n"
        for category, name in CATEGORY_NAMES.items():
            text += f"   {name}: {score(dice, category)}\n"
        text += "\n"
    return text


def test_yatzy_categories():
    verify(print_scores(ROLLS))


def test_yatzy_categories_combinations():
    verify_all_combinations(score, [ROLLS, list(CATEGORY_NAMES)])
