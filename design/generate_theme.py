#!/usr/bin/env python3
"""Generate complete RADIANTOS Radiant Glass theme suite from design/tokens.json."""

from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
TOKENS_PATH = ROOT / "design" / "tokens.json"
OUT_THEME = ROOT / "themes" / "generated"


def hex_to_rgb_tuple(hex_color: str) -> str:
    h = hex_color.lstrip("#")
    return f"{int(h[0:2], 16)},{int(h[2:4], 16)},{int(h[4:6], 16)}"


def generate_kde_color_scheme(tokens: dict, mode: str) -> str:
    pal = tokens["colors"][mode]
    acc = tokens["colors"]["accent"]
    sem = tokens["colors"]["semantic"]
    name = f"RadiantGlass{mode.capitalize()}"
    return f"""[ColorEffects:Disabled]
Color=56,56,56
ColorAmount=0
ColorEffect=0
ContrastAmount=0.65
ContrastEffect=1
IntensityAmount=0.1
IntensityEffect=2

[ColorEffects:Inactive]
ChangeSelectionColor=true
Color=112,111,110
ColorAmount=0.025
ColorEffect=2
ContrastAmount=0.1
ContrastEffect=2
Enable=false
IntensityAmount=0
IntensityEffect=0

[Colors:Button]
BackgroundAlternate={hex_to_rgb_tuple(pal['bgBase'])}
BackgroundNormal={hex_to_rgb_tuple(pal['bgElevated'])}
DecorationFocus={hex_to_rgb_tuple(acc['primary'])}
DecorationHover={hex_to_rgb_tuple(acc['hover'])}
ForegroundActive={hex_to_rgb_tuple(acc['primary'])}
ForegroundInactive={hex_to_rgb_tuple(pal['textMuted'])}
ForegroundLink={hex_to_rgb_tuple(sem['info'])}
ForegroundNegative={hex_to_rgb_tuple(sem['danger'])}
ForegroundNeutral={hex_to_rgb_tuple(sem['warning'])}
ForegroundNormal={hex_to_rgb_tuple(pal['textPrimary'])}
ForegroundPositive={hex_to_rgb_tuple(sem['success'])}

[Colors:Header]
BackgroundAlternate={hex_to_rgb_tuple(pal['bgElevated'])}
BackgroundNormal={hex_to_rgb_tuple(pal['bgBase'])}
DecorationFocus={hex_to_rgb_tuple(acc['primary'])}
DecorationHover={hex_to_rgb_tuple(acc['hover'])}
ForegroundActive={hex_to_rgb_tuple(acc['primary'])}
ForegroundInactive={hex_to_rgb_tuple(pal['textMuted'])}
ForegroundNormal={hex_to_rgb_tuple(pal['textPrimary'])}

[Colors:Selection]
BackgroundAlternate={hex_to_rgb_tuple(acc['pressed'])}
BackgroundNormal={hex_to_rgb_tuple(acc['primary'])}
DecorationFocus={hex_to_rgb_tuple(acc['hover'])}
DecorationHover={hex_to_rgb_tuple(acc['hover'])}
ForegroundActive={hex_to_rgb_tuple(acc['onAccent'])}
ForegroundInactive={hex_to_rgb_tuple(acc['onAccent'])}
ForegroundNormal={hex_to_rgb_tuple(acc['onAccent'])}

[Colors:Tooltip]
BackgroundAlternate={hex_to_rgb_tuple(pal['bgBase'])}
BackgroundNormal={hex_to_rgb_tuple(pal['bgElevated'])}
ForegroundNormal={hex_to_rgb_tuple(pal['textPrimary'])}

[Colors:View]
BackgroundAlternate={hex_to_rgb_tuple(pal['bgBase'])}
BackgroundNormal={hex_to_rgb_tuple(pal['bgElevated'])}
DecorationFocus={hex_to_rgb_tuple(acc['primary'])}
DecorationHover={hex_to_rgb_tuple(acc['hover'])}
ForegroundActive={hex_to_rgb_tuple(acc['primary'])}
ForegroundInactive={hex_to_rgb_tuple(pal['textMuted'])}
ForegroundLink={hex_to_rgb_tuple(sem['info'])}
ForegroundNegative={hex_to_rgb_tuple(sem['danger'])}
ForegroundNeutral={hex_to_rgb_tuple(sem['warning'])}
ForegroundNormal={hex_to_rgb_tuple(pal['textPrimary'])}
ForegroundPositive={hex_to_rgb_tuple(sem['success'])}

[Colors:Window]
BackgroundAlternate={hex_to_rgb_tuple(pal['bgElevated'])}
BackgroundNormal={hex_to_rgb_tuple(pal['bgBase'])}
DecorationFocus={hex_to_rgb_tuple(acc['primary'])}
DecorationHover={hex_to_rgb_tuple(acc['hover'])}
ForegroundActive={hex_to_rgb_tuple(acc['primary'])}
ForegroundInactive={hex_to_rgb_tuple(pal['textMuted'])}
ForegroundLink={hex_to_rgb_tuple(sem['info'])}
ForegroundNegative={hex_to_rgb_tuple(sem['danger'])}
ForegroundNeutral={hex_to_rgb_tuple(sem['warning'])}
ForegroundNormal={hex_to_rgb_tuple(pal['textPrimary'])}
ForegroundPositive={hex_to_rgb_tuple(sem['success'])}

[General]
ColorScheme={name}
Name={name}
shadeSortColumn=true

[KDE]
contrast=4
"""


def generate_gtk_css(tokens: dict, mode: str) -> str:
    pal = tokens["colors"][mode]
    acc = tokens["colors"]["accent"]
    r_win = tokens["radii"]["window"]
    r_card = tokens["radii"]["card"]
    r_ctl = tokens["radii"]["control"]
    return f"""/* Generated from design/tokens.json ({mode}) — Radiant Glass */
@define-color theme_bg_color {pal['bgBase']};
@define-color theme_fg_color {pal['textPrimary']};
@define-color theme_base_color {pal['bgElevated']};
@define-color theme_text_color {pal['textPrimary']};
@define-color theme_selected_bg_color {acc['primary']};
@define-color theme_selected_fg_color {acc['onAccent']};
@define-color accent_color {acc['primary']};
@define-color accent_bg_color {acc['primary']};
@define-color accent_fg_color {acc['onAccent']};
@define-color window_bg_color {pal['bgBase']};
@define-color window_fg_color {pal['textPrimary']};
@define-color headerbar_bg_color {pal['glassTint']};
@define-color headerbar_fg_color {pal['textPrimary']};
@define-color popover_bg_color {pal['glassTint']};
@define-color popover_fg_color {pal['textPrimary']};
@define-color borders {pal['borderSubtle']};

window, dialog, messagedialog {{
  background-color: {pal['bgBase']};
  color: {pal['textPrimary']};
  border-radius: {r_win}px;
}}

headerbar, .titlebar {{
  background: {pal['glassTint']};
  border-bottom: 1px solid {pal['borderSubtle']};
  border-top-left-radius: {r_win}px;
  border-top-right-radius: {r_win}px;
}}

popover > contents, menu, .context-menu {{
  background: {pal['scrim']};
  border: 1px solid {pal['borderSubtle']};
  border-radius: {r_card}px;
  padding: 6px;
}}

button, entry, combobox, spinbutton {{
  border-radius: {r_ctl}px;
}}

button.suggested-action, button:checked {{
  background-color: {acc['primary']};
  color: {acc['onAccent']};
}}

scrollbar slider {{
  border-radius: 999px;
  min-width: 6px;
  min-height: 6px;
}}
"""


def generate_qml_singleton(tokens: dict) -> str:
    dark = tokens["colors"]["dark"]
    light = tokens["colors"]["light"]
    acc = tokens["colors"]["accent"]
    sem = tokens["colors"]["semantic"]
    rad = tokens["radii"]
    sp = tokens["spacing"]
    bl = tokens["blur"]
    mot = tokens["motion"]["durationsMs"]
    return f"""pragma Singleton
import QtQuick

QtObject {{
    property bool darkMode: true
    property string fxProfile: "Balanced"

    readonly property color bgBase: darkMode ? "{dark['bgBase']}" : "{light['bgBase']}"
    readonly property color bgElevated: darkMode ? "{dark['bgElevated']}" : "{light['bgElevated']}"
    readonly property color glassTint: darkMode ? "{dark['glassTint']}" : "{light['glassTint']}"
    readonly property color scrim: darkMode ? "{dark['scrim']}" : "{light['scrim']}"
    readonly property color textPrimary: darkMode ? "{dark['textPrimary']}" : "{light['textPrimary']}"
    readonly property color textSecondary: darkMode ? "{dark['textSecondary']}" : "{light['textSecondary']}"
    readonly property color textMuted: darkMode ? "{dark['textMuted']}" : "{light['textMuted']}"
    readonly property color borderSubtle: darkMode ? "{dark['borderSubtle']}" : "{light['borderSubtle']}"
    readonly property color innerHighlight: darkMode ? "#2EFFFFFF" : "#66FFFFFF"

    readonly property color accentPrimary: "{acc['primary']}"
    readonly property color accentHover: "{acc['hover']}"
    readonly property color accentPressed: "{acc['pressed']}"
    readonly property color accentSecondary: "{acc['secondary']}"
    readonly property color onAccent: "{acc['onAccent']}"

    readonly property color success: "{sem['success']}"
    readonly property color warning: "{sem['warning']}"
    readonly property color danger: "{sem['danger']}"
    readonly property color info: "{sem['info']}"

    readonly property int radiusControl: {rad['control']}
    readonly property int radiusCard: {rad['card']}
    readonly property int radiusWindow: {rad['window']}
    readonly property int radiusDock: {rad['dock']}

    readonly property int spaceXs: {sp['xs']}
    readonly property int spaceSm: {sp['sm']}
    readonly property int spaceMd: {sp['md']}
    readonly property int spaceLg: {sp['lg']}
    readonly property int spaceXl: {sp['xl']}

    readonly property int blurSubtle: fxProfile === "Lite" || fxProfile === "Minimal" ? 0 : {bl['subtle']}
    readonly property int blurPanel: fxProfile === "Lite" || fxProfile === "Minimal" ? 0 : {bl['panel']}
    readonly property int blurOverlay: fxProfile === "Lite" || fxProfile === "Minimal" ? 0 : {bl['overlay']}

    readonly property int durationFast: fxProfile === "Minimal" ? 0 : {mot['fast']}
    readonly property int durationNormal: fxProfile === "Minimal" ? 0 : {mot['normal']}
    readonly property int durationCinematic: fxProfile === "Minimal" ? 0 : {mot['cinematic']}
    readonly property string fontFamilyUi: "{tokens['fonts']['ui']['family']}"
    readonly property string fontFamilyMono: "{tokens['fonts']['mono']['family']}"
}}
"""


def generate_plasma_svg_panel(tokens: dict, name: str, radius: int, opacity: float) -> str:
    dark = tokens["colors"]["dark"]
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 128 128" width="128" height="128">
  <defs>
    <linearGradient id="spec" x1="0%" y1="0%" x2="0%" y2="100%">
      <stop offset="0%" stop-color="#FFFFFF" stop-opacity="0.22"/>
      <stop offset="18%" stop-color="#FFFFFF" stop-opacity="0.04"/>
      <stop offset="100%" stop-color="#FFFFFF" stop-opacity="0.0"/>
    </linearGradient>
  </defs>
  <g id="center">
    <rect x="0" y="0" width="128" height="128" rx="{radius}" fill="{dark['bgElevated']}" fill-opacity="{opacity}"/>
    <rect x="0" y="0" width="128" height="128" rx="{radius}" fill="url(#spec)"/>
    <rect x="0.75" y="0.75" width="126.5" height="126.5" rx="{radius}" fill="none" stroke="#FFFFFF" stroke-opacity="0.18" stroke-width="1.5"/>
  </g>
</svg>
"""


def generate_plasma_theme(tokens: dict) -> None:
    pdir = OUT_THEME / "plasma" / "RadiantGlass"
    (pdir / "widgets").mkdir(parents=True, exist_ok=True)
    (pdir / "dialogs").mkdir(parents=True, exist_ok=True)

    meta = {
        "KPlugin": {
            "Authors": [{"Name": "RADIANTFRUIT Engineering"}],
            "Description": "Radiant Glass translucent Plasma 6 desktop theme",
            "Id": "RadiantGlass",
            "License": "CC-BY-SA-4.0",
            "Name": "Radiant Glass",
            "Version": tokens["meta"]["version"],
        }
    }
    (pdir / "metadata.json").write_text(json.dumps(meta, indent=2) + "\n", encoding="utf-8")
    (pdir / "colors").write_text(generate_kde_color_scheme(tokens, "dark"), encoding="utf-8")
    (pdir / "widgets" / "panel-background.svg").write_text(
        generate_plasma_svg_panel(tokens, "panel", tokens["radii"]["card"], 0.78), encoding="utf-8"
    )
    (pdir / "dialogs" / "background.svg").write_text(
        generate_plasma_svg_panel(tokens, "dialog", tokens["radii"]["window"], 0.84), encoding="utf-8"
    )
    (pdir / "widgets" / "button.svg").write_text(
        generate_plasma_svg_panel(tokens, "button", tokens["radii"]["control"], 0.65), encoding="utf-8"
    )


def generate_aurorae_decoration(tokens: dict) -> None:
    adir = OUT_THEME / "aurorae" / "RadiantGlass"
    adir.mkdir(parents=True, exist_ok=True)
    r_win = tokens["radii"]["window"]
    dark = tokens["colors"]["dark"]
    acc = tokens["colors"]["accent"]
    sem = tokens["colors"]["semantic"]

    meta = {
        "KPlugin": {
            "Authors": [{"Name": "RADIANTFRUIT Engineering"}],
            "Description": "Rounded glass KWin window decoration (Aurorae)",
            "Id": "RadiantGlass",
            "License": "CC-BY-SA-4.0",
            "Name": "Radiant Glass",
            "Version": tokens["meta"]["version"],
        }
    }
    (adir / "metadata.json").write_text(json.dumps(meta, indent=2) + "\n", encoding="utf-8")
    (adir / "RadiantGlassrc").write_text(
        f"""[General]
TitleAlignment=Center
ButtonSpacing=8
ButtonMarginTop=6
ButtonHeight=14
ButtonWidth=14
ExplicitButtonSpacer=4
UseTextShadow=false
TitleHeight=28

[Layout]
BorderLeft=0
BorderRight=0
BorderBottom=0
TitleEdgeTop=6
TitleEdgeBottom=4
TitleEdgeLeft=12
TitleEdgeRight=12
TitleBorderLeft=6
TitleBorderRight=6
CornerRadius={r_win}
PaddingTop=16
PaddingBottom=24
PaddingLeft=20
PaddingRight=20
""",
        encoding="utf-8",
    )
    deco_svg = f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 240 80" width="240" height="80">
  <rect x="4" y="4" width="232" height="72" rx="{r_win}" fill="{dark['bgElevated']}" fill-opacity="0.88" stroke="#FFFFFF" stroke-opacity="0.16" stroke-width="1"/>
  <circle cx="26" cy="24" r="6" fill="{sem['danger']}"/>
  <circle cx="46" cy="24" r="6" fill="{sem['warning']}"/>
  <circle cx="66" cy="24" r="6" fill="{sem['success']}"/>
  <rect x="96" y="19" width="48" height="10" rx="5" fill="{acc['primary']}" fill-opacity="0.3"/>
</svg>
"""
    (adir / "decoration.svg").write_text(deco_svg, encoding="utf-8")


def generate_kvantum_style(tokens: dict) -> None:
    kdir = OUT_THEME / "kvantum" / "RadiantGlass"
    kdir.mkdir(parents=True, exist_ok=True)
    dark = tokens["colors"]["dark"]
    acc = tokens["colors"]["accent"]
    r_win = tokens["radii"]["window"]
    r_ctl = tokens["radii"]["control"]
    (kdir / "RadiantGlass.kvconfig").write_text(
        f"""[%General]
author=RADIANTFRUIT Engineering
comment=Radiant Glass translucent Qt style
blurring=true
popup_blurring=true
translucent_windows=true
reduce_window_opacity=8
reduce_menu_opacity=12
menu_shadow_depth=12
tooltip_shadow_depth=8
scroll_width=10
button_indicator=false
rounded_menu=true
submenu_overlap=2

[GeneralColors]
window.color={dark['bgBase']}
base.color={dark['bgElevated']}
alt.base.color={dark['bgBase']}
button.color={dark['bgElevated']}
text.color={dark['textPrimary']}
window.text.color={dark['textPrimary']}
button.text.color={dark['textPrimary']}
highlight.color={acc['primary']}
highlight.text.color={acc['onAccent']}
link.color={tokens['colors']['semantic']['info']}

[Hacks]
transparent_ktitle_label=true
transparent_dolphin_view=true
transparent_pcmanfm_sidepane=true
blur_translucent=true
kcapacitybar_as_progressbar=true
respect_darkness=true

[PanelButtonCommand]
frame.top={r_ctl}
frame.bottom={r_ctl}
frame.left={r_ctl}
frame.right={r_ctl}

[Window]
frame.top={r_win}
frame.bottom={r_win}
frame.left={r_win}
frame.right={r_win}
""",
        encoding="utf-8",
    )
    (kdir / "RadiantGlass.svg").write_text(
        generate_plasma_svg_panel(tokens, "kvantum", r_ctl, 0.85), encoding="utf-8"
    )


def generate_look_and_feel(tokens: dict) -> None:
    ldir = OUT_THEME / "look-and-feel" / "org.radiantfruit.radiantglass"
    (ldir / "contents").mkdir(parents=True, exist_ok=True)
    meta = {
        "KPlugin": {
            "Authors": [{"Name": "RADIANTFRUIT Engineering"}],
            "Description": "RADIANTOS Radiant Glass Global Look-and-Feel",
            "Id": "org.radiantfruit.radiantglass",
            "License": "GPL-3.0-or-later AND CC-BY-SA-4.0",
            "Name": "Radiant Glass",
            "Version": tokens["meta"]["version"],
        },
        "X-Plasma-MainScript": "defaults",
    }
    (ldir / "metadata.json").write_text(json.dumps(meta, indent=2) + "\n", encoding="utf-8")
    (ldir / "contents" / "defaults").write_text(
        """[kdeglobals][KDE]
widgetStyle=kvantum-dark

[kdeglobals][General]
ColorScheme=RadiantGlassDark
font=Inter,10,-1,5,400,0,0,0,0,0
fixed=JetBrains Mono,10,-1,5,400,0,0,0,0,0

[kdeglobals][Icons]
Theme=Radiant

[plasmarc][Theme]
name=RadiantGlass

[kwinrc][org.kde.kdecoration2]
library=org.kde.kwin.aurorae
theme=__aurorae__svg__RadiantGlass
ButtonsOnLeft=XIA
ButtonsOnRight=

[Wallpaper]
Image=radiant-dawn-dark
""",
        encoding="utf-8",
    )


def generate_boot_and_login(tokens: dict) -> None:
    bdir = OUT_THEME / "boot"
    bdir.mkdir(parents=True, exist_ok=True)
    dark = tokens["colors"]["dark"]
    acc = tokens["colors"]["accent"]
    boot_pal = {
        "plymouth_bg": dark["bgBase"],
        "plymouth_accent": acc["primary"],
        "plymouth_text": dark["textPrimary"],
        "grub_bg": dark["bgBase"],
        "grub_fg": dark["textPrimary"],
        "grub_highlight": acc["primary"],
    }
    (bdir / "palettes.json").write_text(json.dumps(boot_pal, indent=2) + "\n", encoding="utf-8")

    # SDDM / Plasma Login Manager palette config
    sddm_dir = OUT_THEME / "login"
    sddm_dir.mkdir(parents=True, exist_ok=True)
    (sddm_dir / "theme.conf").write_text(
        f"""[General]
type=color
color={dark['bgBase']}
accentColor={acc['primary']}
textColor={dark['textPrimary']}
cardColor={dark['glassTint']}
fontFamily={tokens['fonts']['ui']['family']}
studioLogo=/usr/share/pixmaps/radiantfruit-mark.svg
osLogo=/usr/share/pixmaps/radiantos-logo.svg
""",
        encoding="utf-8",
    )

    # Plymouth two-stage script (RADIANTFRUIT© -> RADIANTOS)
    (bdir / "radiantos-boot.script").write_text(
        f"""# RADIANTOS two-stage Plymouth boot splash (generated)
# Stage 1: RADIANTFRUIT© reveal -> Stage 2: RADIANTOS + progress cue
Window.SetBackgroundTopColor(0.043, 0.059, 0.098);
Window.SetBackgroundBottomColor(0.075, 0.098, 0.149);

stage1 = Image.Text("RADIANTFRUIT©", 0.97, 0.98, 0.99, 1, "Inter Bold 24");
stage2 = Image.Text("RADIANTOS", 0.96, 0.62, 0.04, 1, "Inter Bold 30");
sprite1 = Sprite(stage1);
sprite2 = Sprite(stage2);
sprite1.SetPosition(Window.GetWidth()/2 - stage1.GetWidth()/2, Window.GetHeight()/2 - 18, 10);
sprite2.SetPosition(Window.GetWidth()/2 - stage2.GetWidth()/2, Window.GetHeight()/2 - 18, 10);
sprite1.SetOpacity(1);
sprite2.SetOpacity(0);

ticks = 0;
fun refresh_callback() {{
    ticks++;
    if (ticks < 60) {{
        sprite1.SetOpacity(1);
        sprite2.SetOpacity(0);
    }} else {{
        sprite1.SetOpacity(0);
        sprite2.SetOpacity(1);
    }}
}}
Plymouth.SetRefreshFunction(refresh_callback);
""",
        encoding="utf-8",
    )


def main() -> None:
    tokens = json.loads(TOKENS_PATH.read_text(encoding="utf-8"))
    (OUT_THEME / "color-schemes").mkdir(parents=True, exist_ok=True)
    (OUT_THEME / "gtk").mkdir(parents=True, exist_ok=True)
    (OUT_THEME / "qml").mkdir(parents=True, exist_ok=True)

    for mode in ("dark", "light"):
        (OUT_THEME / "color-schemes" / f"RadiantGlass{mode.capitalize()}.colors").write_text(
            generate_kde_color_scheme(tokens, mode), encoding="utf-8"
        )
        (OUT_THEME / "gtk" / f"gtk-{mode}.css").write_text(
            generate_gtk_css(tokens, mode), encoding="utf-8"
        )

    (OUT_THEME / "qml" / "RadiantTheme.qml").write_text(
        generate_qml_singleton(tokens), encoding="utf-8"
    )
    generate_plasma_theme(tokens)
    generate_aurorae_decoration(tokens)
    generate_kvantum_style(tokens)
    generate_look_and_feel(tokens)
    generate_boot_and_login(tokens)
    print(f"Generated complete Radiant Glass theme suite in {OUT_THEME}")


if __name__ == "__main__":
    main()
