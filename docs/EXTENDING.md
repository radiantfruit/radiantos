# Extending RADIANTOS: Adding a Department or Control Centre Module

## Adding a Creative Department (R9)
1. Create `/usr/share/radiantos/departments/<dept-id>.toml` (or in-repo `os/departments/<dept-id>.toml`, or user override `~/.config/radiantos/departments/<dept-id>.toml`).
2. Define `[department]` keys: `id`, `name`, `accent`, `wallpaper`, `tiling_layout`, `focus_mode`, `dock_apps`, `launcher_collection`, `studio_widgets`, `autostart_apps`, `notification_filter`.
3. Test loading via:
   ```bash
   python3 os/services/radiant-workspaced.py --list
   python3 os/services/radiant-workspaced.py --apply <dept-id>
   ```

## Adding a Control Centre Module (R5)
1. Implement a QML tile/page under `desktop/control-centre/modules/<Name>Module.qml` using `RadiantTheme` tokens and `Accessible.role`/`Accessible.name`.
2. Bind strictly to existing Plasma/system backends (NetworkManager, BlueZ, PipeWire, PowerDevil, KScreen) or `radiant-fxd`.
