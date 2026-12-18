"""The Pillow's Alibi: One Funny Line.

Writes one funny English line, spoken by a pillow defending itself
for making its owner late, to entry.txt in $MAKEFUN_OUTPUT_DIR
(default /output). Pure standard library; no dependencies.
"""

import os

# Courtroom framing ("Your Honor") makes the defense explicit; the
# hostage twist plus the pillow's specific grudges carry the punchline.
LINE = (
    "Your Honor, I didn't make him late; I held his head hostage until he "
    "apologized for drooling on me, punching me flat, and calling me the problem."
)


def main() -> None:
    assert 1 <= len(LINE) <= 160, "line must be 1-160 characters"
    assert "\n" not in LINE and "\r" not in LINE, "line must be a single line"
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
