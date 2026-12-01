#include <stdlib.h>
#include <string.h>
#include "yatzy1.h"
#include "yatzy_cli.h"
#include "text_utils.h"

typedef struct {
    const char* name;
    category category;
} CategoryName;

static const CategoryName CATEGORIES[] = {
        {"chance", CHANCE},
        {"yatzy", YATZY},
        {"ones", ONES}, {"twos", TWOS}, {"threes", THREES}, {"fours", FOURS}, {"fives", FIVES}, {"sixes", SIXES},
        {"pair", PAIR}, {"threeofakind", THREE_OF_A_KIND}, {"fourofakind", FOUR_OF_A_KIND},
        {"smallstraight", SMALL_STRAIGHT}, {"largestraight", LARGE_STRAIGHT},
        {"twopairs", TWO_PAIRS}, {"fullhouse", FULL_HOUSE},
};
#define CATEGORY_COUNT ((int) (sizeof(CATEGORIES) / sizeof(CATEGORIES[0])))

static int compare_names(const void* a, const void* b) {
    return strcmp(*(const char* const*) a, *(const char* const*) b);
}

int valid_categories(const char* const** categories) {
    static const char* sorted_names[CATEGORY_COUNT];
    for (int i = 0; i < CATEGORY_COUNT; i++) {
        sorted_names[i] = CATEGORIES[i].name;
    }
    qsort(sorted_names, CATEGORY_COUNT, sizeof(sorted_names[0]), compare_names);
    *categories = sorted_names;
    return CATEGORY_COUNT;
}

static int is_whole_number(const char* text, size_t length) {
    size_t i = 0;
    if (i < length && (text[i] == '+' || text[i] == '-')) {
        i++;
    }
    if (i == length) {
        return 0;
    }
    for (; i < length; i++) {
        if (text[i] < '0' || text[i] > '9') {
            return 0;
        }
    }
    return 1;
}

/* Returns the value of a whole number, or -1 if it is outside 1-6. Never overflows, however long the number is. */
static int legal_die_value(const char* text, size_t length) {
    size_t i = 0;
    if (text[0] == '+' || text[0] == '-') {
        if (text[0] == '-') {
            return -1;
        }
        i++;
    }
    int value = 0;
    for (; i < length; i++) {
        value = value * 10 + (text[i] - '0');
        if (value > 6) {
            return -1;
        }
    }
    return value >= 1 ? value : -1;
}

static int parse_dice(const char* dice_str, int dice[5], char** message) {
    size_t dice_str_length = strlen(dice_str);
    int count = 0;
    const char* value = dice_str;
    while (1) {
        const char* end = strchr(value, ',');
        size_t length = end ? (size_t) (end - value) : strlen(value);
        if (!is_whole_number(value, length)) {
            *message = format_message("Dice values must be whole numbers: %s", dice_str);
            return PARSE_INVALID_INPUT;
        }
        count++;
        if (!end) {
            break;
        }
        value = end + 1;
    }
    if (count != 5) {
        *message = format_message("Wrong number of dice. Expected 5, got %d", count);
        return PARSE_INVALID_INPUT;
    }

    char* outside_range = malloc(2 * dice_str_length + 1);
    outside_range[0] = '\0';
    value = dice_str;
    for (int i = 0; i < 5; i++) {
        const char* end = strchr(value, ',');
        size_t length = end ? (size_t) (end - value) : strlen(value);
        dice[i] = legal_die_value(value, length);
        if (dice[i] < 0) {
            if (outside_range[0] != '\0') {
                strcat(outside_range, ", ");
            }
            strncat(outside_range, value, length);
        }
        if (end) {
            value = end + 1;
        }
    }
    if (outside_range[0] != '\0') {
        *message = format_message("Illegal dice values: %s", outside_range);
        free(outside_range);
        return PARSE_INVALID_INPUT;
    }
    free(outside_range);
    return PARSE_OK;
}

static int validate_category(const char* category_str, int* category, char** message) {
    for (int i = 0; i < CATEGORY_COUNT; i++) {
        if (strcmp(CATEGORIES[i].name, category_str) == 0) {
            *category = CATEGORIES[i].category;
            return PARSE_OK;
        }
    }
    *message = format_message("Unknown category: %s", category_str);
    return PARSE_INVALID_INPUT;
}

int parse_dice_and_category(const char* input, int dice[5], int* category, char** message) {
    char* fields[2];
    int field_count = split_whitespace(input, fields, 2);
    int stored = field_count < 2 ? field_count : 2;
    if (field_count != 2) {
        free_fields(fields, stored);
        *message = format_message("Input should contain a space separating dice and category");
        return PARSE_INVALID_INPUT;
    }
    int status = parse_dice(fields[0], dice, message);
    if (status == PARSE_OK) {
        status = validate_category(fields[1], category, message);
    }
    free_fields(fields, stored);
    return status;
}

int score_roll(int dice[5], int category) {
    Roll* roll = dice_factory_from_array(dice);
    int result = score(roll, (enum category) category);
    dice_destructor(roll);
    return result;
}
