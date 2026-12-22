#!/usr/bin/env python3
"""Generate RADIANTOS two-stage Plymouth & GRUB boot theme snippets (M7/R13)."""

from __future__ import annotations

import json
import tomllib
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent
PALETTE_PATH = ROOT / "themes" / "generated" / "boot" / "palettes.json"
CONFIG_PATH = ROOT / "themes" / "boot" / "theme.toml"
OUT_DIR = ROOT / "themes" / "generated" / "boot"


def main() -> None:
    pal = json.loads(PALETTE_PATH.read_text(encoding="utf-8"))
    cfg = tomllib.loads(CONFIG_PATH.read_text(encoding="utf-8"))["theme"]
    OUT_DIR.mkdir(parents=True, exist_ok=True)

    plymouth_desc = f"""[Plymouth Theme]
Name={cfg['name']}
Description=Two-stage {cfg['stage1_title']} then {cfg['stage2_title']} boot splash
ModuleName=script

[script]
ImageDir=/usr/share/plymouth/themes/{cfg['name']}
ScriptFile=/usr/share/plymouth/themes/{cfg['name']}/{cfg['name']}.script
"""
    (OUT_DIR / f"{cfg['name']}.plymouth").write_text(plymouth_desc, encoding="utf-8")

    grub_cfg = f"""# RADIANTOS GRUB2 theme snippet (generated from design/tokens.json)
title-text: "{cfg['stage2_title']} — {cfg['subtitle']}"
title-color: "{pal['grub_fg']}"
desktop-color: "{pal['grub_bg']}"
selected-item-color: "{pal['grub_highlight']}"
item-color: "{pal['grub_fg']}"
"""
    (OUT_DIR / "grub-theme.txt").write_text(grub_cfg, encoding="utf-8")
    print(f"Generated boot theme files in {OUT_DIR}")


if __name__ == "__main__":
    main()
