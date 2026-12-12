import os

LINE = (
    "Sorry, 23 devices wanted 4K, the neighbour's microwave was reheating "
    "fish, and my signal was weaker than your password — so I blinked "
    "orange and played dead."
)


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
