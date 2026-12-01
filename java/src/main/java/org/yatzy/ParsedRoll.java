package org.yatzy;

import java.util.List;

public record ParsedRoll(List<Integer> dice, String category) {
}
