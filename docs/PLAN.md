# RADIANTOS & RADIANTFRUIT Master Plan (M0–M9)

## Verified Baseline (M0)
- **Base OS**: Fedora Linux 45 (verified kernel `7.2.11-300.fc45.x86_64`, `dnf5`, `lorax 45.4`, `pykickstart 3.77`).
- **Desktop**: KDE Plasma 6 on Wayland + KWin + XWayland.
- **Primary Target**: `aarch64` (Apple Silicon UTM Virtualize / UEFI), with single-variable `ARCH=x86_64` parity via `make iso ARCH=x86_64`.

## Milestone Roadmap

| Milestone | Scope | Key Deliverables |
|---|---|---|
| **M0** | Recon & Plan | Environment detection, `CINEOS -> RADIANTOS` rename + `docs/RENAME_REPORT.md`, `docs/PLAN.md`, `docs/BUILD_ENV.md`, `docs/TRADEMARKS.md`, ADRs, `STATUS.md`, git init. |
| **M1** | Bootable Branded ISO | `Makefile`, RPM specs (`radiantos-release`, `radiantos-logos`, meta-packages `radiantos-desktop`, `radiantos-creative`, `radiantfruit-studio`), local `repo/`, Kickstarts (`aarch64`/`x86_64`), `RADIANTOS-<ver>-<arch>.iso` + `SHA256SUMS`, QEMU test harness (`scripts/test/`), `docs/UTM.md`, CI workflow. |
| **M2** | Design System + Theme | `design/tokens.json` ("Radiant Glass"), generator emitting Plasma color scheme, SVG theme, KWin decoration, Kvantum/Qt style, QML `RadiantTheme`, GTK3/4 CSS, SDDM/Plymouth/GRUB palettes, Radiant SVG icon theme (150+ icons), static wallpapers (6 light/dark pairs), `scripts/audit-consistency.sh`. |
| **M3** | Shell | Top menu bar (RADIANTOS menu, global appmenu, tray), `org.radiantfruit.dock` (stacks, magnification, Lite toggle), Spotlight/Deepin launcher (KRunner + Baloo + RADIANTFRUIT runner), Control Centre, Notification Centre. |
| **M4** | Window Mgmt & Departments | KWin tiling + `radiant-tiler`, custom app switcher, `Meta+/` shortcut cheat sheet + `docs/SHORTCUTS.md`, Cinematic Overview, 9 Department Activities (`/usr/share/radiantos/departments/*.toml`) + `radiant-workspaced` + `radiant-appdetect`. |
| **M5** | File Manager | Dolphin configuration, Places + RADIANTFRUIT shortcuts, thumbnails (EXR/video/audio/PDF/RAW), metadata inspector (`ffprobe`/`exiftool`/OIIO), Baloo+xattr colour/shape tags, Space Quick Look, service menus. |
| **M6** | RADIANTFRUIT Ecosystem | `radiantfruit/api/openapi.yaml`, FastAPI dev server + seed studio (2 projects, 9 depts, 12 employees), `radiantfruitd` (`org.radiantfruit.Studio1`, SQLite, KWallet), collapsible studio panel, Qt6/QML MVP apps (Shot Planner, References, Camera Simulator, Render Monitor; stubbed Media Manager & Call Sheet viewer), `/etc/radiantfruit/studio.toml`. |
| **M7** | Login, Boot & First-Boot | Greeter + Lock screen theme, two-stage Plymouth (`RADIANTFRUIT©` -> `RADIANTOS`) + LUKS + GRUB theme, First-Boot Wizard, animated/dynamic QML wallpapers. |
| **M8** | FX Engine, A11y & Assistant | `radiant-fxd` + `radiant-fx` (hysteresis, `llvmpipe` -> Lite/Minimal), WCAG 2.2 AA contrast audit + Orca/AT-SPI (`docs/ACCESSIBILITY.md`), Radiant Assistant KCM (monitors, systemd, snapper/Btrfs, zram, Gaming Mode, `.radiantpack`, polkit helpers). |
| **M9** | Hardening & RC ISO | SELinux targeted policy modules (0 AVC denials), `docs/PERF.md` benchmarks, full QEMU boot + unattended install + reboot QA pass, Release Candidate ISO + `SHA256SUMS`. |

## Identified Risks & Mitigations
1. **Host `aarch64` VM Gap**: Current UTM VM is `x86_64` under TCG; building/boot-testing native `aarch64` ISOs requires either an `aarch64` Fedora UTM/Lima VM, `brew install qemu`, or a GitHub Actions `arm64` runner (documented in `docs/BUILD_ENV.md`).
2. **Plasma Private QML APIs**: Plasma 6 taskmanager/notification private QML imports can change across Fedora updates; mitigate by wrapping in a single adapter module and adding a CI/build verification check.
3. **Proprietary Software & Codecs**: Never bundle DaVinci Resolve, Nuke, Houdini, Maya, or patent-encumbered codecs; use `radiant-appdetect` and opt-in RPM Fusion / Flathub post-install helpers.
4. **ISO Size Budget (~4.5 GB)**: Keep ISO curated (`Dolphin, Kate, Okular, Krita, Kdenlive, Blender, Ardour, Inkscape, mpv`) and defer extra creative collections to `radiant-apps` + Flathub.
