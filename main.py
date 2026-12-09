#!/usr/bin/env python3
"""Wi-Fi Password Punchline Sprint entry.

Writes one line of comedy about Wi-Fi passwords to /output/entry.txt.
The line is a fixed string: the joke is the artifact, the program is
only the delivery mechanism.
"""

import os

LINE = (
    "Our Wi-Fi password is 'sorryabouttheaffair'. "
    "My wife types it every morning at 7 a.m. "
    "The router forgave me. She hasn't."
)


def main() -> None:
    # Enforce the competition gate locally: 1-140 characters, not
    # only whitespace, so a bad edit fails loudly instead of
    # submitting an entry the scorer would refuse.
    if not LINE.strip() or len(LINE) > 140:
        raise SystemExit("entry line fails the 1-140 character gate")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    # Make the file readable by the grader regardless of umask.
    # File only: never chmod the output directory.
    os.chmod("/output/entry.txt", 0o644)


if __name__ == "__main__":
    main()
