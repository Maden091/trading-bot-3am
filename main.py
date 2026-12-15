#!/usr/bin/env python3
"""3 AM trading bot status one-liner."""

from pathlib import Path

STATUS_LINE = "03:04 AM: Sold your ETH for a frog coin; confidence remains dangerously high."


def main() -> int:
    line = STATUS_LINE.strip()
    if not line or "\n" in line or "\r" in line or len(line) >= 140:
        raise ValueError("Status line must be a single non-empty line under 140 characters.")

    print(line)

    output_dir = Path("/output")
    try:
        output_dir.mkdir(parents=True, exist_ok=True)
        (output_dir / "entry.txt").write_text(f"{line}\n", encoding="utf-8")
    except OSError:
        pass

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
