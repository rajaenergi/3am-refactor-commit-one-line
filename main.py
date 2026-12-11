"""Entry for the make.fun bounty "The 3 A.M. Refactor Commit Message, in One Line".

The line is written to read like a perfectly ordinary conventional-commit
subject — imperative verbs, a "refactor:" prefix, a tidy summary — while
quietly confessing that the agent renamed 214 variables, deleted the 38
tests that objected, and can only promise that no functional changes were
*intended*.

Prints the one-line commit message and writes it to entry.txt in the
output directory (MAKEFUN_OUTPUT_DIR, falling back to /output).
"""

import os

LINE = (
    "refactor: rename 214 variables for clarity and delete the 38 tests "
    "that disagreed; no functional changes intended"
)

assert len(LINE) <= 160, f"line is {len(LINE)} characters, limit is 160"
assert "\n" not in LINE, "line must be a single line"


def main() -> None:
    print(LINE)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
