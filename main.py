import os

ENTRY = "Day 19: leaf seven fell at 4:17 p.m. I timed it for your return. You stepped over it and made tea. I watched the water boil."


def check_entry(text):
    assert text.strip(), "entry must not be only white space"
    assert 1 <= len(text) <= 140, "entry must be 1-140 characters"
    assert "\n" not in text, "entry must be a single line"
    text.encode("utf-8")


def main():
    check_entry(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
