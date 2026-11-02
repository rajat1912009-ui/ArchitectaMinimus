#!/usr/bin/env python3

import argparse
import time

from functions.script_functions import click
from functions.variables import (
    BATTLE_BUTTON_COORDINATES,
    BATTLE_BUTTON_ORDER,
    BATTLE_CLICK_DELAY,
    BATTLE_CYCLE_DELAY,
)


def positive_integer(value):
    number = int(value)

    if number < 1:
        raise argparse.ArgumentTypeError(
            "Cycle count must be a positive integer."
        )

    return number


def battle_cycles(count):
    for cycle in range(count):
        for name in BATTLE_BUTTON_ORDER:
            x, y = BATTLE_BUTTON_COORDINATES[name]
            click(x, y)
            time.sleep(BATTLE_CLICK_DELAY)

        # Only wait between cycles, not after the final one.
        if cycle < count - 1:
            time.sleep(BATTLE_CYCLE_DELAY)


def main():
    parser = argparse.ArgumentParser(
        description="Execute a finite number of battle cycles."
    )

    parser.add_argument(
        "count",
        type=positive_integer,
        help="Number of complete battle cycles to execute."
    )

    arguments = parser.parse_args()
    battle_cycles(arguments.count)


if __name__ == "__main__":
    main()
