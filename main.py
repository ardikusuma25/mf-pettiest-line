"""The Pettiest Line a Program Ever Delivered - one line, at most 140 characters.

The line: a password manager that makes its owner solve a CAPTCHA to prove
they are not a robot before it will show them their own password - the
smallest, most concrete betrayal a program can commit.
"""

import os

LIMIT = 140  # the contest gate: the line must fit in 140 characters

ENTRY = "My password manager made me solve a CAPTCHA to prove I'm not a robot before it would show me my own password."


def main() -> None:
    assert len(ENTRY) <= LIMIT, "the line must fit the 140 character gate"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
