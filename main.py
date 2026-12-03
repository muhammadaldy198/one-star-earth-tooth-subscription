import os

# One-star verdict: a single tooth, billed monthly.

TEXT = (
    "The local healer drilled my only tooth, charged me for the hole, "
    "then booked me in again next month to admire his work. "
    "One star; I arrived with a tooth and left with a subscription."
)


def main() -> None:
    out_dir = "/output" if os.path.isdir("/output") else "output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(TEXT)


if __name__ == "__main__":
    main()
