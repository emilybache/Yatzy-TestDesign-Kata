package org.yatzy;

/**
 * Thrown by an implementation's input checks when an input line is malformed.
 * <p>
 * The command-line adapter reports it as BAD_INPUT, together with the message.
 * Any other exception is reported as CRASH. See docs/cli-contract.md.
 */
public class InvalidInputException extends RuntimeException {
    public InvalidInputException(String message) {
        super(message);
    }
}
