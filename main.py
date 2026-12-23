import os

LINE = (
    "Toast a soft plain bun; sear a 45g thin beef patty 60s/side with "
    "salt, melt 1 American cheese slice, top with 2 pickles, diced "
    "onion, ketchup, mustard."
)


def main():
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
