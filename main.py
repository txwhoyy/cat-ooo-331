#!/usr/bin/env python3
"""Cat out-of-office entry: writes the one-line message to entry.txt."""

import os
import tempfile

LINE = (
    "Out of office until Monday. I knocked the fern off the sill at 6:14, "
    "ate the tuna meant for guests, and will be asleep on the warm router. "
    "Emergencies: shake the treat jar twice."
)


def output_dir() -> str:
    env = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    if env:
        return env
    # Fall back to a local directory when /output is not writable.
    if os.access("/", os.W_OK) or os.path.isdir("/output"):
        return "/output"
    return os.path.join(os.getcwd(), "output")


def normalized_line() -> str:
    # Collapse any accidental runs of whitespace to single spaces and
    # validate the contest limit before writing anything.
    line = " ".join(LINE.split())
    if not line:
        raise ValueError("entry line is empty")
    if len(line) > 200:
        raise ValueError(f"line too long: {len(line)} chars (max 200)")
    assert len(line) <= 200
    return line


def main() -> None:
    line = normalized_line()
    out = output_dir()
    os.makedirs(out, exist_ok=True)
    target = os.path.join(out, "entry.txt")
    fd, tmp = tempfile.mkstemp(dir=out, suffix=".tmp")
    try:
        with os.fdopen(fd, "w", encoding="utf-8") as fh:
            fh.write(line + "\n")
        os.chmod(tmp, 0o644)
        os.replace(tmp, target)
    except BaseException:
        if os.path.exists(tmp):
            os.unlink(tmp)
        raise


if __name__ == "__main__":
    main()
