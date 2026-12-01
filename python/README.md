Yatzy Test Design Kata - Python version
=======================================

Please read the instructions in the [top-level README](../README.md) first.

You need Python 3.9 or later. To install the packages the unit tests use (ApprovalTests and pytest):

    python -m pip install -r requirements.txt

What's here
-----------

- `yatzy1.py`, `yatzy2.py`, `yatzy3.py`: the three implementations of the Yatzy rules.
- `texttest_adapter_yatzy1.py` (and 2, 3): the command-line programs that TextTest runs.
  `texttest_adapter.py` and `invalid_input.py` are shared by all three.
- `test_yatzy1.py`: a starting point for ApprovalTests unit tests of yatzy1.

Running the unit tests
----------------------

From this folder:

    python -m pytest

The first time, the test fails, because nothing is approved yet. ApprovalTests writes what the code produced to a
`.received.txt` file (and opens a diff tool, if it finds one). If the result is right, approve it by renaming the
file to `.approved.txt`.

Running the TextTests
---------------------

Nothing needs building. From the folder above this one, run `texttest` for yatzy1, or for example
`texttest -v py2` for yatzy2.
