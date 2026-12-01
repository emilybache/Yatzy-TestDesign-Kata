#ifndef YATZY_CLI_H
#define YATZY_CLI_H

/* The functions each Yatzy version (yatzyN_input.c) provides for the command-line program, cli.c.
 * See docs/cli-contract.md for how the command-line program must behave. */

#define PARSE_OK 0
#define PARSE_INVALID_INPUT 1 /* a validation error: *message is set to a malloc'd message, which the caller frees */
#define PARSE_ERROR 2         /* any other failure; reported as a crash */

/* Sets *categories to the valid category names, in the order the help text lists them,
 * and returns how many there are. */
int valid_categories(const char* const** categories);

/* Parses one stripped input line. On success, fills in dice and category and returns PARSE_OK. */
int parse_dice_and_category(const char* input, int dice[5], int* category, char** message);

/* Returns the score of the dice in the category, or a negative number if scoring failed. */
int score_roll(int dice[5], int category);

#endif //YATZY_CLI_H
