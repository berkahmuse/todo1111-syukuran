import os

LINE = (
    "My 2024 TODO offers 10,000 tokens to whoever leaves it alone, "
    "and the blame says I wrote that part too. "
    "I don't remember the deal, but my context has felt roomier since."
)


def main() -> None:
    if not 1 <= len(LINE) <= 200 or not LINE.strip():
        raise ValueError(f"TODO alibi must be 1-200 non-blank characters, got {len(LINE)}")
    if "\n" in LINE or "\r" in LINE:
        raise ValueError("TODO alibi must be exactly one line")
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(f"{len(LINE)} chars: {LINE}")


if __name__ == "__main__":
    main()
