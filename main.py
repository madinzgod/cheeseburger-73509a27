import os

LINE = (
    "Toast a soft bun, grill a thin beef patty with salt, melt American "
    "cheese on top, add pickles, diced onion, ketchup and mustard, close "
    "and serve hot."
)


def main():
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
