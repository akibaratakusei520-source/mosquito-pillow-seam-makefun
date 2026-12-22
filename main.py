"""One line from the mosquito that found you at 3 a.m."""

ENTRY = (
    "3:07 a.m., from the pillow's warm seam: I bit your left earlobe "
    "— five stars, would haunt again."
)


def main() -> None:
    import os

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
