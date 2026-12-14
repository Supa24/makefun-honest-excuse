"""The Honest Excuse: one line for the boss, too honest to be safe."""

LINE = (
    "Honestly, the work took two hours — I just spent three days "
    "avoiding starting it, then panicked productively at 4 p.m., "
    "which was two hours too late to look planned."
)


def main() -> None:
    import os

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
