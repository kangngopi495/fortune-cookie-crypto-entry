"""Write a 1-Line Fortune Cookie for a Crypto Trader — make.fun entry.

Writes one fortune-cookie line to /output/entry.txt. The gate requires
UTF-8 text of 1 to 160 characters, not only whitespace; this line is
121 characters.

The line is written verbatim, with no trailing newline, so the judge
reads exactly the line as submitted — nothing after the punch. It is
121 characters (123 bytes in UTF-8, because the em dash is three bytes).

Before writing, main() validates the gate itself: the line must be
1 to 160 characters and must not be whitespace-only. If it fails,
nothing is written and a ValueError is raised.
"""

import os

LINE = "The 1-minute candles will lie to you until 3 AM, but your liquidation price never will — it waits below, patient as fate."


def main() -> None:
    if not 1 <= len(LINE) <= 160:
        raise ValueError(f"entry must be 1-160 characters, got {len(LINE)}")
    if not LINE.strip():
        raise ValueError("entry must not be whitespace-only")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
