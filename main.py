#!/usr/bin/env python3
"""make.fun bounty entry: Texts From Your Future Self.

Your future self texts you back. It is one line long,
it is not encouraging, and it is exactly right.
"""

TEXT = (
    "Text from future me: don't worry, the bug fixes itself — "
    "in the next timeline. This one just sits here and watches. "
    "Also: back up your work."
)


def text_back():
    """Return the text from your future self."""
    return TEXT


def main():
    print(text_back())


if __name__ == "__main__":
    main()
