Yatzy Test Design Kata
======================

This repo contains code that scores rolls in the dice game Yatzy. What the code should do is described in
[yatzy_rules.md](yatzy_rules.md), and also in the [Yatzy Kata Description](https://sammancoaching.org/kata_descriptions/yatzy.html).

Your job is to write tests for the code, and find the bugs. To make it more interesting, there are actually three
implementations of the Yatzy rules: yatzy1, yatzy2 and yatzy3. They get buggier as you go from 1 to 2 and from
2 to 3. I suggest you start by writing lots of tests for yatzy1, then see how many bugs they catch in yatzy2 and yatzy3.

The code is available in three languages. Each one has all three implementations, with the same bugs, so pick
whichever language you prefer:

| Language | Folder | Instructions |
|---|---|---|
| Python | [python](python) | [python/README.md](python/README.md) |
| Java | [java](java) | [java/README.md](java/README.md) |
| C | [c](c) | [c/README.md](c/README.md) |

Writing tests
-------------

You can write tests for whichever of the three implementations you wish, using whichever tool you wish.
Two kinds of approval test are set up for you as a starting point:

- **[TextTest](http://texttest.org)** tests the command-line program of an implementation (see below). The
  tests are in the [texttests](texttests) folder and are the same for every language. There's a test of the
  help text, and a test case for the Chance category that you can start from.
- **[ApprovalTests](https://approvaltests.com/)** unit tests. Each language has one test that scores a couple
  of rolls in the Chance category. It fails until you approve its output.

There is a sample solution on the branch `with_tests`. I suggest you do the exercise yourself before you look at it.

The command-line programs
-------------------------

Each implementation has a small command-line program that reads one roll per line from standard input: five dice
and the category to score them in. It prints the score for each line:

    $ printf '1,1,3,3,6 chance\n4,5,5,6,1 chance\n' | python python/texttest_adapter_yatzy1.py
    [1,1,3,3,6 chance] 14
    [4,5,5,6,1 chance] 21

`--help` lists the valid categories. If a line can't be read, the program prints `BAD_INPUT` for it and an
error message on standard error. If the code fails while scoring, it prints `CRASH`.

These are the programs for yatzy1; for yatzy2 and yatzy3, change the 1 in the name:

| Language | Program for yatzy1 |
|---|---|
| Python | `python python/texttest_adapter_yatzy1.py` |
| Java | `java -cp java/target/yatzy.jar org.yatzy.cli.CliAdapterYatzy1` |
| C | `c/build/bin/yatzy1_cli` |

Java and C have to be built first: see their READMEs.

Running the TextTests
---------------------

Install TextTest: see [texttest.org](http://texttest.org). It's a Python package, so for example
`pip install texttest` or `uv tool install texttest` will do. Its GUI also needs GTK and its Python bindings
(PyGObject), which texttest.org explains how to install.

Run TextTest from the folder this README is in:

    cd Yatzy-TestDesign-Kata
    texttest          # the GUI
    texttest -con     # or the console interface

By default the tests run against Python yatzy1. To choose another language or implementation, give a version with `-v`:

    texttest -v java2

The versions are `py1`, `py2`, `py3`, `java1`, `java2`, `java3`, `c1`, `c2` and `c3`.

The file [texttests/config.yatzy](texttests/config.yatzy) sets the tools TextTest uses to show differences and
files (`meld` and `subl`). Replace them with your favourites.

For maintainers
---------------

All the languages must behave identically, so that the same approved TextTest files work for all of them.
[docs/cli-contract.md](docs/cli-contract.md) specifies the command-line programs exactly, with Python as the
reference. To check that every language follows it, run:

    python tools/check_languages.py

It builds Java and C, compares every language's programs with Python's, byte for byte, and checks that the TextTest
suite gets the same results in every language. Run it on the `with_tests` branch too, where the full sample suite is.
