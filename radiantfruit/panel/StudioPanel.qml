import QtQuick
import QtQuick.Controls
import QtQuick.Layouts

Rectangle {
    id: panel
    width: 340
    height: 760
    radius: 16
    color: "#CC0B0F19"
    border.color: "#24FFFFFF"
    border.width: 1

    property bool collapsed: false
    property string studioName: "RADIANTFRUIT Demo Studio"

    Accessible.role: Accessible.Pane
    Accessible.name: "RADIANTFRUIT Studio Panel"

    ColumnLayout {
        anchors.fill: parent
        anchors.margins: 16
        spacing: 12

        Label {
            text: panel.studioName
            color: "#F8FAFC"
            font.pixelSize: 16
            font.bold: true
            Accessible.role: Accessible.Heading
            Accessible.name: text
        }

        TabBar {
            id: tabs
            Layout.fillWidth: true
            TabButton { text: "Projects" }
            TabButton { text: "Crew" }
            TabButton { text: "Tasks" }
            TabButton { text: "Call Sheet" }
        }

        StackLayout {
            Layout.fillWidth: true
            Layout.fillHeight: true
            currentIndex: tabs.currentIndex

            Label { text: "Solar Drift (4K 24fps) • Glass Horizon (Post/VFX)"; color: "#CBD5E1"; wrapMode: Text.WordWrap }
            Label { text: "12 Crew Members • 9 Departments • Offline Seed Ready"; color: "#CBD5E1"; wrapMode: Text.WordWrap }
            Label { text: "3 Active Production Tasks"; color: "#CBD5E1"; wrapMode: Text.WordWrap }
            Label { text: "Day 14 Call Sheet: 06:30 Stage B (Changed from 07:00)"; color: "#FBBF24"; wrapMode: Text.WordWrap }
        }
    }
}
