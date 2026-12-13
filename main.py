import os

ENTRY = (
    "★★☆☆☆ Generous tipper, terrible planner: $6.50 oat latte daily, "
    "a 'free trial' charging $11.99 since June, and he just asked ME "
    "where the rent went."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
