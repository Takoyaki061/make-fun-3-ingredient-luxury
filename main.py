"""Write the one-line recipe entry to /output/entry.txt."""

import os

# Final line, tightened after local grading: the first draft ran 181
# characters (gate allows 160), so quantities replaced filler words.
ENTRY = (
    "Char cabbage wedges untouched, cut-side down in dry cast iron 6 min "
    "till near-black; baste in foaming 50g brown butter + 1 tbsp vinegar: "
    "silky, smoky luxury."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 160, len(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
