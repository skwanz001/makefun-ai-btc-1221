import os

LINE = (
    "Bitcoin will outperform AI stocks by 20 points in the next 12 months: "
    "AI makes intelligence abundant and margins scarce, but no model can "
    "print a 22nd millionth coin."
)


def main():
    # Gate: 1-180 UTF-8 characters, naming both sides and the winner.
    assert 1 <= len(LINE) <= 180
    assert "Bitcoin" in LINE and "AI stocks" in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
