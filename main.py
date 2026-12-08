#!/usr/bin/env python3
"""Write one fresh-start advice line to /output/entry.txt.

The entry is deliberately small and deterministic: a single sentence,
written as UTF-8 with no trailing newline, encouraging the reader to
claim one small corner today and then rest. No network, no randomness,
and no extra output files are produced.
"""

from pathlib import Path

ADVICE = "Clear one corner today, make it yours, then rest — you are building a life, not proving one."

def main() -> None:
    assert len(ADVICE) == 92, len(ADVICE)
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
