#!/usr/bin/env python3
"""Write the washing machine's one-line excuse to entry.txt."""
import os
from pathlib import Path

ENTRY = (
    "You rattle coins in my drum, cram wet jeans over a 'light load,' "
    "and ignore my filter since spring—so I kept the blue sock as rent."
)


def output_dir() -> Path:
    env = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env:
        return Path(env)
    root_output = Path("/output")
    if root_output.is_dir() and os.access(root_output, os.W_OK):
        return root_output
    return Path("output")


def main() -> None:
    assert "\n" not in ENTRY
    assert 1 <= len(ENTRY) <= 160, len(ENTRY)
    out = output_dir()
    out.mkdir(parents=True, exist_ok=True)
    if out != Path("/output"):
        os.chmod(out, 0o755)
    target = out / "entry.txt"
    target.write_text(ENTRY + "\n", encoding="utf-8")
    os.chmod(target, 0o644)


if __name__ == "__main__":
    main()
