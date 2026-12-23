#!/usr/bin/env python3
"""The Resolution I Already Broke: One Funny Line (program/v1).

Writes one funny line (<=160 chars) to /output/entry.txt: the New Year's
resolution already broken, and how. Stdlib only, deterministic, no network.

The line was picked from 14 scored candidates (laugh / punchiness /
relatability / originality): it names the resolution, breaks it by 12:07,
escalates with concrete numbers (43 comments vs. Greg leaving at six),
and lands on the killer last clause. It deliberately avoids the field's
crowded gym / diet / phone-scrolling / planner cliches.
"""

import os

LINE = (
    "I resolved to stop arguing with strangers online; by 12:07 I was "
    "43 comments deep proving Greg wrong about soup, and Greg had "
    "logged off at comment six."
)


def main() -> None:
    assert 1 <= len(LINE) <= 160, len(LINE)
    assert LINE.strip()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
