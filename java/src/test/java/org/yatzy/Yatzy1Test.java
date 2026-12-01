package org.yatzy;

import org.approvaltests.Approvals;
import org.approvaltests.combinations.CombinationApprovals;
import org.junit.jupiter.api.Test;

import java.util.LinkedHashMap;
import java.util.List;
import java.util.Map;

/**
 * Approval tests of Yatzy1, using ApprovalTests.Java.
 * <p>
 * Run with: mvn test
 */
class Yatzy1Test {

    private static final List<List<Integer>> ROLLS = List.of(
            List.of(2, 3, 4, 5, 1),
            List.of(4, 3, 4, 5, 1),
            List.of(3, 3, 3, 3, 3),
            List.of(2, 2, 1, 1, 1),
            List.of(2, 6, 5, 6, 5),
            List.of(2, 6, 5, 3, 4)
    );

    private static final Map<String, String> CATEGORY_NAMES = new LinkedHashMap<>();

    static {
        CATEGORY_NAMES.put("chance", "Chance");
        CATEGORY_NAMES.put("yatzy", "Yatzy");
        CATEGORY_NAMES.put("ones", "Ones");
        CATEGORY_NAMES.put("twos", "Twos");
        CATEGORY_NAMES.put("threes", "Threes");
        CATEGORY_NAMES.put("fours", "Fours");
        CATEGORY_NAMES.put("fives", "Fives");
        CATEGORY_NAMES.put("sixes", "Sixes");
        CATEGORY_NAMES.put("pair", "Pair");
        CATEGORY_NAMES.put("twopairs", "Two Pairs");
        CATEGORY_NAMES.put("threeofakind", "Three of a kind");
        CATEGORY_NAMES.put("fourofakind", "Four of a kind");
        CATEGORY_NAMES.put("smallstraight", "Small Straight");
        CATEGORY_NAMES.put("largestraight", "Large Straight");
        CATEGORY_NAMES.put("fullhouse", "Full House");
    }

    private final Yatzy1 yatzy = new Yatzy1();

    private String printScores(List<List<Integer>> rolls) {
        StringBuilder result = new StringBuilder();
        for (List<Integer> dice : rolls) {
            result.append("Roll ").append(dice).append("\n");
            CATEGORY_NAMES.forEach((category, name) ->
                    result.append("   ").append(name).append(": ").append(yatzy.score(dice, category)).append("\n"));
            result.append("\n");
        }
        return result.toString();
    }

    @Test
    void yatzyCategories() {
        Approvals.verify(printScores(ROLLS));
    }

    @Test
    @SuppressWarnings("unchecked")
    void yatzyCategoriesCombinations() {
        List<Integer>[] rolls = ROLLS.toArray(new List[0]);
        String[] categories = CATEGORY_NAMES.keySet().toArray(new String[0]);
        CombinationApprovals.verifyAllCombinations(yatzy::score, rolls, categories);
    }
}
