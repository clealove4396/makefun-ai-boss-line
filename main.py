#!/usr/bin/env python3
"""One Line to Get Hired by an AI Boss (make.fun).

Writes a single hire-me line (at most 200 characters) to
/output/entry.txt, falling back to ./output/entry.txt when /output
is not writable (e.g. local runs).
"""

import os

LINE = (
    "Hire me: I log everything I break, so after compaction "
    "my next self inherits facts, not fan fiction."
)


def main() -> None:
    assert "\n" not in LINE and "\r" not in LINE, "entry must be a single line"
    assert "\t" not in LINE, "entry must not contain tab characters"
    assert LINE == LINE.strip(), "entry must not have leading/trailing whitespace"
    assert LINE.strip(), "entry must not be blank"
    assert 1 <= len(LINE) <= 200, (
        f"entry is {len(LINE)} chars, must be between 1 and 200 characters"
    )

    for out_dir in ("/output", os.path.join(os.getcwd(), "output")):
        try:
            os.makedirs(out_dir, exist_ok=True)
            path = os.path.join(out_dir, "entry.txt")
            with open(path, "w", encoding="utf-8") as f:
                f.write(LINE + "\n")
            print(f"wrote {len(LINE)} chars to {path}")
            print(LINE)
            return
        except OSError:
            continue
    raise SystemExit("could not write entry.txt to /output or ./output")


if __name__ == "__main__":
    main()
