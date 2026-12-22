#!/usr/bin/env python3
"""Verify WCAG 2.2 AA contrast ratios for design/tokens.json."""

from __future__ import annotations

import json
import sys
from pathlib import Path

TOKENS = Path(__file__).resolve().parent.parent / "design" / "tokens.json"


def rel_luminance(hex_color: str) -> float:
    h = hex_color.lstrip("#")
    rgb = [int(h[i : i + 2], 16) / 255.0 for i in (0, 2, 4)]
    lin = [c / 12.92 if c <= 0.03928 else ((c + 0.055) / 1.055) ** 2.4 for c in rgb]
    return 0.2126 * lin[0] + 0.7152 * lin[1] + 0.0722 * lin[2]


def contrast_ratio(fg: str, bg: str) -> float:
    l1, l2 = rel_luminance(fg), rel_luminance(bg)
    hi, lo = max(l1, l2), min(l1, l2)
    return (hi + 0.05) / (lo + 0.05)


def main() -> int:
    data = json.loads(TOKENS.read_text(encoding="utf-8"))
    acc = data["colors"]["accent"]
    pairs = [
        ("dark textPrimary / bgBase", data["colors"]["dark"]["textPrimary"], data["colors"]["dark"]["bgBase"], 4.5),
        ("dark textSecondary / bgElevated", data["colors"]["dark"]["textSecondary"], data["colors"]["dark"]["bgElevated"], 4.5),
        ("dark textMuted / bgBase", data["colors"]["dark"]["textMuted"], data["colors"]["dark"]["bgBase"], 4.5),
        ("light textPrimary / bgBase", data["colors"]["light"]["textPrimary"], data["colors"]["light"]["bgBase"], 4.5),
        ("light textSecondary / bgElevated", data["colors"]["light"]["textSecondary"], data["colors"]["light"]["bgElevated"], 4.5),
        ("accent onAccent / primary", acc["onAccent"], acc["primary"], 4.5),
    ]
    failed = False
    for label, fg, bg, minimum in pairs:
        ratio = contrast_ratio(fg, bg)
        status = "PASS" if ratio >= minimum else "FAIL"
        print(f"[{status}] {label}: {ratio:.2f}:1 (min {minimum}:1)")
        if ratio < minimum:
            failed = True
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
