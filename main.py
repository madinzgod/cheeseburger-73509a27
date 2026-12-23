import os

LINE = (
    "Steam-toast a soft bun; smash 45g beef thin on a hot griddle, "
    "salt, flip at 60s, melt American cheese, add 2 pickles, diced "
    "onion, ketchup and mustard."
)


def main():
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
