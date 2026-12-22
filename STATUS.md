# RADIANTOS & RADIANTFRUIT Requirement Status Ledger

| ID | Status | Evidence | Notes |
|---|---|---|---|
| M0 | Done | `docs/PLAN.md`, `docs/RENAME_REPORT.md`, `docs/adr/`, `docs/BUILD_ENV.md`, `docs/TRADEMARKS.md` | Recon complete on Fedora 45 VM (`192.168.64.4`) & macOS M4 host; `CINEOS->RADIANTOS` renamed; git initialized. |
| M1 | MVP | `out/RADIANTOS-0.1.0-x86_64.iso` (`4.6G`, SHA256 `42f95509...`), `out/SHA256SUMS`, `docs/UTM.md`, `docs/TRADEMARKS.md`, `.github/workflows/build-iso.yml` | `x86_64` ISO built & checksum verified; 0 `fedora-release`/`fedora-logos` RPMs. Kickstarts hardened (`radiantfruitd.service` global, `RadiantGlassDark` default). Pending: re-select UTM shared folder bookmark, rebuild `v0.2.0` ISO with `radiantos-artcraft` + `radiantos-theme`, `aarch64` ISO, & QEMU boot test. |
| M2 | MVP | `design/{tokens.json,generate_theme.py,generate_icons.py,generate_wallpapers.py}`, `themes/generated/`, `scripts/audit-consistency.sh` | Complete Radiant Glass theme suite generated: Plasma/Aurorae/Kvantum/Look-and-Feel/GTK/QML/Login/Boot, 160 original SVG icons, 12 static + 2 animated + 1 dynamic wallpaper set; 6/6 WCAG AA pass. Pending live VM visual screenshots. |
| M3 | Not started | `artcraft/{manifests,launchers,integration}` | Top menu bar, Dock, Launcher, Control Centre, Notification Centre. 9 ArtCraft apps imported (`Cadence`, `Ember`, `Lamina`, `Helios`, `Filigree`, `Animato`, `Sonora`, `Lettera`, `Rondo`; pending Rust compile into RPMs/ISO). |
| M4 | Not started | — | KWin tiling, Overview, 9 Department workspaces, `radiant-workspaced`, `radiant-appdetect`. |
| M5 | Not started | — | Dolphin config, thumbnails, metadata inspector, Quick Look, service menus. |
| M6 | MVP | `radiantfruit/api/`, `radiantfruit/daemon/`, `radiantfruit/panel/`, `radiantfruit/apps/`, `radiantfruit/launchers/`, `tests/test_studio_suite.py` | `radiantfruitd`, OpenAPI spec + FastAPI dev server, Studio Panel QML, **14 pre-installed production apps** (`Story`, `Screenplay`, `Shot Division`, `References`, `Call Sheet`, `Editor Sheet`, `Character Card`, `Unit Management`, `Production Inventory Management`, `Shot Planner`, `Finance Manager`, `Media Viewer`, `Account Manager`, `Employee Manager`) with SQLite backends, Fountain export, finance summary, QML UI shell, CLI & 14 `.desktop` launchers (`radiantfruit-studio.spec` v0.2.0). Pending: full per-app QML forms, KWallet OAuth & live ISO rebuild. |
| M7 | Not started | — | Greeter/lock theme, Plymouth two-stage boot, GRUB, First-Boot wizard, animated/dynamic wallpapers. |
| M8 | Not started | — | `radiant-fxd`, WCAG 2.2 AA & Orca a11y, Radiant Assistant + polkit helpers. |
| M9 | Not started | — | SELinux policy modules, `docs/PERF.md`, full QA pass, RC ISO. |
| R1 | Not started | — | Design System "Radiant Glass". |
| R2 | Not started | — | Top Menu Bar. |
| R3 | Not started | — | Dock. |
| R4 | Not started | — | Application Launcher. |
| R5 | Not started | — | Control Centre. |
| R6 | Not started | — | Notification Centre. |
| R7 | Not started | — | Window Management & `docs/SHORTCUTS.md`. |
| R8 | Not started | — | Cinematic Workspace Overview. |
| R9 | Not started | — | Creative Workspace Mode (9 Departments). |
| R10 | Not started | — | File Manager (Dolphin). |
| R11 | Not started | — | RADIANTFRUIT Studio Panel & Ecosystem. |
| R12 | Not started | — | Theming, Display & Wallpapers. |
| R13 | Not started | — | Login, Lock & Boot. |
| R14 | Not started | — | Hardware-Aware Effects (`radiant-fxd`). |
| R15 | Not started | — | Accessibility (`docs/ACCESSIBILITY.md`). |
| R16 | Not started | — | Radiant Assistant. |
| R17 | Not started | — | Compatibility & Security (SELinux enforcing, Wayland, PipeWire, Flatpak). |
