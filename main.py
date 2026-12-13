"""One-line Yelp review from the wallet: subscriptions, tips, support."""

import os

ENTRY = (
    "★☆☆☆☆ $14.99/mo for a meditation app untouched since March, then a $20 tip "
    "at 2 a.m. to the burrito guy for 'emotional support.' Sir, I am the support. "
    "Would not be carried again."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
