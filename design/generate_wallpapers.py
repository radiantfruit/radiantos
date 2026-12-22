#!/usr/bin/env python3
"""Generate procedural RADIANTOS wallpapers:
- 6 static light/dark SVG pairs (12 wallpapers)
- 2 animated QML shader wallpapers (fps-capped, battery/fullscreen/Lite aware)
- 1 time-of-day dynamic wallpaper metadata set
"""

from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT_DIR = ROOT / "themes" / "generated" / "wallpapers"

WALLPAPER_PAIRS = [
    ("radiant-dawn", ("#0B0F19", "#F59E0B", "#E11D48"), ("#F8FAFC", "#FDE68A", "#FBCFE8")),
    ("radiant-prism", ("#080C18", "#38BDF8", "#6366F1"), ("#F0F9FF", "#BAE6FD", "#DDD6FE")),
    ("radiant-amber", ("#0F0C08", "#F97316", "#FBBF24"), ("#FFFBEB", "#FED7AA", "#FEF3C7")),
    ("radiant-cinema", ("#090B10", "#475569", "#F59E0B"), ("#F1F5F9", "#CBD5E1", "#FDE68A")),
    ("radiant-waveform", ("#07120F", "#10B981", "#0EA5E9"), ("#ECFDF5", "#A7F3D0", "#BAE6FD")),
    ("radiant-studio", ("#110B18", "#A78BFA", "#EC4899"), ("#FAF5FF", "#E9D5FF", "#FBCFE8")),
]


def render_wallpaper_svg(bg: str, c1: str, c2: str, dark: bool) -> str:
    orb_op = 0.38 if dark else 0.48
    ring_stroke = "#FFFFFF" if dark else "#0F172A"
    ring_op = 0.08 if dark else 0.06
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1920 1080" width="1920" height="1080">
  <defs>
    <radialGradient id="g1" cx="28%" cy="32%" r="55%">
      <stop offset="0%" stop-color="{c1}" stop-opacity="{orb_op}"/>
      <stop offset="100%" stop-color="{bg}" stop-opacity="0"/>
    </radialGradient>
    <radialGradient id="g2" cx="76%" cy="68%" r="52%">
      <stop offset="0%" stop-color="{c2}" stop-opacity="{orb_op}"/>
      <stop offset="100%" stop-color="{bg}" stop-opacity="0"/>
    </radialGradient>
    <linearGradient id="sweep" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="{c1}" stop-opacity="0.16"/>
      <stop offset="50%" stop-color="{c2}" stop-opacity="0.06"/>
      <stop offset="100%" stop-color="{bg}" stop-opacity="0"/>
    </linearGradient>
  </defs>
  <rect width="1920" height="1080" fill="{bg}"/>
  <rect width="1920" height="1080" fill="url(#g1)"/>
  <rect width="1920" height="1080" fill="url(#g2)"/>
  <ellipse cx="960" cy="540" rx="760" ry="300" transform="rotate(-14 960 540)" fill="url(#sweep)"/>
  <circle cx="960" cy="540" r="340" fill="none" stroke="{ring_stroke}" stroke-opacity="{ring_op}" stroke-width="2"/>
  <circle cx="960" cy="540" r="460" fill="none" stroke="{ring_stroke}" stroke-opacity="{ring_op * 0.7:.3f}" stroke-width="1.5"/>
  <circle cx="960" cy="540" r="590" fill="none" stroke="{ring_stroke}" stroke-opacity="{ring_op * 0.5:.3f}" stroke-width="1"/>
</svg>
"""


def write_animated_qml(pkg_id: str, title: str, c1: str, c2: str) -> None:
    adir = OUT_DIR / "animated" / pkg_id
    adir.mkdir(parents=True, exist_ok=True)
    meta = {
        "KPlugin": {
            "Authors": [{"Name": "RADIANTFRUIT Engineering"}],
            "Description": f"{title} — fps-capped animated wallpaper (pauses on battery/fullscreen/Lite)",
            "Id": f"org.radiantfruit.wallpaper.{pkg_id}",
            "License": "CC-BY-SA-4.0",
            "Name": title,
        }
    }
    (adir / "metadata.json").write_text(json.dumps(meta, indent=2) + "\n", encoding="utf-8")
    (adir / "main.qml").write_text(
        f"""import QtQuick

Item {{
    id: wallpaper
    property bool onBattery: false
    property bool windowFullscreen: false
    property bool liteProfile: false
    readonly property bool animate: !onBattery && !windowFullscreen && !liteProfile
    property real phase: 0

    Rectangle {{
        anchors.fill: parent
        gradient: Gradient {{
            GradientStop {{ position: 0.0; color: "#0B0F19" }}
            GradientStop {{ position: 1.0; color: "#131926" }}
        }}
    }}

    Rectangle {{
        width: parent.width * 0.7
        height: width
        radius: width / 2
        opacity: 0.28
        color: "{c1}"
        x: parent.width * 0.15 + Math.sin(wallpaper.phase) * 60
        y: parent.height * 0.1 + Math.cos(wallpaper.phase * 0.7) * 40
    }}

    Rectangle {{
        width: parent.width * 0.65
        height: width
        radius: width / 2
        opacity: 0.22
        color: "{c2}"
        x: parent.width * 0.4 - Math.cos(wallpaper.phase * 0.8) * 70
        y: parent.height * 0.25 + Math.sin(wallpaper.phase * 0.6) * 50
    }}

    // 30fps cap, pauses cleanly when idle/battery/fullscreen/Lite
    Timer {{
        interval: 33
        repeat: true
        running: wallpaper.animate
        onTriggered: wallpaper.phase += 0.006
    }}
}}
""",
        encoding="utf-8",
    )


def main() -> None:
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    for base, dark_pal, light_pal in WALLPAPER_PAIRS:
        for mode, pal in (("dark", dark_pal), ("light", light_pal)):
            wdir = OUT_DIR / f"{base}-{mode}"
            (wdir / "contents" / "images").mkdir(parents=True, exist_ok=True)
            (wdir / "contents" / "images" / "1920x1080.svg").write_text(
                render_wallpaper_svg(*pal, dark=(mode == "dark")), encoding="utf-8"
            )
            meta = {
                "KPlugin": {
                    "Authors": [{"Name": "RADIANTFRUIT Engineering"}],
                    "Id": f"{base}-{mode}",
                    "License": "CC-BY-SA-4.0",
                    "Name": f"{base.replace('-', ' ').title()} ({mode.title()})",
                }
            }
            (wdir / "metadata.json").write_text(json.dumps(meta, indent=2) + "\n", encoding="utf-8")

    write_animated_qml("radiant-aurora", "Radiant Aurora", "#F59E0B", "#E11D48")
    write_animated_qml("radiant-drift", "Radiant Drift", "#38BDF8", "#6366F1")

    dynamic_dir = OUT_DIR / "dynamic" / "radiant-solar-cycle"
    dynamic_dir.mkdir(parents=True, exist_ok=True)
    (dynamic_dir / "schedule.json").write_text(
        json.dumps(
            {
                "id": "radiant-solar-cycle",
                "name": "Radiant Solar Cycle",
                "stages": [
                    {"time": "06:00", "wallpaper": "radiant-dawn-light"},
                    {"time": "10:00", "wallpaper": "radiant-studio-light"},
                    {"time": "16:30", "wallpaper": "radiant-amber-light"},
                    {"time": "19:00", "wallpaper": "radiant-dawn-dark"},
                    {"time": "22:00", "wallpaper": "radiant-cinema-dark"},
                ],
            },
            indent=2,
        )
        + "\n",
        encoding="utf-8",
    )
    print(f"Generated 6 static light/dark pairs, 2 animated QML wallpapers, and 1 dynamic set in {OUT_DIR}")


if __name__ == "__main__":
    main()
