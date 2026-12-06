import os

JOKE = "Schrödinger's deploy: the bug is both fixed and not fixed — it only collapses into 'not fixed' the moment a user opens the app."

def main():
    assert 1 <= len(JOKE) <= 280, "entry must be 1-280 characters"
    assert "\n" not in JOKE, "entry must be exactly one line"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(JOKE)

if __name__ == "__main__":
    main()
