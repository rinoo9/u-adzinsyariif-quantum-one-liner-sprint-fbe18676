import os

ENTRY = "My quantum computer runs every possible fix at once — and somehow still ships the one where prod is down."

assert 1 <= len(ENTRY) <= 140
# Deterministic: same single line on every run, no randomness, no I/O besides the entry file.

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()
