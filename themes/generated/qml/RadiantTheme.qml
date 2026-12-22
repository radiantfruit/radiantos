pragma Singleton
import QtQuick

QtObject {
    property bool darkMode: true
    property string fxProfile: "Balanced"

    readonly property color bgBase: darkMode ? "#0B0F19" : "#F1F5F9"
    readonly property color bgElevated: darkMode ? "#131926" : "#FFFFFF"
    readonly property color glassTint: darkMode ? "rgba(19, 25, 38, 0.72)" : "rgba(255, 255, 255, 0.76)"
    readonly property color scrim: darkMode ? "rgba(11, 15, 25, 0.78)" : "rgba(248, 250, 252, 0.84)"
    readonly property color textPrimary: darkMode ? "#F8FAFC" : "#0F172A"
    readonly property color textSecondary: darkMode ? "#CBD5E1" : "#334155"
    readonly property color textMuted: darkMode ? "#94A3B8" : "#64748B"
    readonly property color borderSubtle: darkMode ? "rgba(255, 255, 255, 0.14)" : "rgba(15, 23, 42, 0.12)"
    readonly property color innerHighlight: darkMode ? "#2EFFFFFF" : "#66FFFFFF"

    readonly property color accentPrimary: "#F59E0B"
    readonly property color accentHover: "#FBBF24"
    readonly property color accentPressed: "#D97706"
    readonly property color accentSecondary: "#F97316"
    readonly property color onAccent: "#0B0F19"

    readonly property color success: "#10B981"
    readonly property color warning: "#F59E0B"
    readonly property color danger: "#EF4444"
    readonly property color info: "#38BDF8"

    readonly property int radiusControl: 10
    readonly property int radiusCard: 14
    readonly property int radiusWindow: 16
    readonly property int radiusDock: 24

    readonly property int spaceXs: 4
    readonly property int spaceSm: 8
    readonly property int spaceMd: 12
    readonly property int spaceLg: 16
    readonly property int spaceXl: 24

    readonly property int blurSubtle: fxProfile === "Lite" || fxProfile === "Minimal" ? 0 : 16
    readonly property int blurPanel: fxProfile === "Lite" || fxProfile === "Minimal" ? 0 : 28
    readonly property int blurOverlay: fxProfile === "Lite" || fxProfile === "Minimal" ? 0 : 40

    readonly property int durationFast: fxProfile === "Minimal" ? 0 : 120
    readonly property int durationNormal: fxProfile === "Minimal" ? 0 : 200
    readonly property int durationCinematic: fxProfile === "Minimal" ? 0 : 340
    readonly property string fontFamilyUi: "Inter"
    readonly property string fontFamilyMono: "JetBrains Mono"
}
