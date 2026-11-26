"""One Line to Your Younger Self — make.fun entry.

Writes the winning line to /output/entry.txt. Deterministic: no input,
no network, no randomness. The line is 101 characters, inside the 1-200
gate, single line, UTF-8.
"""

import os

LINE = "Kid, the song on the radio tonight is the last one you'll ever hear with him in the car \u2014 turn it up."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    # Read-back verification: the bytes on disk must be exactly the line,
    # 101 characters, inside the 1-200 gate. Fail loudly otherwise.
    with open("/output/entry.txt", "r", encoding="utf-8") as f:
        written = f.read()
    assert written == LINE, "entry.txt does not match the winning line"
    assert 1 <= len(written) <= 200, "entry.txt outside the 1-200 gate"
    assert written.strip(), "entry.txt is only whitespace"


if __name__ == "__main__":
    main()
