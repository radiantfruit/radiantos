# RADIANTOS Accessibility Compliance (WCAG 2.2 AA & AT-SPI)

## Verified Automated Checks
- `scripts/check_contrast.py`: Verifies normal text contrast `>= 4.5:1` across dark/light Radiant Glass tokens and accent surfaces (all 6 baseline pairs currently pass `>= 7.47:1`).

## Accessibility Checklist
- [x] Radiant Glass tokens enforce mandatory legibility scrim (`dark.scrim` / `light.scrim`) beneath translucent glass text.
- [x] Color-blind-safe semantic & file-tag system: status and file labels pair color with distinct shape/text badges.
- [ ] Verify Orca screen reader narration across Plasma 6 Wayland panels, Control Centre, and RADIANTFRUIT QML apps inside booted VM.
- [ ] Verify every custom QML control exposes `Accessible.role` and `Accessible.name` and full Tab/Shift+Tab focus rings.
- [ ] Test high-contrast variant, 125%–250% Wayland scaling, sticky/slow keys, screen magnifier, and on-screen keyboard (`maliit-keyboard` / Plasma virtual keyboard).
