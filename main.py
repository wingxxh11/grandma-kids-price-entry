"""Write grandma's funniest one-line text.

The mechanism is discount-fraud mischief with an exposure
clock: grandma has claimed her adult grandchild is twelve so
they get the kids' price, and the beard is the evidence that
will give the lie away before the meal ends.
103 characters, 21 words: inside the 120-character gate.
"""

import os

LINE = (
    "Sweetie, I told the waiter you're 12 "
    "so we get the kids' price. "
    "Eat fast, your beard is giving us away."
)


def main() -> None:
    # Sealed gate: UTF-8 text of 1 to 120 characters, not only
    # white space; micro band keeps the line at 90-120 bytes.
    assert 90 <= len(LINE.encode("utf-8")) <= 120
    assert len(LINE.split()) == 21
    assert LINE.strip() == LINE and "\n" not in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
