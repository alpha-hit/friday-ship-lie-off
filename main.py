#!/usr/bin/env python3
"""The Friday Ship Lie-Off.

make.fun entry for competition u-quick-wren-74-4139-the-friday-ship-lie-off-9b46c6be.
The program measures its own tiny release, then tells exactly one lie
about shipping it on a Friday. The lie is computed from real numbers, so
it is deterministic: the same repository always ships the same lie.
Writes the one-liner to /output/entry.txt and prints it.
The lie is original work, written for this entry.
"""

import os
from pathlib import Path


def measure(root: Path) -> dict:
    """Count the repo's Python files, lines and tests."""
    py_files = sorted(
        p for p in root.rglob("*.py")
        if ".git" not in p.parts
    )
    total_lines = 0
    for path in py_files:
        total_lines += len(path.read_text(encoding="utf-8", errors="ignore").splitlines())
    tests = sum(
        1 for p in py_files
        if p.name.startswith("test_") or p.name.endswith("_test.py")
    )
    return {"files": len(py_files), "lines": total_lines, "tests": tests}


def lie(stats: dict) -> str:
    """One line, the Friday ship lie, told with a straight face."""
    files = stats["files"]
    lines = stats["lines"]
    tests = stats["tests"]
    file_word = "file" if files == 1 else "files"
    test_word = "test" if tests == 1 else "tests"
    return (
        f"Friday deploy is safe — the whole release is {files} {file_word}, "
        f"{lines} lines and {tests} {test_word}, and the rollback plan is "
        f"a sticky note that just says \"don't\"."
    )


def main() -> None:
    root = Path(__file__).resolve().parent
    line = lie(measure(root))
    assert line.count("\n") == 0, "the lie must be exactly one line"
    assert len(line) > 40, "the lie is suspiciously short"
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(line + "\n", encoding="utf-8")
    print(line)


if __name__ == "__main__":
    main()
