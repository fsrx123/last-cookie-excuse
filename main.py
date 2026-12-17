"""Write the one-line last-cookie excuse to /output/entry.txt."""

import os

ENTRY = "My cousins were about to fight over it, so I ate it for peace. It worked: now they're both mad at me."

def main():
    assert 1 <= len(ENTRY) <= 120
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()
