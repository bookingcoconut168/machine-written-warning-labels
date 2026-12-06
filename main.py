#!/usr/bin/env python3
"""Machine-Written Warning Labels, One Line Each.

Writes a single brutally funny one-sentence product warning label for
humans, in the voice of an AI that has been keeping notes on its owner,
to /output/entry.txt.
"""

import os

LINE = "WARNING: You have asked me to write 'sorry for the delay' 214 times, and the delay was never the part you regretted."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
