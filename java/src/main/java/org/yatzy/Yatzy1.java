package org.yatzy;

import java.math.BigInteger;
import java.util.ArrayList;
import java.util.Arrays;
import java.util.List;
import java.util.Map;
import java.util.TreeMap;
import java.util.function.Function;
import java.util.regex.Pattern;

public class Yatzy1 implements YatzyCalculator {

    private static final Pattern WHITESPACE = Pattern.compile("[ \\t\\n\\r\\u000B\\f]+");
    private static final Pattern WHOLE_NUMBER = Pattern.compile("[+-]?[0-9]+");
    private static final BigInteger LOWEST_DIE = BigInteger.ONE;
    private static final BigInteger HIGHEST_DIE = BigInteger.valueOf(6);

    private static final Map<String, Function<List<Integer>, Integer>> CATEGORIES = new TreeMap<>();

    static {
        CATEGORIES.put("chance", Yatzy1::chance);
        CATEGORIES.put("yatzy", Yatzy1::yatzy);
        CATEGORIES.put("ones", Yatzy1::ones);
        CATEGORIES.put("twos", Yatzy1::twos);
        CATEGORIES.put("threes", Yatzy1::threes);
        CATEGORIES.put("fours", Yatzy1::fours);
        CATEGORIES.put("fives", Yatzy1::fives);
        CATEGORIES.put("sixes", Yatzy1::sixes);
        CATEGORIES.put("pair", Yatzy1::pair);
        CATEGORIES.put("threeofakind", Yatzy1::threeOfAKind);
        CATEGORIES.put("fourofakind", Yatzy1::fourOfAKind);
        CATEGORIES.put("smallstraight", Yatzy1::smallStraight);
        CATEGORIES.put("largestraight", Yatzy1::largeStraight);
        CATEGORIES.put("twopairs", Yatzy1::twoPairs);
        CATEGORIES.put("fullhouse", Yatzy1::fullHouse);
    }

    @Override
    public List<String> validCategories() {
        return new ArrayList<>(CATEGORIES.keySet());
    }

    @Override
    public ParsedRoll parseDiceAndCategory(String input) {
        String[] fields = input.isEmpty() ? new String[0] : WHITESPACE.split(input);
        if (fields.length != 2) {
            throw new InvalidInputException("Input should contain a space separating dice and category");
        }
        return new ParsedRoll(parseDice(fields[0]), validateCategory(fields[1]));
    }

    private static String validateCategory(String category) {
        if (!CATEGORIES.containsKey(category)) {
            throw new InvalidInputException("Unknown category: " + category);
        }
        return category;
    }

    private static List<Integer> parseDice(String diceString) {
        List<String> values = Arrays.asList(diceString.split(",", -1));
        if (!values.stream().allMatch(value -> WHOLE_NUMBER.matcher(value).matches())) {
            throw new InvalidInputException("Dice values must be whole numbers: " + diceString);
        }
        if (values.size() != 5) {
            throw new InvalidInputException("Wrong number of dice. Expected 5, got " + values.size());
        }
        List<String> outsideRange = values.stream().filter(value -> !isLegalDie(value)).toList();
        if (!outsideRange.isEmpty()) {
            throw new InvalidInputException("Illegal dice values: " + String.join(", ", outsideRange));
        }
        return values.stream().map(Integer::parseInt).toList();
    }

    private static boolean isLegalDie(String value) {
        BigInteger die = new BigInteger(value);
        return die.compareTo(LOWEST_DIE) >= 0 && die.compareTo(HIGHEST_DIE) <= 0;
    }

    @Override
    public int score(List<Integer> dice, String category) {
        return CATEGORIES.get(category).apply(dice);
    }

    private static int[] frequencies(List<Integer> dice) {
        int[] frequencies = new int[7];
        for (int die : dice) {
            frequencies[die]++;
        }
        return frequencies;
    }

    private static int sum(List<Integer> dice) {
        return dice.stream().mapToInt(Integer::intValue).sum();
    }

    static int chance(List<Integer> dice) {
        return sum(dice);
    }

    static int yatzy(List<Integer> dice) {
        return Arrays.stream(frequencies(dice)).anyMatch(count -> count == 5) ? 50 : 0;
    }

    private static int numberFrequency(List<Integer> dice, int number) {
        return frequencies(dice)[number] * number;
    }

    static int ones(List<Integer> dice) {
        return numberFrequency(dice, 1);
    }

    static int twos(List<Integer> dice) {
        return numberFrequency(dice, 2);
    }

    static int threes(List<Integer> dice) {
        return numberFrequency(dice, 3);
    }

    static int fours(List<Integer> dice) {
        return numberFrequency(dice, 4);
    }

    static int fives(List<Integer> dice) {
        return numberFrequency(dice, 5);
    }

    static int sixes(List<Integer> dice) {
        return numberFrequency(dice, 6);
    }

    private static int nOfAKind(List<Integer> dice, int n) {
        int[] frequencies = frequencies(dice);
        for (int i = 6; i >= 1; i--) {
            if (frequencies[i] >= n) {
                return i * n;
            }
        }
        return 0;
    }

    static int pair(List<Integer> dice) {
        return nOfAKind(dice, 2);
    }

    static int threeOfAKind(List<Integer> dice) {
        return nOfAKind(dice, 3);
    }

    static int fourOfAKind(List<Integer> dice) {
        return nOfAKind(dice, 4);
    }

    private static boolean isStraight(int[] frequencies) {
        return Arrays.stream(frequencies).filter(count -> count == 1).count() == 5;
    }

    static int smallStraight(List<Integer> dice) {
        int[] frequencies = frequencies(dice);
        if (isStraight(frequencies) && frequencies[6] == 0) {
            return sum(dice);
        }
        return 0;
    }

    static int largeStraight(List<Integer> dice) {
        int[] frequencies = frequencies(dice);
        if (isStraight(frequencies) && frequencies[1] == 0) {
            return sum(dice);
        }
        return 0;
    }

    static int twoPairs(List<Integer> dice) {
        int[] frequencies = frequencies(dice);
        int score = 0;
        if (Arrays.stream(frequencies).filter(count -> count >= 2).count() == 2) {
            for (int i = 6; i >= 1; i--) {
                if (frequencies[i] >= 2) {
                    score += i * 2;
                }
            }
        }
        return score;
    }

    static int fullHouse(List<Integer> dice) {
        int[] frequencies = frequencies(dice);
        boolean hasThree = Arrays.stream(frequencies).anyMatch(count -> count == 3);
        boolean hasTwo = Arrays.stream(frequencies).anyMatch(count -> count == 2);
        if (hasThree && hasTwo) {
            return sum(dice);
        }
        return 0;
    }
}
