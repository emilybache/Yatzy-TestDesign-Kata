#ifndef TEXT_UTILS_H
#define TEXT_UTILS_H

#include <stddef.h>

/* Text helpers for the command-line programs. "Whitespace" means ASCII whitespace only,
 * as docs/cli-contract.md requires. */

int is_ascii_whitespace(char c);

/* Removes leading and trailing whitespace in place, and returns the start of the stripped text. */
char* strip_whitespace(char* text);

/* Splits text into whitespace-separated fields. Stores the first max_fields fields in fields
 * (each one malloc'd; free them with free_fields) and returns the total number of fields found. */
int split_whitespace(const char* text, char** fields, int max_fields);
void free_fields(char** fields, int count);

/* Returns a malloc'd copy of the first length characters of text. */
char* copy_string(const char* text, size_t length);

/* Returns a malloc'd string formatted like printf. */
char* format_message(const char* format, ...);

#endif //TEXT_UTILS_H
