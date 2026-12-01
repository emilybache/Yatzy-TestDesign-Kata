package org.yatzy.cli;

import org.yatzy.Yatzy1;

import java.io.IOException;

public class CliAdapterYatzy1 {

    public static void main(String[] args) throws IOException {
        CliAdapter.main(args, new Yatzy1());
    }
}
