package org.yatzy;

import java.util.List;

public interface YatzyCalculator {

    List<String> validCategories();

    ParsedRoll parseDiceAndCategory(String input);

    int score(List<Integer> dice, String category);
}
