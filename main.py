import os

ENTRY = "I asked my quantum laptop for the Wi-Fi password. It gave me every password except the one for this universe."


def main():
    assert 1 <= len(ENTRY) <= 127
    assert ENTRY.strip() == ENTRY
    assert ENTRY.count("\n") == 0
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
