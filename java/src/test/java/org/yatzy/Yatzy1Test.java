package org.yatzy;

import org.approvaltests.Approvals;
import org.junit.jupiter.api.Test;

import java.util.List;

/**
 * A starting point for approval tests of Yatzy1, using ApprovalTests.Java.
 * <p>
 * Run with: mvn test
 * The first run fails, because nothing is approved yet. Check the received file, then approve it
 * by renaming it from '.received.txt' to '.approved.txt'.
 */
class Yatzy1Test {

    private final Yatzy1 yatzy = new Yatzy1();

    private String printScores(List<List<Integer>> rolls, List<String> categories) {
        StringBuilder result = new StringBuilder();
        for (List<Integer> dice : rolls) {
            result.append("Roll ").append(dice).append("\n");
            for (String category : categories) {
                result.append("   ").append(category).append(": ").append(yatzy.score(dice, category)).append("\n");
            }
            result.append("\n");
        }
        return result.toString();
    }

    @Test
    void yatzyCategories() {
        List<List<Integer>> rolls = List.of(
                List.of(2, 3, 4, 5, 1),
                List.of(4, 3, 4, 5, 1)
        );
        List<String> categories = List.of("chance"); // TODO: the other categories
        Approvals.verify(printScores(rolls, categories));
    }
}
