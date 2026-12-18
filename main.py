# SPDX-License-Identifier: MIT
"""Cat's Out-of-Office entry: writes one auto-reply line to /output/entry.txt."""

import os

# The joke escalates in cat logic: sit on the urgent, shove the rest
# off the desk, and answer everything at zoomies o'clock.
LINE = (
    "Out of office: my human is on vacation and left me in charge — "
    "urgent emails will be sat on, the rest pushed off the desk, "
    "and all replies issued at 3 a.m."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
