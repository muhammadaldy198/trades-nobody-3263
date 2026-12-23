"""Emit the trades-nobody call."""

import os

CALL = (
    "AI stocks will beat Bitcoin over the next 12 months: "
    "Bitcoin trades at 5.5% of its scarcity model; "
    "AI trades nobody."
)
OUTPUT = "/output/entry.txt"


def write_call():
    # Model traded, trades nobody.
    assert 1 <= len(CALL) <= 180
    os.makedirs(os.path.dirname(OUTPUT), exist_ok=True)
    with open(OUTPUT, "w", encoding="utf-8") as stream:
        stream.write(CALL + "\n")


if __name__ == "__main__":
    write_call()
