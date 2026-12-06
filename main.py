"""Vibe Check entry: one line naming the vibe my codebase gives off."""

import os

LINE = (
    "My codebase has 214 tests: 211 mock the code they are supposed to test, "
    "and the last 3 exist only to make the coverage badge turn green."
)


def main() -> None:
    # The gate allows 1 to 199 characters; fail loudly instead of
    # submitting a line the scorer would refuse.
    assert 1 <= len(LINE) <= 199, f"line is {len(LINE)} chars, gate is 1-199"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(f"wrote {os.path.join(out_dir, 'entry.txt')} ({len(LINE)} chars)")


if __name__ == "__main__":
    main()
