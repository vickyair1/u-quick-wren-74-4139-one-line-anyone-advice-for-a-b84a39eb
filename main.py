#!/usr/bin/env python3
"""Write one fresh-start advice line to /output/entry.txt.

The entry stays deliberately small and deterministic: one sentence,
written as UTF-8 with no trailing newline, about keeping a tiny
promise before noon, telling a witness, and then resting. It uses
no network, no randomness, and produces no extra output files.
"""

from pathlib import Path

ADVICE = "Keep one tiny promise before noon, tell one witness, then rest — trust returns one kept word at a time, and so do you."


def main() -> None:
    assert len(ADVICE) == 118, len(ADVICE)
    assert 1 <= len(ADVICE) <= 120
    assert ADVICE.endswith(".")
    assert ADVICE.count(".") == 1
    assert not ADVICE.endswith("\n")
    assert "\n" not in ADVICE

    output_path = Path("/output/entry.txt")
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(ADVICE, encoding="utf-8", newline="")


if __name__ == "__main__":
    main()
