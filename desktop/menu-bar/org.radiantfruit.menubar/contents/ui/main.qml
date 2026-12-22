import QtQuick
import QtQuick.Layouts
import org.kde.plasma.plasmoid

PlasmoidItem {
    id: root
    implicitWidth: 1280
    implicitHeight: 34

    property string activeAppTitle: "RADIANTOS"
    property string activeDepartment: "Cinematography"

    Rectangle {
        anchors.fill: parent
        color: "#CC0B0F19"
        border.color: "#1FFFFFFF"
        border.width: 1

        RowLayout {
            anchors.fill: parent
            anchors.leftMargin: 14
            anchors.rightMargin: 14
            spacing: 14

            Text {
                text: "RADIANTOS"
                color: "#F59E0B"
                font.bold: true
                font.pixelSize: 13
                Accessible.role: Accessible.Button
                Accessible.name: "RADIANTOS System Menu"
            }
            Text {
                text: root.activeAppTitle
                color: "#F8FAFC"
                font.pixelSize: 13
                Accessible.role: Accessible.StaticText
                Accessible.name: text
            }
            Item { Layout.fillWidth: true }
            Text {
                text: root.activeDepartment
                color: "#CBD5E1"
                font.pixelSize: 12
                Accessible.role: Accessible.Button
                Accessible.name: "Active Department: " + root.activeDepartment
            }
            Text {
                text: "Control"
                color: "#F8FAFC"
                font.pixelSize: 12
                Accessible.role: Accessible.Button
                Accessible.name: "Toggle Control Centre"
            }
            Text {
                text: "Alerts"
                color: "#F8FAFC"
                font.pixelSize: 12
                Accessible.role: Accessible.Button
                Accessible.name: "Toggle Notification Centre"
            }
        }
    }
}
