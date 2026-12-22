import QtQuick
import QtQuick.Layouts
import org.kde.plasma.plasmoid

PlasmoidItem {
    id: root
    implicitWidth: Math.max(420, dockRow.implicitWidth + 32)
    implicitHeight: 72

    property bool liteProfile: false
    property var pinnedApps: [
        {name: "Dolphin", icon: "system-file-manager"},
        {name: "Kdenlive", icon: "kdenlive"},
        {name: "Blender", icon: "blender"},
        {name: "Krita", icon: "krita"},
        {name: "Ardour", icon: "ardour"},
        {name: "Shot Planner", icon: "radiantos-logo"}
    ]

    Rectangle {
        anchors.fill: parent
        radius: 24
        color: "#B8131926"
        border.color: "#28FFFFFF"
        border.width: 1

        RowLayout {
            id: dockRow
            anchors.centerIn: parent
            spacing: 10

            Repeater {
                model: root.pinnedApps
                delegate: Item {
                    width: 48
                    height: 48
                    Accessible.role: Accessible.Button
                    Accessible.name: modelData.name

                    Rectangle {
                        anchors.fill: parent
                        radius: 14
                        color: mouseArea.containsMouse ? "#33F59E0B" : "#18FFFFFF"
                        scale: (!root.liteProfile && mouseArea.containsMouse) ? 1.15 : 1.0
                        Behavior on scale {
                            enabled: !root.liteProfile
                            NumberAnimation { duration: 120; easing.type: Easing.OutCubic }
                        }
                    }

                    MouseArea {
                        id: mouseArea
                        anchors.fill: parent
                        hoverEnabled: true
                    }
                }
            }
        }
    }
}
