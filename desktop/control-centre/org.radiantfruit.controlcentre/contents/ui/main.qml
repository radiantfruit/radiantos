import QtQuick
import QtQuick.Layouts
import org.kde.plasma.plasmoid

PlasmoidItem {
    id: root
    implicitWidth: 340
    implicitHeight: 420

    property var modules: [
        {name: "Wi-Fi", backend: "NetworkManager", status: "Connected"},
        {name: "Bluetooth", backend: "BlueZ", status: "On"},
        {name: "Audio", backend: "PipeWire", status: "Ready"},
        {name: "Display", backend: "KScreen", status: "Auto"},
        {name: "Power", backend: "power-profiles-daemon", status: "Balanced"},
        {name: "Focus", backend: "Notification Filter", status: "Off"},
        {name: "FX Profile", backend: "radiant-fxd", status: "Balanced"}
    ]

    Rectangle {
        anchors.fill: parent
        radius: 16
        color: "#D40B0F19"
        border.color: "#26FFFFFF"
        border.width: 1

        GridLayout {
            anchors.fill: parent
            anchors.margins: 14
            columns: 2
            columnSpacing: 10
            rowSpacing: 10

            Repeater {
                model: root.modules
                delegate: Rectangle {
                    Layout.fillWidth: true
                    implicitHeight: 64
                    radius: 10
                    color: "#18FFFFFF"
                    border.color: "#22FFFFFF"
                    border.width: 1
                    Accessible.role: Accessible.Button
                    Accessible.name: modelData.name + ": " + modelData.status

                    ColumnLayout {
                        anchors.centerIn: parent
                        spacing: 2
                        Text { text: modelData.name; color: "#F8FAFC"; font.bold: true; font.pixelSize: 13 }
                        Text { text: modelData.status; color: "#FBBF24"; font.pixelSize: 11 }
                    }
                }
            }
        }
    }
}
