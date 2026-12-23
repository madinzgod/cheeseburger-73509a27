import os

LINE = (
    "Steam a soft plain bun; smash 45g beef lace-edged, salt, sear "
    "60s, flip, melt American cheese, 2 pickles, rehydrated diced "
    "onion, ketchup, mustard; wrap warm."
)


def main():
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
