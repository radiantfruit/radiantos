import QtQuick
import QtQuick.Controls
import QtQuick.Layouts

ApplicationWindow {
    id: win
    visible: true
    width: 900
    height: 560
    title: "RADIANTFRUIT Shot Planner"
    color: "#0B0F19"

    ColumnLayout {
        anchors.fill: parent
        anchors.margins: 20
        spacing: 12

        Label {
            text: "Shot Planner — Scenes / Shots / Divisions"
            color: "#F8FAFC"
            font.pixelSize: 18
            font.bold: true
            Accessible.role: Accessible.Heading
            Accessible.name: text
        }

        ListView {
            Layout.fillWidth: true
            Layout.fillHeight: true
            model: ListModel {
                ListElement { scene: "12"; shot: "12A"; division: "Wide"; camera: "ARRI Alexa 35"; lens: "35mm"; status: "Planned" }
                ListElement { scene: "12"; shot: "12B"; division: "Close-Up"; camera: "ARRI Alexa 35"; lens: "85mm"; status: "Ready" }
            }
            delegate: Rectangle {
                width: ListView.view.width
                height: 44
                radius: 10
                color: "#131926"
                border.color: "#22FFFFFF"
                border.width: 1
                RowLayout {
                    anchors.fill: parent
                    anchors.margins: 12
                    Label { text: "Sc " + scene + " / " + shot; color: "#F59E0B"; font.bold: true; Layout.preferredWidth: 110 }
                    Label { text: division; color: "#F8FAFC"; Layout.preferredWidth: 110 }
                    Label { text: camera + " (" + lens + ")"; color: "#CBD5E1"; Layout.fillWidth: true }
                    Label { text: status; color: "#10B981" }
                }
            }
        }
    }
}
