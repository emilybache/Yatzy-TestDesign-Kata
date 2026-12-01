#!/usr/bin/env python3
"""
Creates one TextTest test case per Yatzy category, each scoring every possible roll of five dice (252 of them).

It writes each test case's stdin file and adds the test case to testsuite.yatzy if it isn't there already.
It doesn't create the expected output: run TextTest and approve the results. Safe to run more than once.
"""
import string
import sys
from itertools import combinations_with_replacement
from pathlib import Path

TEXTTESTS = Path(__file__).resolve().parent
sys.path.insert(0, str(TEXTTESTS.parent / "python"))

import yatzy1  # noqa: E402

APPNAME = "yatzy"


def all_dice_combinations():
    return list(combinations_with_replacement(range(1, 7), 5))


def write_stdin_file(testcase_dir, all_possible_rolls, category):
    with open(testcase_dir / f"stdin.{APPNAME}", "w", newline="\n") as f:
        for roll in all_possible_rolls:
            dice = ",".join(str(i) for i in roll)
            print(f"{dice} {category}", file=f)


def create_testcase(name):
    testcase_dir = TEXTTESTS / name
    testcase_dir.mkdir(exist_ok=True)
    testsuite = TEXTTESTS / f"testsuite.{APPNAME}"
    existing = [line.strip() for line in testsuite.read_text().splitlines()]
    if name not in existing:
        with open(testsuite, "a", newline="\n") as f:
            f.write(f"{name}\n")
    return testcase_dir


def main():
    all_possible_rolls = all_dice_combinations()
    for category in yatzy1.CATEGORIES:
        testcase_dir = create_testcase(string.capwords(category))
        write_stdin_file(testcase_dir, all_possible_rolls, category)


if __name__ == "__main__":
    main()
