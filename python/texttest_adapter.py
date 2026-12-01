"""
This module adapts the Yatzy program for use on the command line with TextTest.
It uses three functions that the Yatzy program must define:

    valid_categories()
    parse_dice_and_category(input_string)
    score(dice, category)

It reads dice rolls from standard input, one per line, and prints the score for each one on standard output.
Error messages go to standard error. If '--help' or '-h' is given on the command line, it prints help text instead.

The exact output format is specified in docs/cli-contract.md, and is the same for every language.
"""
import sys

from invalid_input import InvalidInput

# Only ASCII whitespace is stripped, so that every language handles input lines the same way.
ASCII_WHITESPACE = " \t\n\r\v\f"

HELP_TEXT = """\
Yatzy calculator program.

You should pass dice rolls to standard input, formatted as one roll of five dice followed by the category to score:

1,2,3,4,5 <category>
1,2,2,3,3 <category>

where <category> should be one of:

{categories}

This program will then print the calculated score to standard output, and any error messages to standard error.
"""


def main(valid_categories, parse_dice_and_category, score):
    for stream in (sys.stdin, sys.stdout, sys.stderr):
        stream.reconfigure(encoding="utf-8", newline="\n")

    args = sys.argv[1:]
    if "--help" in args or "-h" in args:
        sys.stdout.write(HELP_TEXT.format(categories=", ".join(valid_categories())))
        return

    for line in sys.stdin:
        input_str = line.strip(ASCII_WHITESPACE)
        try:
            dice, category = parse_dice_and_category(input_str)
            result = score(dice, category)
        except InvalidInput as e:
            sys.stderr.write(f"ERROR in input '{input_str}': {e}\n")
            result = "BAD_INPUT"
        except Exception:
            sys.stderr.write(f"ERROR in input '{input_str}': unexpected error\n")
            result = "CRASH"
        sys.stdout.write(f"[{input_str}] {result}\n")
