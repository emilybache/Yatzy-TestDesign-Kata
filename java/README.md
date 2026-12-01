Yatzy Test Design Kata - Java version
=====================================

Please read the instructions in the [top-level README](../README.md) first.

You need Java 17 or later and Maven. To work in an IDE, open `pom.xml` as a project.

What's here
-----------

- `src/main/java/org/yatzy/Yatzy1.java`, `Yatzy2.java`, `Yatzy3.java`: the three implementations of the Yatzy rules.
- `src/main/java/org/yatzy/cli/CliAdapterYatzy1.java` (and 2, 3): the command-line programs that TextTest runs.
  `CliAdapter.java` is shared by all three.
- `src/test/java/org/yatzy/Yatzy1Test.java`: a starting point for ApprovalTests unit tests of Yatzy1.

Running the unit tests
----------------------

From this folder:

    mvn test

The first time, the test fails, because nothing is approved yet. ApprovalTests writes what the code produced to a
`.received.txt` file next to the test (and opens a diff tool, if it finds one). If the result is right, approve it
by renaming the file to `.approved.txt`.

Running the TextTests
---------------------

First build the jar that TextTest runs, from this folder:

    mvn package -DskipTests

This creates `target/yatzy.jar`. `-DskipTests` matters: without it, Maven runs the unit tests first and won't build
the jar while any of them fail. Rebuild the jar after you change the code.

Then, from the folder above this one, run for example `texttest -v java1` for Yatzy1, or `texttest -v java2` for Yatzy2.
