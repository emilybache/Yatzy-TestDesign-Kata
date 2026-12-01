"""
A starting point for approval tests of yatzy1, using ApprovalTests.Python.

Run with:  python -m pytest
The first run fails, because nothing is approved yet. Check the received file, then approve it
by renaming it from '.received.txt' to '.approved.txt'.
"""
from approvaltests import verify

from yatzy1 import score


def print_scores(rolls, categories):
    lines = []
    for dice in rolls:
        lines.append(f"Roll {dice}")
        for category in categories:
            lines.append(f"   {category}: {score(dice, category)}")
        lines.append("")
    return "\n".join(lines)


def test_yatzy_categories():
    rolls = [
        [2, 3, 4, 5, 1],
        [4, 3, 4, 5, 1],
    ]
    categories = ["chance"]  # TODO: the other categories
    verify(print_scores(rolls, categories))
