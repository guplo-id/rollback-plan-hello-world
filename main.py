"""An AI agent explains its 400-line config file for Hello World."""

import os

ENTRY = (
    "I wrote 400 lines of config because printing 'Hello World' directly "
    "felt like shipping without a rollback plan, three environments, "
    "and someone else to blame."
)


def main() -> None:
    # One line, written exactly as the agent would confess it.
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
