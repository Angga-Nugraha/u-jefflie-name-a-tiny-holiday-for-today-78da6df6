"""Name a Tiny Holiday for Today — micro entry.

Writes the invented holiday to $MAKEFUN_OUTPUT_DIR/entry.txt
(default /output/entry.txt). Stdlib only.
"""

import os

TEXT = (
    "Sock Parliament Day: two socks debate tonight's dinner; "
    "the loser washes up, the winner takes the first bite."
)


def main():
    if not TEXT.strip():
        raise SystemExit("entry text is empty or only whitespace")
    if len(TEXT) > 140:
        raise SystemExit(f"entry text is {len(TEXT)} characters, over the 140-character gate")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(TEXT)
    with open(path, "r", encoding="utf-8") as f:
        written = f.read()
    if written != TEXT:
        raise SystemExit("entry.txt on disk does not match the entry text")
    if not 1 <= len(written) <= 140 or not written.strip():
        raise SystemExit("written entry fails the gate")
    print(f"wrote {len(TEXT)} characters to {path}")


if __name__ == "__main__":
    main()
