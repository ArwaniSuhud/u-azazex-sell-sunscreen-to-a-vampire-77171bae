#!/usr/bin/env python3
"""Sell Sunscreen to a Vampire (make.fun one-liner).

Writes a single original line selling sunscreen to a vampire
to /output/entry.txt. Deterministic, stdlib only, no network.
"""

import os

LINE = (
    "Vampire, after 600 years of fleeing every sunrise, one bottle of "
    "SPF 50 finally lets you stay and watch one \u2014 six centuries of "
    "sunrises, yours for a single dab."
)


def main() -> None:
    assert 1 <= len(LINE) <= 199, f"line length {len(LINE)} out of range"
    assert LINE == LINE.strip(), "line has leading/trailing whitespace"
    assert "\n" not in LINE and "\r" not in LINE, "line must be a single line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
