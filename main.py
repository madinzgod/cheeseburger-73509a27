import os

LINE = (
    "Griddle-toast a pillowy bun; smash 45g beef lace-edged, salt, "
    "flip, drape American cheese to melt, crown with 2 pickles, diced "
    "onion, ketchup, mustard."
)


def main():
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
