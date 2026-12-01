package org.yatzy.cli;

import org.yatzy.InvalidInputException;
import org.yatzy.ParsedRoll;
import org.yatzy.YatzyCalculator;

import java.io.IOException;
import java.io.InputStream;
import java.io.OutputStream;
import java.io.OutputStreamWriter;
import java.io.PrintWriter;
import java.nio.charset.StandardCharsets;
import java.util.ArrayList;
import java.util.Arrays;
import java.util.List;

/**
 * Adapts a Yatzy implementation for use on the command line with TextTest.
 * <p>
 * It reads dice rolls from standard input, one per line, and prints the score for each one on standard output.
 * Error messages go to standard error. If '--help' or '-h' is given on the command line, it prints help text instead.
 * <p>
 * The exact output format is specified in docs/cli-contract.md, and is the same for every language.
 */
public class CliAdapter {

    private static final String HELP_TEXT = """
            Yatzy calculator program.

            You should pass dice rolls to standard input, formatted as one roll of five dice followed by the category to score:

            1,2,3,4,5 <category>
            1,2,2,3,3 <category>

            where <category> should be one of:

            %s

            This program will then print the calculated score to standard output, and any error messages to standard error.
            """;

    private static final String ASCII_WHITESPACE = " \t\n\r\u000B\f";

    public static void main(String[] args, YatzyCalculator yatzy) throws IOException {
        run(args, yatzy, System.in, System.out, System.err);
    }

    public static void run(String[] args, YatzyCalculator yatzy,
                           InputStream in, OutputStream out, OutputStream err) throws IOException {
        PrintWriter stdout = writer(out);
        PrintWriter stderr = writer(err);
        try {
            List<String> argList = Arrays.asList(args);
            if (argList.contains("--help") || argList.contains("-h")) {
                stdout.print(HELP_TEXT.formatted(String.join(", ", yatzy.validCategories())));
                return;
            }

            for (String line : readLines(in)) {
                String input = strip(line);
                String result;
                try {
                    ParsedRoll roll = yatzy.parseDiceAndCategory(input);
                    result = String.valueOf(yatzy.score(roll.dice(), roll.category()));
                } catch (InvalidInputException e) {
                    stderr.print("ERROR in input '" + input + "': " + e.getMessage() + "\n");
                    result = "BAD_INPUT";
                } catch (Exception e) {
                    stderr.print("ERROR in input '" + input + "': unexpected error\n");
                    result = "CRASH";
                }
                stdout.print("[" + input + "] " + result + "\n");
            }
        } finally {
            stdout.flush();
            stderr.flush();
        }
    }

    private static PrintWriter writer(OutputStream stream) {
        return new PrintWriter(new OutputStreamWriter(stream, StandardCharsets.UTF_8));
    }

    /**
     * Splits the input on '\n' only, so that a '\r' stays part of its line, like it does in the Python version.
     */
    private static List<String> readLines(InputStream in) throws IOException {
        String text = new String(in.readAllBytes(), StandardCharsets.UTF_8);
        List<String> lines = new ArrayList<>(Arrays.asList(text.split("\n", -1)));
        int last = lines.size() - 1;
        if (lines.get(last).isEmpty()) {
            lines.remove(last); // what follows the final '\n' (or empty input) is not a line
        }
        return lines;
    }

    private static String strip(String line) {
        int start = 0;
        int end = line.length();
        while (start < end && ASCII_WHITESPACE.indexOf(line.charAt(start)) >= 0) {
            start++;
        }
        while (end > start && ASCII_WHITESPACE.indexOf(line.charAt(end - 1)) >= 0) {
            end--;
        }
        return line.substring(start, end);
    }
}
