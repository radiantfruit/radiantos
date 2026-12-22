# CINEOS → RADIANTOS Rename Report

This document records the project-wide rename from **CINEOS** to **RADIANTOS** (and **RADIANTFRUIT** studio ecosystem) performed at Milestone M0.

## Renamed Files & Directories

| Previous Path | New Path | Notes |
|---|---|---|
| `os/base/cineos-live-x86_64.ks` | `os/base/radiantos-live-x86_64.ks` | Updated to KDE Plasma 6 + RADIANTOS branding |
| `os/base/cineos-live-aarch64.ks` | `os/base/radiantos-live-aarch64.ks` | Updated to KDE Plasma 6 + RADIANTOS branding |
| `shared_cineos/` | `shared_radiantos/` | Shared workspace transfer directory |

## Updated Strings & Configurations

- `os/base/os-release`: Replaced `NAME="CINEOS"`, `ID=cineos`, `VARIANT_ID=cineos-workstation`, URLs → `NAME="RADIANTOS"`, `ID=radiantos`, `VARIANT_ID=radiantos-workstation`, `https://radiantos.org`.
- `build/scripts/build-iso.sh`: Replaced `CINEOS` project/volid/ISO names → `RADIANTOS` (`RADIANTOS-<version>-<arch>.iso`).
- `build/scripts/test-vm.sh`: Replaced ISO references → `RADIANTOS-<version>-<arch>.iso` (superseded by `scripts/test/` harness).
- `docs/ARCHITECTURE.md`, `docs/ROADMAP.md`: Replaced all `CINEOS`/`CineOS`/`cineos` references with `RADIANTOS`/`RadiantOS`/`radiantos` and updated desktop stack from custom Qt6 shell to locked **KDE Plasma 6 on Wayland + KWin** architecture.

## Intentionally Preserved (Out-of-Repo Host Artifacts)

- `vm/CINE_OS.utm` (UTM VM UUID `13CDF9EE-1914-4C73-92A7-B5FB0CB6A250`): Left untouched on disk so UTM does not lose the registered Fedora 45 development VM state; excluded from git via `.gitignore`.
- `Fedora-Workstation-Live-45-1.4.x86_64.iso`: Upstream Fedora installation media; excluded from git via `.gitignore`.
- `changes.md`: Historical host configuration log from prior Claude Code setup.
