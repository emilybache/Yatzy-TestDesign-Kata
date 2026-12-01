#include <stdarg.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include "text_utils.h"

int is_ascii_whitespace(char c) {
    return c == ' ' || c == '\t' || c == '\n' || c == '\r' || c == '\v' || c == '\f';
}

char* strip_whitespace(char* text) {
    while (is_ascii_whitespace(*text)) {
        text++;
    }
    size_t length = strlen(text);
    while (length > 0 && is_ascii_whitespace(text[length - 1])) {
        length--;
    }
    text[length] = '\0';
    return text;
}

int split_whitespace(const char* text, char** fields, int max_fields) {
    int count = 0;
    const char* p = text;
    while (*p != '\0') {
        while (is_ascii_whitespace(*p)) {
            p++;
        }
        if (*p == '\0') {
            break;
        }
        const char* start = p;
        while (*p != '\0' && !is_ascii_whitespace(*p)) {
            p++;
        }
        if (count < max_fields) {
            fields[count] = copy_string(start, (size_t) (p - start));
        }
        count++;
    }
    return count;
}

void free_fields(char** fields, int count) {
    for (int i = 0; i < count; i++) {
        free(fields[i]);
    }
}

char* copy_string(const char* text, size_t length) {
    char* copy = malloc(length + 1);
    memcpy(copy, text, length);
    copy[length] = '\0';
    return copy;
}

char* format_message(const char* format, ...) {
    va_list args;
    va_start(args, format);
    int length = vsnprintf(NULL, 0, format, args);
    va_end(args);

    char* message = malloc((size_t) length + 1);
    va_start(args, format);
    vsnprintf(message, (size_t) length + 1, format, args);
    va_end(args);
    return message;
}
