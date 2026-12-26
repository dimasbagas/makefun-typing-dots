import os

LINE = "She typed for a full minute, then nothing — I even reheated my tea twice, and the silence still isn't a reply."


def main():
    assert 1 <= len(LINE) <= 140
    print(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
