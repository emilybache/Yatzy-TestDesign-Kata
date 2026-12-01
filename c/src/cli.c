/*
 * Adapts a Yatzy implementation for use on the command line with TextTest.
 *
 * It reads dice rolls from standard input, one per line, and prints the score for each one on standard output.
 * Error messages go to standard error. If '--help' or '-h' is given on the command line, it prints help text instead.
 *
 * The exact output format is specified in docs/cli-contract.md, and is the same for every language.
 * This file is linked with one Yatzy version (yatzyN.c and yatzyN_input.c) to make the program yatzyN_cli.
 */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#ifdef _WIN32
#include <fcntl.h>
#include <io.h>
#endif
#include "yatzy_cli.h"
#include "text_utils.h"

static void print_help(void) {
    printf("Yatzy calculator program.\n"
           "\n"
           "You should pass dice rolls to standard input, formatted as one roll of five dice followed by the category to score:\n"
           "\n"
           "1,2,3,4,5 <category>\n"
           "1,2,2,3,3 <category>\n"
           "\n"
           "where <category> should be one of:\n"
           "\n");
    const char* const* categories;
    int count = valid_categories(&categories);
    for (int i = 0; i < count; i++) {
        if (i > 0) {
            fputs(", ", stdout);
        }
        fputs(categories[i], stdout);
    }
    printf("\n"
           "\n"
           "This program will then print the calculated score to standard output, and any error messages to standard error.\n");
}

/* Reads one line, split on '\n' only, and returns it malloc'd without the '\n'. Returns NULL at the end of input. */
static char* read_line(FILE* in) {
    size_t capacity = 64;
    size_t length = 0;
    char* line = malloc(capacity);
    int c;
    while ((c = fgetc(in)) != EOF && c != '\n') {
        if (length + 1 == capacity) {
            capacity *= 2;
            line = realloc(line, capacity);
        }
        line[length++] = (char) c;
    }
    if (c == EOF && length == 0) {
        free(line);
        return NULL;
    }
    line[length] = '\0';
    return line;
}

static void process_line(const char* input) {
    int dice[5];
    int category = -1;
    char* message = NULL;
    int status = parse_dice_and_category(input, dice, &category, &message);
    int result = 0;
    if (status == PARSE_OK) {
        result = score_roll(dice, category);
        if (result < 0) {
            status = PARSE_ERROR;
        }
    }

    if (status == PARSE_OK) {
        printf("[%s] %d\n", input, result);
    } else if (status == PARSE_INVALID_INPUT) {
        fprintf(stderr, "ERROR in input '%s': %s\n", input, message);
        printf("[%s] BAD_INPUT\n", input);
    } else {
        fprintf(stderr, "ERROR in input '%s': unexpected error\n", input);
        printf("[%s] CRASH\n", input);
    }
    free(message);
}

int main(int argc, char* argv[]) {
#ifdef _WIN32
    /* keep '\r' in the input, and write '\n' rather than '\r\n' */
    _setmode(_fileno(stdin), _O_BINARY);
    _setmode(_fileno(stdout), _O_BINARY);
    _setmode(_fileno(stderr), _O_BINARY);
#endif
    for (int i = 1; i < argc; i++) {
        if (strcmp(argv[i], "--help") == 0 || strcmp(argv[i], "-h") == 0) {
            print_help();
            return 0;
        }
    }

    char* line;
    while ((line = read_line(stdin)) != NULL) {
        process_line(strip_whitespace(line));
        free(line);
    }
    return 0;
}
