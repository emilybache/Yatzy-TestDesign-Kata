Yatzy Test Design Kata - C version
==================================

Please read the instructions in the [top-level README](../README.md) first.

You need CMake 3.16 or later, a C compiler, and a C++17 compiler for the unit tests. CMake downloads
[GoogleTest](https://github.com/google/googletest) and [ApprovalTests.cpp](https://github.com/approvals/ApprovalTests.cpp)
the first time you build, so you also need git and an internet connection. To work in an IDE such as CLion,
open this folder as a CMake project.

What's here
-----------

- `src/yatzy1.c`, `yatzy2.c`, `yatzy3.c` (with their headers): the three implementations of the Yatzy rules.
- `src/cli.c`: the command-line program that TextTest runs. It is built three times, once with each
  implementation, as `yatzy1_cli`, `yatzy2_cli` and `yatzy3_cli`. Each implementation's `yatzyN_input.c` reads the
  input for it.
- `test-gtest/yatzy_gtest.cpp`: a starting point for ApprovalTests unit tests of yatzy1, using GoogleTest.

Building
--------

From the folder above this one:

    cmake -S c -B c/build
    cmake --build c/build

The programs end up in `c/build/bin`. TextTest expects them there, so use this build folder.
To measure test coverage with gcov, add `-DYATZY_COVERAGE=ON` to the first command.

Running the unit tests
----------------------

After building, run `c/build/bin/yatzy_gtest`, or `ctest --test-dir c/build`.

The first time, the test fails, because nothing is approved yet. ApprovalTests writes what the code produced to a
`.received.txt` file next to the test. If the result is right, approve it by renaming the file to `.approved.txt`.
`test-gtest/main.cpp` sets up a reporter that copies the command that does this to your clipboard.

Running the TextTests
---------------------

After building, from the folder above this one, run for example `texttest -v c1` for yatzy1, or `texttest -v c2`
for yatzy2. Rebuild after you change the code.
