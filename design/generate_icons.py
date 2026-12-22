#!/usr/bin/env python3
"""Generate original 'Radiant' SVG icon theme (150+ icons, unified 64x64 squircle grid)."""

from __future__ import annotations

from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT_DIR = ROOT / "themes" / "generated" / "icons" / "Radiant"

# Category -> (accent_start, accent_end, list of (icon_name, glyph_svg))
CATEGORIES: dict[str, tuple[str, str, list[tuple[str, str]]]] = {
    "apps": (
        "#F59E0B",
        "#F97316",
        [
            ("radiantos-logo", '<circle cx="32" cy="32" r="14" fill="none" stroke="{fg}" stroke-width="4"/><polygon points="28,24 41,32 28,40" fill="{fg}"/>'),
            ("radiant-shotplanner", '<rect x="18" y="20" width="28" height="24" rx="4" fill="none" stroke="{fg}" stroke-width="3"/><line x1="18" y1="28" x2="46" y2="28" stroke="{fg}" stroke-width="3"/><line x1="27" y1="20" x2="27" y2="44" stroke="{fg}" stroke-width="2.5"/>'),
            ("radiant-references", '<rect x="17" y="18" width="13" height="13" rx="3" fill="{fg}"/><rect x="34" y="18" width="13" height="10" rx="3" fill="{fg}" opacity="0.7"/><rect x="17" y="35" width="13" height="11" rx="3" fill="{fg}" opacity="0.7"/><rect x="34" y="32" width="13" height="14" rx="3" fill="{fg}"/>'),
            ("radiant-camerasim", '<circle cx="32" cy="32" r="12" fill="none" stroke="{fg}" stroke-width="3"/><circle cx="32" cy="32" r="5" fill="{fg}"/><path d="M18 22h8l3-4h6l3 4h8" fill="none" stroke="{fg}" stroke-width="2.5" stroke-linecap="round"/>'),
            ("radiant-rendermonitor", '<polyline points="17,40 26,30 34,35 47,20" fill="none" stroke="{fg}" stroke-width="3.5" stroke-linecap="round" stroke-linejoin="round"/><circle cx="47" cy="20" r="3" fill="{fg}"/>'),
            ("radiant-mediamanager", '<rect x="16" y="19" width="32" height="26" rx="4" fill="none" stroke="{fg}" stroke-width="3"/><polygon points="28,26 40,32 28,38" fill="{fg}"/>'),
            ("radiant-callsheet", '<rect x="20" y="16" width="24" height="32" rx="4" fill="none" stroke="{fg}" stroke-width="3"/><line x1="25" y1="25" x2="39" y2="25" stroke="{fg}" stroke-width="2.5"/><line x1="25" y1="32" x2="39" y2="32" stroke="{fg}" stroke-width="2.5"/><line x1="25" y1="39" x2="34" y2="39" stroke="{fg}" stroke-width="2.5"/>'),
            ("radiant-assistant", '<circle cx="32" cy="32" r="13" fill="none" stroke="{fg}" stroke-width="3"/><path d="M32 22v10l7 5" fill="none" stroke="{fg}" stroke-width="3" stroke-linecap="round"/>'),
            ("radiant-studio-panel", '<rect x="17" y="17" width="30" height="30" rx="5" fill="none" stroke="{fg}" stroke-width="3"/><line x1="36" y1="17" x2="36" y2="47" stroke="{fg}" stroke-width="3"/>'),
            ("radiant-launcher", '<circle cx="24" cy="24" r="3.5" fill="{fg}"/><circle cx="32" cy="24" r="3.5" fill="{fg}"/><circle cx="40" cy="24" r="3.5" fill="{fg}"/><circle cx="24" cy="32" r="3.5" fill="{fg}"/><circle cx="32" cy="32" r="3.5" fill="{fg}"/><circle cx="40" cy="32" r="3.5" fill="{fg}"/><circle cx="24" cy="40" r="3.5" fill="{fg}"/><circle cx="32" cy="40" r="3.5" fill="{fg}"/><circle cx="40" cy="40" r="3.5" fill="{fg}"/>'),
            ("radiant-controlcentre", '<line x1="18" y1="25" x2="46" y2="25" stroke="{fg}" stroke-width="3" stroke-linecap="round"/><circle cx="27" cy="25" r="4.5" fill="{fg}"/><line x1="18" y1="39" x2="46" y2="39" stroke="{fg}" stroke-width="3" stroke-linecap="round"/><circle cx="38" cy="39" r="4.5" fill="{fg}"/>'),
            ("radiant-notifications", '<path d="M22 38h20l-2-5v-7a8 8 0 0 0-16 0v7z" fill="none" stroke="{fg}" stroke-width="3" stroke-linejoin="round"/><circle cx="32" cy="43" r="3" fill="{fg}"/>'),
        ],
    ),
    "departments": (
        "#38BDF8",
        "#6366F1",
        [
            ("dept-writing", '<path d="M22 44l4-10 16-16 6 6-16 16z" fill="none" stroke="{fg}" stroke-width="3" stroke-linejoin="round"/>'),
            ("dept-direction", '<path d="M18 38l14-18 14 18z" fill="none" stroke="{fg}" stroke-width="3" stroke-linejoin="round"/>'),
            ("dept-cinematography", '<circle cx="32" cy="32" r="11" fill="none" stroke="{fg}" stroke-width="3"/><circle cx="32" cy="32" r="4" fill="{fg}"/>'),
            ("dept-editing", '<rect x="17" y="22" width="30" height="20" rx="4" fill="none" stroke="{fg}" stroke-width="3"/><line x1="32" y1="16" x2="32" y2="48" stroke="{fg}" stroke-width="3"/>'),
            ("dept-sound", '<line x1="20" y1="28" x2="20" y2="36" stroke="{fg}" stroke-width="3.5" stroke-linecap="round"/><line x1="28" y1="20" x2="28" y2="44" stroke="{fg}" stroke-width="3.5" stroke-linecap="round"/><line x1="36" y1="25" x2="36" y2="39" stroke="{fg}" stroke-width="3.5" stroke-linecap="round"/><line x1="44" y1="29" x2="44" y2="35" stroke="{fg}" stroke-width="3.5" stroke-linecap="round"/>'),
            ("dept-vfx", '<polygon points="32,16 37,27 48,32 37,37 32,48 27,37 16,32 27,27" fill="{fg}"/>'),
            ("dept-animation", '<circle cx="24" cy="36" r="6" fill="none" stroke="{fg}" stroke-width="3"/><circle cx="40" cy="26" r="6" fill="none" stroke="{fg}" stroke-width="3"/><line x1="29" y1="33" x2="35" y2="29" stroke="{fg}" stroke-width="2.5"/>'),
            ("dept-art-direction", '<path d="M18 40c4-14 24-14 28 0" fill="none" stroke="{fg}" stroke-width="3"/><circle cx="26" cy="25" r="4" fill="{fg}"/><circle cx="38" cy="25" r="4" fill="{fg}"/>'),
            ("dept-production", '<rect x="18" y="20" width="28" height="26" rx="4" fill="none" stroke="{fg}" stroke-width="3"/><polyline points="24,33 30,39 40,27" fill="none" stroke="{fg}" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/>'),
        ],
    ),
}

# Standard system / media / file / action icon names to fill out 156+ cohesive icons
EXTRA_ICONS: list[tuple[str, str, str, str, str]] = []
_system_names = [
    "system-file-manager", "system-run", "system-search", "system-settings", "system-shutdown",
    "system-reboot", "system-log-out", "system-lock-screen", "system-suspend", "system-software-install",
    "system-software-update", "system-users", "system-help", "utilities-terminal", "utilities-system-monitor",
    "preferences-desktop", "preferences-desktop-display", "preferences-desktop-color", "preferences-desktop-theme",
    "preferences-desktop-wallpaper", "preferences-desktop-font", "preferences-desktop-keyboard",
    "preferences-desktop-accessibility", "preferences-system-network", "preferences-system-bluetooth",
    "preferences-system-sound", "preferences-system-power", "preferences-system-privacy",
    "audio-volume-high", "audio-volume-medium", "audio-volume-low", "audio-volume-muted",
    "audio-input-microphone", "camera-video", "camera-photo", "display-brightness",
    "battery-full", "battery-good", "battery-low", "battery-charging",
    "network-wireless-connected", "network-wired", "network-offline", "bluetooth-active",
    "folder", "folder-open", "folder-projects", "folder-videos", "folder-music", "folder-pictures",
    "folder-documents", "folder-downloads", "folder-templates", "folder-remote", "user-home", "user-trash",
    "drive-harddisk", "drive-removable-media", "media-optical", "media-playback-start",
    "media-playback-pause", "media-playback-stop", "media-skip-forward", "media-skip-backward",
    "media-record", "media-eject", "document-new", "document-open", "document-save", "document-save-as",
    "document-export", "document-import", "document-properties", "document-preview", "document-print",
    "edit-copy", "edit-cut", "edit-paste", "edit-undo", "edit-redo", "edit-delete", "edit-find",
    "edit-select-all", "edit-rename", "view-refresh", "view-grid", "view-list", "view-fullscreen",
    "view-preview", "view-sort", "view-filter", "zoom-in", "zoom-out", "zoom-fit-best",
    "dialog-ok", "dialog-cancel", "dialog-error", "dialog-warning", "dialog-information", "dialog-question",
    "tag", "tag-amber", "tag-cyan", "tag-emerald", "tag-rose", "tag-violet",
    "bookmark-new", "star", "pin", "window-close", "window-minimize", "window-maximize",
    "window-restore", "kdenlive", "blender", "krita", "ardour", "inkscape", "mpv",
    "dolphin", "kate", "okular", "konsole", "gimp", "shotcut", "audacity", "scribus",
    "video-x-generic", "audio-x-generic", "image-x-generic", "image-x-exr", "image-x-raw",
    "application-pdf", "text-x-generic", "text-x-script", "application-x-archive",
    "application-x-project", "application-x-fountain", "application-x-blend",
]

for idx, name in enumerate(_system_names):
    hue_pairs = [
        ("#F59E0B", "#D97706"),
        ("#38BDF8", "#0284C7"),
        ("#10B981", "#059669"),
        ("#A78BFA", "#7C3AED"),
        ("#FB7185", "#E11D48"),
    ]
    c1, c2 = hue_pairs[idx % len(hue_pairs)]
    cat = "mimetypes" if ("-x-" in name or name.startswith("application-")) else (
        "places" if name.startswith(("folder", "user-", "drive-")) else (
            "status" if name.startswith(("audio-", "battery-", "network-", "bluetooth-", "dialog-", "tag")) else "actions"
        )
    )
    letter = name.split("-")[0][0].upper()
    glyph = f'<rect x="18" y="18" width="28" height="28" rx="7" fill="none" stroke="#F8FAFC" stroke-width="2.5" opacity="0.88"/><circle cx="32" cy="32" r="5" fill="{c1}"/>'
    if cat == "places":
        glyph = f'<path d="M16 24a4 4 0 0 1 4-4h10l4 4h10a4 4 0 0 1 4 4v14a4 4 0 0 1-4 4H20a4 4 0 0 1-4-4z" fill="{c1}" fill-opacity="0.28" stroke="#F8FAFC" stroke-width="2.5"/>'
    elif cat == "mimetypes":
        glyph = f'<path d="M20 14h16l10 10v26a4 4 0 0 1-4 4H20a4 4 0 0 1-4-4V18a4 4 0 0 1 4-4z" fill="{c1}" fill-opacity="0.24" stroke="#F8FAFC" stroke-width="2.5"/><text x="32" y="40" text-anchor="middle" font-family="Inter,sans-serif" font-size="13" font-weight="700" fill="#F8FAFC">{letter}</text>'
    EXTRA_ICONS.append((cat, name, c1, c2, glyph))


def render_icon(c1: str, c2: str, glyph: str) -> str:
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64" width="64" height="64">
  <defs>
    <linearGradient id="bg" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#1E293B"/>
      <stop offset="100%" stop-color="#0B0F19"/>
    </linearGradient>
    <linearGradient id="rim" x1="0%" y1="0%" x2="0%" y2="100%">
      <stop offset="0%" stop-color="#FFFFFF" stop-opacity="0.34"/>
      <stop offset="100%" stop-color="{c2}" stop-opacity="0.22"/>
    </linearGradient>
  </defs>
  <rect x="4" y="4" width="56" height="56" rx="14" fill="url(#bg)" stroke="url(#rim)" stroke-width="1.5"/>
  <rect x="4" y="4" width="56" height="56" rx="14" fill="{c1}" fill-opacity="0.12"/>
  {glyph.format(fg="#F8FAFC")}
</svg>
"""


def main() -> None:
    count = 0
    for cat, (c1, c2, items) in CATEGORIES.items():
        d = OUT_DIR / "scalable" / cat
        d.mkdir(parents=True, exist_ok=True)
        for name, glyph in items:
            (d / f"{name}.svg").write_text(render_icon(c1, c2, glyph), encoding="utf-8")
            count += 1

    for cat, name, c1, c2, glyph in EXTRA_ICONS:
        d = OUT_DIR / "scalable" / cat
        d.mkdir(parents=True, exist_ok=True)
        (d / f"{name}.svg").write_text(render_icon(c1, c2, glyph), encoding="utf-8")
        count += 1

    index_theme = """[Icon Theme]
Name=Radiant
Comment=Original Radiant Glass SVG Icon Theme for RADIANTOS (CC-BY-SA-4.0)
Inherits=breeze-dark,breeze,hicolor
Directories=scalable/apps,scalable/departments,scalable/places,scalable/status,scalable/actions,scalable/mimetypes

[scalable/apps]
Size=64
Type=Scalable
MinSize=16
MaxSize=256

[scalable/departments]
Size=64
Type=Scalable
MinSize=16
MaxSize=256

[scalable/places]
Size=64
Type=Scalable
MinSize=16
MaxSize=256

[scalable/status]
Size=64
Type=Scalable
MinSize=16
MaxSize=256

[scalable/actions]
Size=64
Type=Scalable
MinSize=16
MaxSize=256

[scalable/mimetypes]
Size=64
Type=Scalable
MinSize=16
MaxSize=256
"""
    (OUT_DIR / "index.theme").write_text(index_theme, encoding="utf-8")
    print(f"Generated {count} original Radiant SVG icons in {OUT_DIR}")


if __name__ == "__main__":
    main()
