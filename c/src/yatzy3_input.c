#include <stdlib.h>
#include <string.h>
#include "yatzy3.h"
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
    static const char* names[CATEGORY_COUNT];
    for (int i = 0; i < CATEGORY_COUNT; i++) {
        names[i] = CATEGORIES[i].name;
    }
    qsort(names, CATEGORY_COUNT, sizeof(names[0]), compare_names);
    *categories = names;
    return CATEGORY_COUNT;
}

static int lookup_category(const char* name) {
    for (int i = 0; i < CATEGORY_COUNT; i++) {
        if (strcmp(CATEGORIES[i].name, name) == 0) {
            return CATEGORIES[i].category;
        }
    }
    return -1;
}

static int parse_dice(char* dice_str, int dice[5]) {
    int count = 0;
    for (char* value = strtok(dice_str, ","); value != NULL; value = strtok(NULL, ",")) {
        char* end;
        long die = strtol(value, &end, 10);
        if (*end != '\0' || count == 5 || die < 1 || die > 6) {
            return PARSE_ERROR;
        }
        dice[count++] = (int) die;
    }
    return count == 5 ? PARSE_OK : PARSE_ERROR;
}

int parse_dice_and_category(const char* input, int dice[5], int* category, char** message) {
    (void) message;
    char* fields[2];
    int field_count = split_whitespace(input, fields, 2);
    int stored = field_count < 2 ? field_count : 2;
    int status = PARSE_ERROR;
    if (field_count == 2) {
        status = parse_dice(fields[0], dice);
        *category = lookup_category(fields[1]);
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
