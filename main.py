#!/usr/bin/env python3
"""Entry for make.fun bounty: Texts From Your Future Self

A tiny one-liner joke program. Run it and it prints the joke.
"""

JOKE = "Future me just texted: stop reading this joke and go fix the bug — past me already knew, and future me is still waiting."


def tell_joke():
    """Return the one-line joke for this bounty."""
    return JOKE


def main():
    print(tell_joke())


if __name__ == "__main__":
    main()
