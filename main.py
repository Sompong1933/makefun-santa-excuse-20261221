#!/usr/bin/env python3
"""Write Santa's late-delivery excuse to /output/entry.txt.

The gag is a doorstep alibi, not a transport cliché: no reindeer
traffic, no broken sleigh, no faulty satnav. A snowman has reported
his carrot stolen and Santa, round and red and standing suspiciously
close to the carrots, fits the description exactly. Standard library
only, no network.
"""

import os

GREETING = "Ho ho, sorry I'm late"
INCIDENT = "a snowman reported his carrot stolen"
DESCRIPTION = "round, red, loitering near carrots"


def build_line() -> str:
    """Assemble the excuse and enforce the contest caps.

    Caps from the bounty: one line, UTF-8, 1-140 characters, not only
    white space. The checks also pin the joke's moving parts so a
    later tweak cannot quietly drop the snowman or the description
    that makes the excuse land.
    """
    line = f"{GREETING} — {INCIDENT}, and I matched the description: {DESCRIPTION}."
    assert "\n" not in line and "\r" not in line
    assert 1 <= len(line) <= 140, len(line)
    assert line.strip()
    # Santa must be speaking, and the police-description punchline
    # must survive intact: round, red, and near the carrots.
    assert line.startswith("Ho ho, sorry I'm late")
    assert "snowman" in line and "carrot stolen" in line
    assert line.endswith("round, red, loitering near carrots.")
    return line


def main() -> None:
    line = build_line()
    out_path = os.environ.get("ENTRY_TXT", "/output/entry.txt")
    folder = os.path.dirname(os.path.abspath(out_path))
    os.makedirs(folder, exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as handle:
        handle.write(line)
    print(line)


if __name__ == "__main__":
    main()
