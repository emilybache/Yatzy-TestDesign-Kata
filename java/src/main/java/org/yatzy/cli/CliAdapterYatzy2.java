package org.yatzy.cli;

import org.yatzy.Yatzy2;

import java.io.IOException;

public class CliAdapterYatzy2 {

    public static void main(String[] args) throws IOException {
        CliAdapter.main(args, new Yatzy2());
    }
}
