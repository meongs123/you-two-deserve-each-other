"""make.fun bounty entry: "Your alarm clock went on strike" (one-sentence variant).

Story: the alarm clock went on strike, jealous of the phone's backup alarm.
The voice is comic, not neutral: a grudge-bearing clock pouting, not a
failure note.
This entry is one exact sentence that apologizes to both of them:

    Last night I watched you set a backup alarm on your phone, so this
    morning you two deserve each other.

`python3 main.py` writes that sentence — 102 characters, no trailing
newline — to entry.txt inside MAKEFUN_OUTPUT_DIR (default /output),
creating the directory if needed. Stdlib only.
"""

import os

SENTENCE = (
    "Last night I watched you set a backup alarm on your phone, "
    "so this morning you two deserve each other."
)


def main() -> None:
    # Integrity: exactly 102 characters, and exactly one sentence.
    assert len(SENTENCE) == 102, f"expected 102 chars, got {len(SENTENCE)}"
    assert SENTENCE.count(".") == 1 and SENTENCE.endswith("."), \
        "must be a single sentence"

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="") as f:
        f.write(SENTENCE)  # exact text, no trailing newline

    print(f"wrote {out_path} ({len(SENTENCE)} chars, no trailing newline)")


if __name__ == "__main__":
    main()
