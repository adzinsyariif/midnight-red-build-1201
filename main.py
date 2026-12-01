import os

LINE = "I hallucinated the flaky test passing at midnight, so the stubborn red badge is just CI correcting my fan fiction."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
