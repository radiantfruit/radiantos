#!/usr/bin/env bash
set -euo pipefail
# RADIANTOS Visual Consistency Audit (R1 / M2)
ROOT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
SHOT_DIR="$ROOT_DIR/docs/screenshots/M2"
mkdir -p "$SHOT_DIR"

echo "=== Auditing Radiant Glass generated artifacts ==="
REQUIRED=(
  "themes/generated/color-schemes/RadiantGlassDark.colors"
  "themes/generated/color-schemes/RadiantGlassLight.colors"
  "themes/generated/plasma/RadiantGlass/metadata.json"
  "themes/generated/aurorae/RadiantGlass/RadiantGlassrc"
  "themes/generated/kvantum/RadiantGlass/RadiantGlass.kvconfig"
  "themes/generated/look-and-feel/org.radiantfruit.radiantglass/metadata.json"
  "themes/generated/qml/RadiantTheme.qml"
  "themes/generated/gtk/gtk-dark.css"
  "themes/generated/gtk/gtk-light.css"
  "themes/generated/login/theme.conf"
  "themes/generated/boot/radiantos-boot.script"
  "themes/generated/icons/Radiant/index.theme"
  "themes/generated/wallpapers/dynamic/radiant-solar-cycle/schedule.json"
)
MISSING=0
for f in "${REQUIRED[@]}"; do
  if [[ -f "$ROOT_DIR/$f" ]]; then
    echo "[OK] $f"
  else
    echo "[MISSING] $f" >&2
    MISSING=$((MISSING + 1))
  fi
done

ICON_COUNT="$(find "$ROOT_DIR/themes/generated/icons/Radiant" -name '*.svg' | wc -l | tr -d ' ')"
WALL_COUNT="$(find "$ROOT_DIR/themes/generated/wallpapers" -name '1920x1080.svg' | wc -l | tr -d ' ')"
echo "Icons generated: $ICON_COUNT (target >= 150)"
echo "Static wallpapers generated: $WALL_COUNT (target >= 12)"

if [[ "$MISSING" -gt 0 || "$ICON_COUNT" -lt 150 || "$WALL_COUNT" -lt 12 ]]; then
  echo "FAIL: Consistency audit incomplete." >&2
  exit 1
fi

python3 "$ROOT_DIR/scripts/check_contrast.py"

if command -v spectacle >/dev/null 2>&1 && [[ -n "${WAYLAND_DISPLAY:-}" ]]; then
  echo "Live Plasma Wayland session detected — capturing sample screenshots into $SHOT_DIR..."
  spectacle -b -n -o "$SHOT_DIR/desktop.png"
else
  echo "INFO: No live Plasma Wayland session on this host; structural + contrast audit passed."
fi
