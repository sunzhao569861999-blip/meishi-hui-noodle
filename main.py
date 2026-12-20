import os

# Revised for this round: one upgrade, glossy/sensory, practical
LINE = (
    "Pour sizzling chili-garlic oil over the just-cooked noodles and "
    "toss until every strand glistens, fragrant, fiery and silky "
    "enough to pass for a chef's signature bowl."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
