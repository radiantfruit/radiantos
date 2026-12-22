# ADR-001: KDE Plasma 6 on Wayland (Desktop Architecture)

- **Status**: Accepted (Locked Architecture)
- **Context**: Previous early prototype scaffolding referenced a custom Qt6/QML Wayland shell (`CINE Shell`). Rebuilding a full compositor, window manager, session manager, polkit agent, portal backend, and accessibility bridge from scratch introduces massive maintenance risk and breaks compatibility with creative Wayland/XWayland applications.
- **Decision**: Standardize on **KDE Plasma 6 on Wayland** with **KWin** (and XWayland for legacy apps). Customize via Look-and-Feel packages, KWin QML scripts/effects, Plasma applets, SDDM/Plasma Login Manager, Plymouth/GRUB themes, and thin C++17/Qt6 plugins only where public QML/D-Bus APIs are insufficient (isolated in a single adapter module with a build check).
- **Consequences**: Full AT-SPI accessibility (Orca), KRunner D-Bus search, KDE Activities for Departments, PowerDevil/KScreen/PipeWire integration, and upstream Fedora security updates out of the box.
