#!/usr/bin/env python3
"""Validate the myTV IPTV source file.

Checks:
- genre lines are well formed
- each channel line has a name and a multicast URL
- channel names are unique inside a group
- no token-like strings or taoiptv metadata leak into the file
"""

from __future__ import annotations

import re
import sys
from pathlib import Path

DEFAULT_SOURCE = Path(__file__).resolve().parents[1] / "iptv_merged_20261212.txt"
BAD_PATTERN = re.compile(
    r"github_pat_|gh[pousr]_[A-Za-z0-9]{20,}|\?token=|taoiptv\.com",
    re.IGNORECASE,
)
MULTICAST_PATTERN = re.compile(r"^http://[^/]+/rtp/239\.\d+\.\d+\.\d+:\d+$")


def validate(path: Path) -> int:
    if not path.exists():
        print(f"ERROR: source file not found: {path}", file=sys.stderr)
        return 1

    groups: list[str] = []
    seen_channels: set[tuple[str, str]] = set()
    current_group: str | None = None
    channel_count = 0
    errors: list[str] = []

    for lineno, raw in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
        line = raw.strip()
        if not line:
            continue

        if BAD_PATTERN.search(line):
            errors.append(f"L{lineno}: possible secret or metadata: {line[:80]}")

        if line.endswith("#genre#"):
            group = line[: -len("#genre#")].rstrip(",").strip()
            if not group:
                errors.append(f"L{lineno}: empty group name")
            if group in groups:
                errors.append(f"L{lineno}: duplicate group: {group}")
            groups.append(group)
            current_group = group
            continue

        if current_group is None:
            errors.append(f"L{lineno}: channel line before any genre line")
            continue

        if "," not in line:
            errors.append(f"L{lineno}: missing comma: {line[:80]}")
            continue

        name, url = (part.strip() for part in line.split(",", 1))
        if not name:
            errors.append(f"L{lineno}: empty channel name")
        if not MULTICAST_PATTERN.match(url):
            errors.append(f"L{lineno}: not a multicast URL: {url[:80]}")

        key = (current_group, name)
        if key in seen_channels:
            errors.append(f"L{lineno}: duplicate channel in group: {current_group}/{name}")
        seen_channels.add(key)
        channel_count += 1

    if not groups:
        errors.append("no genre lines found")
    if channel_count == 0:
        errors.append("no channel lines found")

    print(f"groups={len(groups)} channels={channel_count} lines={channel_count}")
    print("groups: " + ", ".join(groups))

    if errors:
        print("ERROR: validation failed", file=sys.stderr)
        for error in errors:
            print(f"  - {error}", file=sys.stderr)
        return 1

    print("OK: source file is valid")
    return 0


if __name__ == "__main__":
    target = Path(sys.argv[1]) if len(sys.argv) > 1 else DEFAULT_SOURCE
    raise SystemExit(validate(target))
