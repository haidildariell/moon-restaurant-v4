"""Moon Restaurant Review v4 — one-sentence review writer.

Writes the champion one-sentence review of the Moon (as a restaurant)
to entry.txt inside the output directory. The output directory comes
from the MAKEFUN_OUTPUT_DIR environment variable when set, otherwise
it defaults to /output.
"""

import os

REVIEW_PARTS = [
    "Three stars: at Tycho Terrace my soufflé rose beautifully,",
    "then floated clean off the plate in 1/6 gravity,",
    "but the window seat is worth every cent of the twenty-dollar bill,",
    "with Earth rising blue over the crater rim as dessert.",
]


def build_review():
    """Join the review parts into the single-sentence champion text."""
    return " ".join(REVIEW_PARTS)


def resolve_output_dir():
    """Output dir from env, falling back to the grader's /output."""
    return os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"


def main():
    out_dir = resolve_output_dir()
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(build_review() + "\n")
    print("wrote", path)


if __name__ == "__main__":
    main()
