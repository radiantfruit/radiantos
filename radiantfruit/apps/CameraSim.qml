import QtQuick
import QtQuick.Controls
import QtQuick.Layouts

ApplicationWindow {
    id: win
    visible: true
    width: 720
    height: 480
    title: "RADIANTFRUIT Camera Simulator"
    color: "#0B0F19"

    ColumnLayout {
        anchors.fill: parent
        anchors.margins: 20
        spacing: 14

        Label {
            text: "Camera Simulator — Sensor, Focal Length & DoF"
            color: "#F8FAFC"
            font.pixelSize: 18
            font.bold: true
            Accessible.role: Accessible.Heading
            Accessible.name: text
        }

        RowLayout {
            spacing: 12
            ComboBox { id: sensor; model: ["Full Frame (36x24mm)", "ARRI Alexa 35 (Super 35)", "RED V-Raptor VV", "Micro Four Thirds"]; Layout.preferredWidth: 240 }
            SpinBox { id: focal; from: 12; to: 300; value: 50; textFromValue: function(v) { return v + " mm" } }
            SpinBox { id: dist; from: 1; to: 100; value: 3; textFromValue: function(v) { return v + " m" } }
        }

        Rectangle {
            Layout.fillWidth: true
            Layout.fillHeight: true
            radius: 14
            color: "#131926"
            border.color: "#22FFFFFF"
            border.width: 1
            Label {
                anchors.centerIn: parent
                text: "Frustum preview bound to radiantfruit/apps/camera_sim.py optics engine\nSensor: " + sensor.currentText + " | Lens: " + focal.value + "mm | Focus: " + dist.value + "m"
                color: "#CBD5E1"
                horizontalAlignment: Text.AlignHCenter
            }
        }
    }
}
