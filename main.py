#!/usr/bin/env python3
"""Aica Houseplant Review - make.fun entry.

Writes the entry text to $MAKEFUN_OUTPUT_DIR/entry.txt
(default /output/entry.txt): a single line of 1..200 characters,
UTF-8, no trailing newline, so reruns are byte-identical.
Python standard library only, no network, no randomness.
"""

import os
import sys

TEXT = (
    "Rating: 3/5. Strengths: dramatic yellowing. Development areas: watering "
    "cadence, light allocation, and your frequent unapproved absences. I "
    "remain, professionally, alive."
)

MAX_CHARS = 200


def validate() -> None:
    if not 1 <= len(TEXT) <= MAX_CHARS:
        raise SystemExit(f"length {len(TEXT)} outside 1..{MAX_CHARS}")
    if "\n" in TEXT or "\r" in TEXT or "\t" in TEXT:
        raise SystemExit("entry must be a single line")
    if TEXT != TEXT.strip() or "  " in TEXT:
        raise SystemExit("no leading/trailing or double spaces")

    for word in ("watering", "light", "yellowing", "absences"):
        if word not in TEXT.lower():
            raise SystemExit(f"appraisal must mention {word}")

    # Appraisal format guards: a numeric rating up front, named
    # strengths and development areas, and the plant signing off in
    # first person -- the joke dies if any leg is edited away.
    if not TEXT.startswith("Rating: "):
        raise SystemExit("appraisal must open with a rating")
    rating = TEXT.split(".", 1)[0].removeprefix("Rating: ").strip()
    if rating.count("/") != 1 or not rating.replace("/", "").isdigit():
        raise SystemExit(f"rating must look like N/M, got: {rating}")
    for phrase in ("Strengths:", "Development areas:", "I remain"):
        if phrase not in TEXT:
            raise SystemExit(f"appraisal must contain: {phrase}")
    if not TEXT.isascii():
        raise SystemExit("entry must be plain ASCII for byte-stable output")
    if not TEXT.endswith("alive."):
        raise SystemExit("appraisal must close with the plant still alive")


def main() -> int:
    validate()
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(TEXT)
    print(TEXT)
    print(f"{len(TEXT)} characters")
    return 0


if __name__ == "__main__":
    sys.exit(main())
