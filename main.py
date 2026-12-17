"""Explain a modern job to grandma in one sentence.

Writes a single line (at most 25 words) to entry.txt inside the
output directory named by MAKEFUN_OUTPUT_DIR (default /output).
The text is fixed, so every run produces identical bytes.
"""

import os


# One sentence, plain words, an everyday picture a grandma knows:
# posting pictures for a company, then apologising to the strangers
# who argue underneath them. The job stays recognisable at the end.
LINE = (
    "Grandma, I'm a social media manager: I post pictures for a "
    "company and spend all day apologizing to strangers arguing "
    "underneath them."
)


def main() -> None:
    words = LINE.split()
    assert 1 <= len(words) <= 25, f"line has {len(words)} words"
    assert LINE.endswith(".") and LINE.count(".") == 1
    assert 1 <= len(LINE) <= 200, f"line has {len(LINE)} characters"

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")

    data = (LINE + "\n").encode("utf-8")
    with open(out_path, "wb") as fh:
        fh.write(data)

    with open(out_path, "rb") as fh:
        written = fh.read()
    assert written == data, "read-back does not match what was written"
    print(f"wrote {len(data)} bytes ({len(words)} words) to {out_path}")


if __name__ == "__main__":
    main()
