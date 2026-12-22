import os

ENTRY = "To: Hansel, from the gingerbread house: a key. The witch moved out."


def main():
    assert 1 <= len(ENTRY) <= 120, "gift tag must fit the 120-character gate"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
