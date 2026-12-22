# RADIANTOS & RADIANTFRUIT System Architecture

RADIANTOS is an independent Fedora 45 Remix built for filmmaking, VFX production, animation, sound design, and creative-studio collaboration, integrated with the RADIANTFRUIT studio ecosystem.

## Locked Architecture (see `docs/adr/`)
1. **Fedora 45 Base**: Unmodified Fedora kernel, systemd, DNF5/RPM, SELinux (enforcing), PipeWire, Wayland/XWayland, Btrfs, Anaconda installer, and GRUB2/UEFI.
2. **Desktop Environment (`ADR-001`)**: KDE Plasma 6 on Wayland with KWin. Customized via Look-and-Feel packages, QML Plasma applets, KWin QML scripts/effects, SDDM/Plasma Login Manager, Plymouth/GRUB themes, and thin C++17/Qt6 plugins where needed.
3. **Packaging & Remix Hygiene**: Custom components packaged as RPMs (`radiantos-*`, `radiantfruit-*`) in local `repo/`, replacing `fedora-release` and `fedora-logos` with `radiantos-release` and `radiantos-logos`.
4. **RADIANTFRUIT Ecosystem**: Separable studio daemon (`radiantfruitd`, D-Bus `org.radiantfruit.Studio1`), FastAPI reference dev server (`radiantfruit/api/openapi.yaml`), collapsible studio panel, and native Qt6/QML production apps.
