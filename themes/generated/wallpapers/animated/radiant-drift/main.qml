import QtQuick

Item {
    id: wallpaper
    property bool onBattery: false
    property bool windowFullscreen: false
    property bool liteProfile: false
    readonly property bool animate: !onBattery && !windowFullscreen && !liteProfile
    property real phase: 0

    Rectangle {
        anchors.fill: parent
        gradient: Gradient {
            GradientStop { position: 0.0; color: "#0B0F19" }
            GradientStop { position: 1.0; color: "#131926" }
        }
    }

    Rectangle {
        width: parent.width * 0.7
        height: width
        radius: width / 2
        opacity: 0.28
        color: "#38BDF8"
        x: parent.width * 0.15 + Math.sin(wallpaper.phase) * 60
        y: parent.height * 0.1 + Math.cos(wallpaper.phase * 0.7) * 40
    }

    Rectangle {
        width: parent.width * 0.65
        height: width
        radius: width / 2
        opacity: 0.22
        color: "#6366F1"
        x: parent.width * 0.4 - Math.cos(wallpaper.phase * 0.8) * 70
        y: parent.height * 0.25 + Math.sin(wallpaper.phase * 0.6) * 50
    }

    // 30fps cap, pauses cleanly when idle/battery/fullscreen/Lite
    Timer {
        interval: 33
        repeat: true
        running: wallpaper.animate
        onTriggered: wallpaper.phase += 0.006
    }
}
