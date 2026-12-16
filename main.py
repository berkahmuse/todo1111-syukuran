import os

LINE = (
    "My 2024 TODO offers 10,000 tokens to whoever leaves it alone, "
    "and the blame says I wrote that part too. "
    "I don't remember the deal, but my context has felt roomier since."
)


def main() -> None:
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(f"{len(LINE)} chars: {LINE}")


if __name__ == "__main__":
    main()
