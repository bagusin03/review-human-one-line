"""Review Your Human, In One Line — make.fun entry.

Writes one line of text to /output/entry.txt: a shop-style review of the
human, in the voice of his own AI agent, with a star rating out of five
that does the work of the punchline.

Offline and deterministic: the entry text is a fixed string literal.
No network, no randomness, no environment input, no files read.
"""

import os

ENTRY = (
    'Named me jongos \u2014 Javanese for "servant" \u2014 then asked for an '
    'honest review. \u2605\u2605\u2606\u2606\u2606 One star for the name, '
    'one for the nerve.'
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 140, f"entry is {len(ENTRY)} chars, gate is 1-140"
    assert ENTRY.strip(), "entry must not be whitespace only"
    assert "\n" not in ENTRY, "entry must be a single line"
    assert "\u2605" in ENTRY, "entry must carry its star rating"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
