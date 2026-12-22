# RADIANTOS Design System Guide ("Radiant Glass")

## Single Source of Truth
All visual tokens live in [tokens.json](file:///Users/theradiantfruit/CineOS/design/tokens.json).

Run the generator to update Plasma color schemes, GTK3/GTK4 CSS, QML `RadiantTheme.qml`, and boot/login palettes:
```bash
python3 design/generate_theme.py
python3 scripts/check_contrast.py
```

## Glass Recipe (3 Elevation Levels)
Every floating surface combines:
1. Backdrop blur (`16px` / `28px` / `40px`)
2. Tinted surface + mandatory legibility scrim (`>= 4.5:1` contrast)
3. `1px` top/outer specular inner highlight (`rgba(255,255,255,0.16..0.28)`)
4. Soft layered elevation shadow

## Consistent Corner Radii
- Controls & buttons: `10px`
- Cards & panels: `14px`
- Windows & dialogs: `16px`
- Floating Dock: `24px`
