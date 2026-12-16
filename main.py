"""Write the 3 A.M. cat text to /output/entry.txt.

Mechanism: an inheritance receipt chain. At an exact minute
the cat has already rewritten the human's will, allocated the
house to itself and the sunny room to the human's plants, and
left only the couch to be decided at dawn. The cat is the
estate planner; the human learns of it by text, like any
other beneficiary. Pure standard library, deterministic.
"""

import os

LINE = (
    "3:21am I updated your will: the house is mine, "
    "your plants get the sunny room, couch decided at dawn."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")


if __name__ == "__main__":
    main()
