#!/usr/bin/env python3
"""
Checks that every language version of the kata behaves the same, as docs/cli-contract.md requires.

1. Builds the Java and C versions (skip with --no-build).
2. Runs each language's command-line program for yatzy1, yatzy2 and yatzy3 and compares stdout, stderr and
   exit code, byte for byte, with the Python program for the same version. The input is the help text,
   every valid input line (all 252 rolls x 15 categories), and for yatzy1 also a set of malformed lines.
3. Runs the TextTest suite for every version (py1..3, java1..3, c1..3) and checks that, for each yatzy
   version, every test gets the same result in all three languages. Skipped if TextTest isn't installed.

Usage: python tools/check_languages.py [--no-build]
"""
import argparse
import itertools
import os
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
LANGUAGES = ("python", "java", "c")
VERSIONS = (1, 2, 3)
VERSION_PREFIX = {"python": "py", "java": "java", "c": "c"}

CATEGORIES = ["chance", "yatzy", "ones", "twos", "threes", "fours", "fives", "sixes", "pair",
              "threeofakind", "fourofakind", "smallstraight", "largestraight", "twopairs", "fullhouse"]
ROLLS = list(itertools.combinations_with_replacement(range(1, 7), 5))
VALID_LINES = "".join(f"{','.join(map(str, roll))} {category}\n" for category in CATEGORIES for roll in ROLLS)
# also some unsorted rolls, so nothing can depend on the dice being in order
VALID_LINES += "".join(f"6,1,5,2,4 {category}\n3,3,6,3,6 {category}\n" for category in CATEGORIES)

MALFORMED_LINES = "".join(line + "\n" for line in [
    "", "1,2,3,4,5", "1,2,3,4,5 chance extra", "x,2,3,4,5 chance", "+1,2,3,4,5 chance", "-0,2,3,4,5 chance",
    "1,2,3 chance", "1,2,3,4,5,6 chance", "0,2,3,4,7 chance", "07,2,3,4,5 chance", "1,2,3,4,5 bogus",
    "1,2,3 bogus", "1_0,2,3,4,5 chance", "99999999999999999999,2,3,4,0 chance", "٣,2,3,4,5 chance",
    "1,2,3,4, chance", ",,,, chance", "  1,2,3,4,5 \t chance  ", "1,2,3,4,5 chance\r",
    "1,2,3,4,5 chance", " 1,2,3,4,5 chance", "1,2,3,4,5 Chance", "1,2,3,4,5 chänce",
]) + "\n\n3,3,3,3,3 yatzy"  # blank lines, and a last line without '\n'


def run_checked(command, cwd):
    print(f"$ {' '.join(command)}", flush=True)
    subprocess.run(command, cwd=cwd, check=True)


def build():
    mvn = shutil.which("mvn") or shutil.which("mvn.cmd")
    run_checked([mvn, "-q", "-B", "package", "-DskipTests"], cwd=REPO / "java")
    run_checked(["cmake", "-S", "c", "-B", "c/build"], cwd=REPO)
    run_checked(["cmake", "--build", "c/build"], cwd=REPO)


def command_line_program(language, version):
    if language == "python":
        return [sys.executable, str(REPO / "python" / f"texttest_adapter_yatzy{version}.py")]
    if language == "java":
        return ["java", "-cp", str(REPO / "java" / "target" / "yatzy.jar"), f"org.yatzy.cli.CliAdapterYatzy{version}"]
    return [str(REPO / "c" / "build" / "bin" / f"yatzy{version}_cli")]


def run_program(language, version, args, stdin):
    result = subprocess.run(command_line_program(language, version) + args,
                            input=stdin.encode("utf-8"), capture_output=True)
    return result.returncode, result.stdout, result.stderr


def report_difference(language, expected, actual):
    if expected[0] != actual[0]:
        print(f"      exit code: python {expected[0]}, {language} {actual[0]}")
    for stream, expected_output, actual_output in (("stdout", expected[1], actual[1]),
                                                   ("stderr", expected[2], actual[2])):
        differences = [(e, a) for e, a in itertools.zip_longest(expected_output.split(b"\n"),
                                                                actual_output.split(b"\n")) if e != a]
        if differences:
            print(f"      {stream}: {len(differences)} differing lines, the first ones are:")
            for e, a in differences[:5]:
                print(f"         python: {e!r}\n         {language:>6}: {a!r}")


def compare_with_python():
    print("\nComparing each language's command-line programs with Python's:")
    failures = 0
    for version in VERSIONS:
        cases = [("help (--help)", ["--help"], ""), ("help (-h)", ["-h"], ""), ("valid lines", [], VALID_LINES)]
        if version == 1:
            cases.append(("malformed lines", [], MALFORMED_LINES))
        for name, args, stdin in cases:
            expected = run_program("python", version, args, stdin)
            for language in LANGUAGES[1:]:
                actual = run_program(language, version, args, stdin)
                if actual == expected:
                    print(f"   yatzy{version} {language} {name}: identical")
                else:
                    failures += 1
                    print(f"   yatzy{version} {language} {name}: DIFFERENT")
                    report_difference(language, expected, actual)
    return failures


def run_texttest(texttest, version_name, temp_dir):
    environment = dict(os.environ, TEXTTEST_HOME=str(REPO), TEXTTEST_TMP=temp_dir)
    result = subprocess.run([texttest, "-con", "-v", version_name], cwd=REPO, env=environment,
                            stdin=subprocess.DEVNULL, capture_output=True, text=True)
    outcomes = dict(re.findall(r"^S: Yatzy\.\S+ test-case (\S+) (succeeded|FAILED)", result.stdout, re.MULTILINE))
    if not outcomes:
        print(result.stdout + result.stderr)
    return outcomes


def compare_texttest_results():
    texttest = shutil.which("texttest")
    if not texttest:
        print("\nTextTest isn't installed, so the TextTest suite was not run.")
        return 0
    print("\nRunning the TextTest suite for every version:")
    failures = 0
    with tempfile.TemporaryDirectory() as temp_dir:
        for version in VERSIONS:
            results = {language: run_texttest(texttest, f"{VERSION_PREFIX[language]}{version}", temp_dir)
                       for language in LANGUAGES}
            for language, outcomes in results.items():
                summary = ", ".join(f"{test} {outcome}" for test, outcome in sorted(outcomes.items()))
                print(f"   {VERSION_PREFIX[language]}{version}: {summary or 'NO RESULTS'}")
            if not results["python"] or any(outcomes != results["python"] for outcomes in results.values()):
                failures += 1
                print(f"   yatzy{version}: the languages DIFFER")
    return failures


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--no-build", action="store_true", help="don't build the Java and C versions first")
    args = parser.parse_args()
    if not args.no_build:
        build()
    failures = compare_with_python() + compare_texttest_results()
    print("\nAll languages behave the same." if failures == 0 else f"\n{failures} check(s) failed.")
    return 1 if failures else 0


if __name__ == "__main__":
    sys.exit(main())
