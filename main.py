"""One-line excuse for missing a meeting."""

LINE = (
    "Sorry, my washing machine held an emergency meeting about "
    "47 missing socks, took minutes, and wouldn't adjourn without me."
)


def main():
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
