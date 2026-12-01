package org.yatzy.cli;

import org.yatzy.Yatzy3;

import java.io.IOException;

public class CliAdapterYatzy3 {

    public static void main(String[] args) throws IOException {
        CliAdapter.main(args, new Yatzy3());
    }
}
