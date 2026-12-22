#!/usr/bin/env python3
"""radiant-fxd / radiant-fx: Hardware-aware FX profile selector (R14)."""

from __future__ import annotations

import argparse
import json
import os
import subprocess
from dataclasses import dataclass
from pathlib import Path

STATE_FILE = Path.home() / ".config" / "radiantos" / "fx-state.json"

PROFILES = {
    "Cinematic": {"blur": True, "blur_strength": 1.0, "shadows": True, "anim_speed": 1.0, "dock_mag": True, "animated_wallpaper": True},
    "Balanced": {"blur": True, "blur_strength": 0.75, "shadows": True, "anim_speed": 1.0, "dock_mag": True, "animated_wallpaper": False},
    "Lite": {"blur": False, "blur_strength": 0.0, "shadows": True, "anim_speed": 0.5, "dock_mag": False, "animated_wallpaper": False},
    "Minimal": {"blur": False, "blur_strength": 0.0, "shadows": False, "anim_speed": 0.0, "dock_mag": False, "animated_wallpaper": False},
}


@dataclass(frozen=True)
class HardwareProbe:
    renderer: str
    ram_gb: float
    cpu_cores: int
    on_battery: bool


def detect_hardware() -> HardwareProbe:
    renderer = "unknown"
    try:
        out = subprocess.check_output(["glxinfo", "-B"], text=True, stderr=subprocess.DEVNULL, timeout=2)
        for line in out.splitlines():
            if "OpenGL renderer string" in line:
                renderer = line.split(":", 1)[1].strip()
                break
    except Exception:
        renderer = "llvmpipe"

    ram_gb = 8.0
    try:
        meminfo = Path("/proc/meminfo").read_text(encoding="utf-8")
        for line in meminfo.splitlines():
            if line.startswith("MemTotal:"):
                kb = int(line.split()[1])
                ram_gb = kb / (1024 * 1024)
                break
    except Exception:
        pass

    cores = os.cpu_count() or 2
    on_battery = False
    for ps in Path("/sys/class/power_supply").glob("BAT*/status"):
        try:
            if ps.read_text(encoding="utf-8").strip().lower() == "discharging":
                on_battery = True
                break
        except Exception:
            pass
    return HardwareProbe(renderer=renderer, ram_gb=ram_gb, cpu_cores=cores, on_battery=on_battery)


def select_profile(probe: HardwareProbe, override: str | None = None) -> str:
    if override and override in PROFILES:
        return override
    rend = probe.renderer.lower()
    if "llvmpipe" in rend or "softpipe" in rend or "swrast" in rend:
        return "Minimal" if probe.ram_gb < 4.0 else "Lite"
    if probe.on_battery or probe.ram_gb < 6.0 or probe.cpu_cores < 4:
        return "Lite"
    if "virgl" in rend or probe.ram_gb < 12.0:
        return "Balanced"
    return "Cinematic"


def main() -> None:
    parser = argparse.ArgumentParser(prog="radiant-fx")
    parser.add_argument("--set", choices=list(PROFILES.keys()), help="Explicit user profile override")
    parser.add_argument("--auto", action="store_true", help="Clear override and auto-detect")
    args = parser.parse_args()

    override = None if args.auto else args.set
    probe = detect_hardware()
    profile = select_profile(probe, override=override)
    state = {"profile": profile, "override": override, "settings": PROFILES[profile], "renderer": probe.renderer}
    STATE_FILE.parent.mkdir(parents=True, exist_ok=True)
    STATE_FILE.write_text(json.dumps(state, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(state, indent=2))


if __name__ == "__main__":
    main()
