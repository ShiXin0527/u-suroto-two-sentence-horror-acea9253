#!/usr/bin/env python3
"""make.fun bounty entry: Two-Sentence Horror.

Two sentences. That is all the horror you need.
The first one sets the trap; the second one closes it.
"""

HORROR = (
    "The smart speaker said goodnight in a voice I had never taught it. "
    "Then it said goodnight again, from inside the walls — in my voice."
)


def horror():
    """Return the two-sentence horror story."""
    return HORROR


def main():
    print(horror())


if __name__ == "__main__":
    main()
