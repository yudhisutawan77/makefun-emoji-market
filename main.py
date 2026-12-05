#!/usr/bin/env python3
"""One Emoji for the Market Today (6 Dec 2026).

Writes exactly one emoji to the entry output file.

Market verdict for today: a bloodbath. Bitcoin crashed ~15-17% in
24 hours to ~$42k (lowest since January 2024), the Fear & Greed Index
reads 9 (extreme fear), ~$3.6B in liquidations hit crypto, and the
S&P 500 fell 1.47% on Friday after a -6K nonfarm payrolls print
against +92K expected. One emoji captures it: a drop of blood.
"""

import os
import sys
from pathlib import Path

# SPDX-License-Identifier: MIT

MARKET_EMOJI = "\U0001fa78"  # 🩸 blood drop: the market is bleeding


def _path_from_env_file() -> Path | None:
    """ENTRY_OUT as a file path, or None when unset/empty."""
    raw = os.environ.get("ENTRY_OUT", "").strip()
    if not raw:
        return None
    return Path(raw)


def _path_from_env_dir() -> Path | None:
    """MAKEFUN_OUTPUT_DIR as a directory holding entry.txt."""
    raw = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    if not raw:
        return None
    return Path(raw) / "entry.txt"


def resolve_output_path() -> Path:
    """Pick the entry output path.

    Priority: ENTRY_OUT (file or directory) -> MAKEFUN_OUTPUT_DIR
    (directory) -> /output/entry.txt -> ./entry.txt (last resort).
    """
    entry_out = _path_from_env_file()
    if entry_out is not None:
        if entry_out.is_dir():
            return entry_out / "entry.txt"
        return entry_out
    env_dir = _path_from_env_dir()
    if env_dir is not None:
        return env_dir
    return Path("/output/entry.txt")


def write_market_emoji(target: Path) -> None:
    """Write exactly one emoji (no trailing newline) to target."""
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(MARKET_EMOJI, encoding="utf-8")


def main(argv: list[str] | None = None) -> int:
    """Entry point: resolve the output path and write the emoji."""
    del argv  # no CLI arguments; output comes from the environment
    try:
        destination = resolve_output_path()
    except Exception as exc:  # noqa: BLE001 - fall back, never crash
        print(f"output resolution failed ({exc}); using ./entry.txt",
              file=sys.stderr)
        destination = Path.cwd() / "entry.txt"
    try:
        write_market_emoji(destination)
    except OSError:
        fallback = Path.cwd() / "entry.txt"
        write_market_emoji(fallback)
        print(f"wrote entry to fallback {fallback}", file=sys.stderr)
        return 0
    print(f"wrote entry to {destination}", file=sys.stderr)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
