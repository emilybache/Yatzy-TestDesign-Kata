#!/usr/bin/env python

import re
from collections import defaultdict

from invalid_input import InvalidInput

WHITESPACE = re.compile(r"[ \t\n\r\v\f]+")
WHOLE_NUMBER = re.compile(r"[+-]?[0-9]+")


def parse_dice_and_category(input_str):
    fields = WHITESPACE.split(input_str) if input_str else []
    if len(fields) != 2:
        raise InvalidInput("Input should contain a space separating dice and category")
    dice_str, category = fields
    return parse_dice(dice_str), _validate_category(category)


def _validate_category(category_str):
    if category_str not in CATEGORIES:
        raise InvalidInput(f"Unknown category: {category_str}")
    return category_str


def valid_categories():
    return sorted(CATEGORIES.keys())


def parse_dice(dice_str):
    values = dice_str.split(',')
    if not all(WHOLE_NUMBER.fullmatch(value) for value in values):
        raise InvalidInput(f"Dice values must be whole numbers: {dice_str}")
    if len(values) != 5:
        raise InvalidInput(f"Wrong number of dice. Expected 5, got {len(values)}")
    outside_range = [value for value in values if not 1 <= int(value) <= 6]
    if outside_range:
        raise InvalidInput(f"Illegal dice values: {', '.join(outside_range)}")
    return [int(value) for value in values]


def score(dice, category):
    score_function = CATEGORIES[category]
    return score_function(dice)


def _frequencies(dice):
    frequencies = defaultdict(int)
    for die in dice:
        frequencies[die] += 1
    return frequencies


def chance(dice):
    return sum(dice)


def yatzy(dice):
    if 5 in _frequencies(dice).values():
        return 50
    else:
        return 0


def _number_frequency(dice, number):
    return _frequencies(dice)[number] * number


def ones(dice):
    return _number_frequency(dice, 1)


def twos(dice):
    return _number_frequency(dice, 2)


def threes(dice):
    return _number_frequency(dice, 3)


def fours(dice):
    return _number_frequency(dice, 4)


def fives(dice):
    return _number_frequency(dice, 5)


def sixes(dice):
    return _number_frequency(dice, 6)


def _n_of_a_kind(dice, n):
    frequencies = _frequencies(dice)
    for i in [6, 5, 4, 3, 2, 1]:
        if frequencies[i] >= n:
            return i * n
    return 0


def pair(dice):
    return _n_of_a_kind(dice, 2)


def three_of_a_kind(dice):
    return _n_of_a_kind(dice, 3)


def four_of_a_kind(dice):
    return _n_of_a_kind(dice, 4)


def _is_straight(frequencies):
    return len(list(filter(lambda x: x == 1, frequencies.values()))) == 5


def small_straight(dice):
    frequencies = _frequencies(dice)
    if _is_straight(frequencies) and frequencies[6] == 0:
        return sum(dice)
    else:
        return 0


def large_straight(dice):
    frequencies = _frequencies(dice)
    if _is_straight(frequencies) and frequencies[1] == 0:
        return sum(dice)
    else:
        return 0


def two_pairs(dice):
    frequencies = _frequencies(dice)
    score = 0
    if len(list(filter(lambda x: x >= 2, frequencies.values()))) == 2:
        for i in [6, 5, 4, 3, 2, 1]:
            if frequencies[i] >= 2:
                score += i * 2
    return score


def full_house(dice):
    frequencies = _frequencies(dice)
    if 3 in frequencies.values() and 2 in frequencies.values():
        return sum(dice)
    return 0


CATEGORIES = {"chance": chance,
              "yatzy": yatzy,
              "ones": ones, "twos": twos, "threes": threes, "fours": fours, "fives": fives, "sixes": sixes,
              "pair": pair, "threeofakind": three_of_a_kind, "fourofakind": four_of_a_kind,
              "smallstraight": small_straight, "largestraight": large_straight,
              "twopairs": two_pairs, "fullhouse": full_house}
