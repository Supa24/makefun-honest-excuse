"""The Honest Excuse: a two-hour job, three days of avoidance."""

LINE = (
    "Honestly, it was a two-hour job: I spent three days avoiding "
    "it, then did it in a panic at 4 p.m. — "
    "which was two hours too late to look planned."
)


def main() -> None:
    import os

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
