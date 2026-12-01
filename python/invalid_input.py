class InvalidInput(Exception):
    """
    Raised by an implementation's input checks when an input line is malformed.

    The command-line adapter reports it as BAD_INPUT, together with the message.
    Any other exception is reported as CRASH. See docs/cli-contract.md.
    """
