# Plan: bring the Yatzy Approval Kata up to date

Goal: make the exercise work in Python, Java and C. All three languages and all three
implementations (yatzy1, 2, 3) should run under the same TextTest suite, with one set of approved files.

## Decisions (agreed 2026-12-01)

- **Python crashes stay as deliberate bugs.** yatzy2 crashes on `fours`/`fives`/`sixes` (`TypeError`) and
  yatzy3 crashes on `yatzy` (`NameError`). The adapter must report the crash for that line and carry on
  with the next line. Java and C should have matching crash bugs in the same categories.
- **The help text uses a language-neutral format.** Categories are sorted and comma-separated, with no
  trailing whitespace. The approved `helptext` files will be re-approved.
- **`with_tests` will be recreated** from the updated `main` and force-pushed, replacing its old history.
- **Scope: Python, Java and C only.** No new languages for now.

## Current state (findings)

| | Python | Java | C |
|---|---|---|---|
| yatzy1 / 2 / 3 | all three | only `Yatzy1`; its `score()` adds up the dice for every category | only `yatzy1.c` |
| Command-line program for TextTest | yes | yes, but its output format is different | none |
| Builds | yes | yes, but targets Java 1.7/1.8 and uses `texttest-maven-plugin` 1.4 | **no**: googletest 1.10.0 won't configure with CMake 4.x |
| Passes the `helptext` test | yes | no (different category order and format) | not applicable |

Other findings:
- Python yatzy1: the "Illegal dice values" error message prints a used-up `filter` object instead of the values.
- Java prints `[line] "chance": 14` where Python prints `[line] 14`. Java also doesn't validate input.
- Switching language or version means editing `texttests/config.yatzy` by hand.
- `with_tests` split from `main` at `7ba6812`, and the same commits were copied to both. It adds 15 test
  cases covering all 252 dice combinations each, `texttests/generate_all_testcases.py`, and C approval
  tests. It has nothing for Java.
- The README says Java and C are "under development" and links to the `master` branch.

## Steps

### 1. Define the command-line contract ✅
Every language's command-line program must produce byte-identical output.
See [cli-contract.md](cli-contract.md) for the full specification.
- [x] Help text: same wording as now, with categories comma-separated and no trailing whitespace.
      Each implementation keeps its own category order (yatzy2 is unsorted, a deliberate difference).
- [x] Each input line produces `[<input>] <score>` on stdout.
- [x] Validation errors produce `[<input>] BAD_INPUT` on stdout and `ERROR in input '<input>': <message>`
      on stderr. The five messages and the order of the checks are fixed.
- [x] Any other failure produces `[<input>] CRASH` on stdout and `ERROR in input '<input>': unexpected error`
      on stderr. The program then carries on with the next line. In Python yatzy2/3, malformed input
      therefore gives CRASH instead of BAD_INPUT.
- [x] Contract written down in `docs/cli-contract.md`.

### 2. Python ✅
- [x] Update `texttest_adapter.py` to follow the contract (help format, catch unexpected exceptions per line,
      `\n` line endings, UTF-8). Validation errors use a new `InvalidInput` exception (`python/invalid_input.py`).
- [x] Fix the filter-object message bug in yatzy1 `parse_dice`, and make its validation follow the contract
      (ASCII whole numbers only, checks in the contract's order).
- [x] Keep all deliberate bugs in yatzy2/3, including the crash bugs. With valid input, yatzy2 crashes on
      `yatzy`, `fours`, `fives`, `sixes` and yatzy3 on `yatzy` (both now recorded in the contract).
- [x] Re-approve `texttests/helptext/stdout.yatzy`. yatzy1 and yatzy3 pass; yatzy2 fails because of its deliberate unsorted category order.
- [x] Add `python/requirements.txt` (approvaltests, pytest) and a starter test `python/test_yatzy1.py`, with
      nothing approved, like the C starter test. TextTest is left out of the requirements because it's
      installed separately (e.g. as a `uv` tool), together with its GUI dependencies.

### 3. Java ✅
- [x] Modernise `pom.xml`: Java 17 (`maven.compiler.release`), JUnit 6.1.3 and ApprovalTests.Java 32.2.0.
      Remove `javacsv`, the old `texttest-maven-plugin` profile, and the stale `Yatzy.iml`.
- [x] Port yatzy1, yatzy2 and yatzy3 from Python, including the same deliberate bugs. Category is now a
      `String`, not an enum, so yatzy2/3 can crash on unknown categories as Python does. yatzy2/3 look up
      their scoring method by reflection, so the crash bugs happen naturally, without any planted `throw`.
      yatzy3's `yatzy` uses a static field that's never assigned (Python uses an undefined name).
- [x] Rewrite `CliAdapter` to follow the contract (split input on `\n` only, strip ASCII whitespace, UTF-8,
      `BAD_INPUT`/`CRASH`).
- [x] Entry points `org.yatzy.cli.CliAdapterYatzy1/2/3`. `mvn package -DskipTests` builds `java/target/yatzy.jar`.
      Use `-DskipTests`: until a learner approves the starter test, it fails, which would also fail `mvn package`.
- [x] Starter test `java/src/test/java/org/yatzy/Yatzy1Test.java`, with nothing approved (like Python and C).
- [x] Checked against Python with a comparison script: help text, every valid line (all 252 rolls × 15 categories)
      for every version, plus malformed lines for yatzy1. Byte-identical stdout, stderr and exit code.
      The script will be added to the repo in step 5.
- Side effect on Python: the contract now defines whitespace as ASCII only. Python's `strip()`/`split()` also
  treat Unicode spaces as whitespace, so the Python adapter and yatzy1 were changed to match.
- `java/README.md` is out of date now (it describes the removed Maven plugin). It will be rewritten in steps 5/8.

### 4. C ✅
- [x] Update CMake: googletest v1.18.0 and ApprovalTests.cpp v.10.14.0, C++17 for the tests,
      `--coverage` behind `-DYATZY_COVERAGE=ON` (off by default). Builds with CMake 4.5.
- [x] Fix `yatzy1.h`: `category` is now a `typedef`, so the header is valid C. `score()` returns -1 for an
      unknown category (it used to return 0).
- [x] Add `yatzy2.c` and `yatzy3.c`: copies of the legacy-style `yatzy1.c` (which has no bugs) with
      exactly the Python bugs added. C can't throw, so the crash bugs are missing `case`s in `score()`'s `switch`
      (yatzy2: YATZY/FOURS/FIVES/SIXES; yatzy3: YATZY). Those fall through to `default`, which returns -1, and
      the command-line program reports that as `CRASH`.
- [x] Add one shared command-line program, `cli.c`. CMake links it with each version to build `yatzy1_cli`,
      `yatzy2_cli` and `yatzy3_cli` (in `<build>/src/`). Each version provides `yatzyN_input.c` (category list,
      parsing, `score_roll`) behind `yatzy_cli.h`. `text_utils.c` has the ASCII-whitespace helpers.
      yatzy2/3 report malformed input (including dice outside 1–6) as `CRASH`, so the legacy code never indexes
      outside its arrays.
- [x] The gtest/ApprovalTests starter test builds and runs; it fails until a learner approves it, as intended.
- [x] Checked against Python with the same comparison script as Java: all identical. Also built with
      AddressSanitizer/UndefinedBehaviorSanitizer and run over malformed input (including 100 KB lines):
      no memory errors or undefined behaviour.
- `c/.gitignore` updated (`/build/`), and the ApprovalTests.cpp `.approval_tests_temp/` folder git-ignored.

### 5. TextTest setup ✅
- [x] Keep Python yatzy1 as the default in `config.yatzy`, with comments listing the versions.
- [x] Add version config files `config.yatzy.{py,java,c}{1,2,3}`, so a language and version can be chosen
      with `texttest -v <version>` instead of editing files. Java uses `interpreter:java` with the main class
      as the executable, and `environment.yatzy` puts `java/target/yatzy.jar` on the `CLASSPATH`. C expects
      the build in `c/build`. CMake now puts the programs in `<build>/bin`, without a `Debug/` subfolder
      on Visual Studio.
- [x] Add `tools/check_languages.py`. It builds Java (`mvn package -DskipTests`) and C (`c/build`), and
      compares every language's programs byte for byte with Python's. It then runs the TextTest suite for all
      9 versions and checks that, for each yatzy version, every test gets the same result in all three
      languages. On `main` today: helptext passes for *1 and *3 and fails for *2 (deliberate), and Chance fails
      everywhere because nothing is approved yet. All three languages agree.

### 6. Check everything ✅
- [x] Every language and version builds. `helptext` passes for *1 and *3 and fails for *2 (deliberate).
- [x] Using the full test suite from `with_tests`, all three yatzy1 versions pass all 16 tests.
- [x] yatzy2 and yatzy3 fail the same tests in every language (`tools/check_languages.py` on `with_tests`):
      - yatzy2 fails 11: Yatzy, Fours, Fives, Sixes (crashes), Twos, Pair, Twopairs, Threeofakind,
        Largestraight, Fullhouse, helptext.
      - yatzy3 fails 3: Yatzy (crash), Fives, Pair.

### 7. Recreate `with_tests` (local only, not pushed yet)
- [x] Create the branch again from the updated `main` (local branch `with_tests`, one commit on top of `main`).
- [x] Make `generate_all_testcases.py` work from any folder and safe to re-run. Regenerate the 15 test cases
      and approve them with TextTest against Python yatzy1. stdin and approved files are byte-identical to
      the old `with_tests`.
- [x] Carry the C approval tests over unchanged; they pass with the new C build. Add the same two tests in
      Python and Java. The per-roll output is identical in all three languages, apart from a final newline
      that ApprovalTests.cpp adds, and the combination scores agree.
- [ ] After step 8, rebase `with_tests` onto the final `main` and re-run `tools/check_languages.py`.
- [ ] Force-push `with_tests`, after confirming with Emily first.

### 8. Documentation ✅
- [x] Top-level README: the three languages, the starting tests, the command-line programs, installing
      TextTest, choosing a version with `-v`, and a maintainers' section (contract and check script).
      The `master` link (it was in `python/README.md`) is gone.
- [x] Per-language READMEs: Python (requirements, pytest), Java (rewritten: `mvn test`,
      `mvn package -DskipTests` and why), and a new one for C (CMake build in `c/build`, tests, coverage).
- [x] `yatzy_rules.md`: all 26 examples checked against yatzy1, and all agree. Added a note listing the
      category names the programs use (e.g. `twopairs` for "two pairs").
