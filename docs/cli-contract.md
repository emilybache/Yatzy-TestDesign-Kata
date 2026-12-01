# Yatzy command-line contract

Every implementation (Python, Java and C; yatzy1, yatzy2 and yatzy3) comes with a command-line
program that TextTest runs. For the same input, all of these programs must produce **byte-identical
stdout and stderr**. One set of approved files in `texttests/` then works for every language.

**Python is the reference.** For each version N, the Java and C yatzyN must give the same output as
Python yatzyN. That covers which category scores what, and which lines give `BAD_INPUT` or `CRASH`.
When this document and Python disagree, fix one of them so they match.

This applies to:

- **yatzy1:** every input line, valid or not.
- **yatzy2 and yatzy3:** every *well-formed* line, meaning a line yatzy1 accepts (five dice from 1 to 6 and a
  valid category). These versions don't validate input, so Python accepts things in malformed lines
  that other languages can't reproduce. Examples are arbitrary-size integers like `99999999999999999999`,
  `1_0`, and non-ASCII digits. For malformed lines, the yatzy2/3 ports can give whatever result their
  code naturally produces, so shared approved test files must not contain malformed lines for these versions.

## General

- Text is UTF-8. Lines end with `\n` on every platform (Java must not use `println` on Windows,
  where it writes `\r\n`).
- Input is split into lines on `\n` only. A `\r` is part of the line (and then removed as whitespace).
- "Whitespace" always means ASCII whitespace: space, `\t`, `\n`, `\r`, `\v`, `\f`. Unicode spaces, such as
  a non-breaking space, are not whitespace. (Python's `str.strip()`/`str.split()` and Java's
  `String.strip()` treat them as whitespace, so neither can be used as-is.)
- The exit code is `0`, both after printing help and after reading all of standard input.

## Help mode

If `--help` or `-h` appears anywhere among the command-line arguments, the program prints this to
stdout, prints nothing to stderr, and exits without reading stdin:

```
Yatzy calculator program.

You should pass dice rolls to standard input, formatted as one roll of five dice followed by the category to score:

1,2,3,4,5 <category>
1,2,2,3,3 <category>

where <category> should be one of:

<categories>

This program will then print the calculated score to standard output, and any error messages to standard error.
```

- `<categories>` is the implementation's list of valid categories, joined with `, ` (comma and space).
  Names are not quoted and there are no brackets.
- **The order of the categories comes from the implementation.** yatzy1 and yatzy3 sort them
  alphabetically. yatzy2 lists them in the order they are declared (a deliberate difference). Ports must
  produce exactly the same order as the Python version they copy.
- The output ends with a single `\n` after the last sentence. No line has trailing whitespace.

Expected list for yatzy1:

```
chance, fives, fourofakind, fours, fullhouse, largestraight, ones, pair, sixes, smallstraight, threeofakind, threes, twopairs, twos, yatzy
```

## Scoring mode

The program reads stdin line by line, until end of input, and handles each line on its own:

1. Remove leading and trailing whitespace from the line. The result is `<input>` and is what the output
   repeats back. Blank lines are not skipped: they are handled like any other line, with `<input>` empty.
2. Parse and score `<input>`. Exactly one of these outcomes applies:

| Outcome | stdout | stderr |
|---|---|---|
| Scored | `[<input>] <score>` | nothing |
| Validation error | `[<input>] BAD_INPUT` | `ERROR in input '<input>': <message>` |
| Anything else fails | `[<input>] CRASH` | `ERROR in input '<input>': unexpected error` |

`<score>` is a decimal integer.

After any outcome, the program goes on to the next line. A bad line never stops the program.

### Validation errors

A *validation error* is one of the errors listed below, raised on purpose by the implementation's
input checks. Only implementations that validate input produce them (currently yatzy1). In Python,
yatzy2 and yatzy3 just split the line and call `int()`, so malformed input there makes the program
fail in other ways. Under this contract, those failures come out as `CRASH`.

The checks run in this order, and only the first one that fails is reported:

| # | Condition | `<message>` |
|---|---|---|
| 1 | `<input>` does not split into exactly two whitespace-separated fields | `Input should contain a space separating dice and category` |
| 2 | Something between the commas of the dice field is not a whole number (optional `+` or `-`, then ASCII digits) | `Dice values must be whole numbers: <dice field>` |
| 3 | The dice field does not contain exactly 5 values | `Wrong number of dice. Expected 5, got <n>` |
| 4 | One or more values are outside 1–6 | `Illegal dice values: <values>` |
| 5 | The category is not one of the valid categories | `Unknown category: <category>` |

- Fields are separated by one or more (ASCII) whitespace characters.
- `<values>` lists the out-of-range values as written in the input, in input order, joined with `, `.
  For example, `0,2,3,4,7` gives `Illegal dice values: 0, 7`.
- A value too large for the language's integer type is out of range (check 4), not a crash.
  Java and C must not overflow when parsing it.

### Crashes

Any other failure while parsing or scoring a line counts as a crash. Examples are a Python exception
other than a validation error, a Java runtime exception, or an error code from a C scoring function.
The stderr message is always just `unexpected error`. Stack traces, exception names and
language-specific messages must not appear, because they could never match across languages.

Some crashes are deliberate bugs in the exercise. With well-formed input, Python crashes on every roll
in these categories, and the Java and C ports must crash on the same lines:

| Version | Categories that always crash |
|---|---|
| yatzy1 | none |
| yatzy2 | `yatzy`, `fours`, `fives`, `sixes` |
| yatzy3 | `yatzy` |

## Differences from the old Python behaviour

- The help text lists categories as `a, b, c` instead of a Python list (`['a', 'b', 'c']`), and the
  stray line of spaces at the end is gone.
- yatzy1: non-numeric dice give `Dice values must be whole numbers: …` instead of Python's
  `invalid literal for int()…` message.
- yatzy1: out-of-range dice give the values themselves (`Illegal dice values: 0, 7`), not
  `<filter object at 0x…>`.
- yatzy2/yatzy3: malformed input that used to give `BAD_INPUT` with a Python-specific message now
  gives `CRASH`.
- yatzy2/yatzy3: exceptions while scoring used to stop the program with a traceback. Now they give
  `CRASH` and the program carries on with the next line.
