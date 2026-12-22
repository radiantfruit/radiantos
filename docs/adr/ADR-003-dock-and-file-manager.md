# ADR-003: Dock (Custom QML vs Styled TaskManager) and File Manager (Dolphin)

- **Status**: Accepted
- **Context**:
  - **R3 (Dock)**: RADIANTOS requires pinned apps, running indicators, folder "stacks" with fan/grid popups, RADIANTFRUIT project shortcuts, creative app groups, drag-reorder, auto-hide, and magnification/bounce animations (disabled under Lite profile). Stock Plasma Icons-Only Task Manager lacks native fan/grid folder stacks and RADIANTFRUIT project-shortcut integration without modifying Plasma core.
  - **R10 (File Manager)**: Rewriting a file manager from scratch duplicates KIO, Baloo, udisks2/Solid, Samba/NFS/SFTP/WebDAV, previews, and accessibility.
- **Decision**:
  1. **Dock**: Implement a custom QML Plasma applet (`org.radiantfruit.dock`) built on public `org.kde.plasma.private.taskmanager` / `TaskManager` models (wrapped in one version-checked adapter module) plus RADIANTFRUIT D-Bus project shortcuts and folder stacks.
  2. **File Manager**: Base strictly on **Dolphin** (`dolphin`), heavily configured and themed via Radiant Glass Kvantum/Qt style, Dolphin places/sidebars, KIO service menus (`Send to project`, `Tag`, `Make proxy`), `ffmpegthumbs`/`kdegraphics-thumbnailers`/OpenImageIO preview plugins, and a companion metadata inspector sidebar/action. Never rewrite Dolphin unless KIO/Dolphin blocks a critical workflow.
- **Consequences**: Faster delivery, native KIO network mounts (`smb://`, `sftp://`, `nfs://`, `webdav://`), and maintainable dock customization.
