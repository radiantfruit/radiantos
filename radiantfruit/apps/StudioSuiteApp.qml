import QtQuick
import QtQuick.Controls
import QtQuick.Layouts

ApplicationWindow {
    id: win
    visible: true
    width: 1180
    height: 740
    title: "RADIANTFRUIT© Studio Production Suite"
    color: "#0B0F19"

    property int selectedIndex: 0
    property string searchQuery: ""
    property string activeProject: "proj-solar-drift"
    property string statusMessage: "Connected to production.db"

    readonly property var appDefs: [
        { slug: "story", name: "Story", group: "Pre-Production", fields: ["Title", "Act", "Beat", "Logline", "Status"], columns: ["title", "act", "beat", "logline", "status"], sample: ["Solar Drift", "Act I", "Inciting Incident", "A deep-space scout detects an impossible sunrise.", "Approved"] },
        { slug: "screenplay", name: "Screenplay", group: "Pre-Production", fields: ["Scene", "Slugline", "Pages", "Content", "Status"], columns: ["scene_no", "slugline", "pages", "content_fountain", "status"], sample: ["12", "EXT. DESERT RIDGE - DAWN", "1.5", "ARIA adjusts her anamorphic viewfinder as dust catches the first amber ray.", "Locked"] },
        { slug: "shot_division", name: "Shot Division", group: "Pre-Production", fields: ["Scene", "Code", "Framing", "Movement", "Duration (s)"], columns: ["scene_no", "division_code", "framing", "movement", "duration_sec"], sample: ["12", "12A", "Extreme Wide", "Slow Dolly In", "6.0"] },
        { slug: "references", name: "References", group: "Pre-Production", fields: ["Board", "Title", "URI", "Palette", "Tags"], columns: ["board", "title", "uri", "palette_hex", "tags"], sample: ["Golden Hour Looks", "Amber Horizon Flare", "file:///srv/projects/solar-drift/refs/dawn.jpg", "#F59E0B,#0B0F19", "anamorphic,lighting"] },
        { slug: "character_card", name: "Character Card", group: "Pre-Production", fields: ["Name", "Role", "Actor", "Arc Summary", "Wardrobe"], columns: ["name", "role", "actor", "arc_summary", "wardrobe_notes"], sample: ["Aria Vance", "Lead", "TBD", "Moves from caution to bold discovery", "Flight jacket v2"] },
        { slug: "shot_planner", name: "Shot Planner", group: "Pre-Production", fields: ["Scene", "Shot", "Division", "Camera", "Lens (mm)"], columns: ["scene_no", "shot_no", "division", "camera", "lens_mm"], sample: ["12", "12A", "Wide", "ARRI Alexa 35", "35.0"] },
        { slug: "call_sheet", name: "Call Sheet", group: "Production", fields: ["Day", "Date", "General Call", "Location", "Scenes"], columns: ["shoot_day", "shoot_date", "general_call", "location", "scenes_csv"], sample: ["14", "2026-12-20", "06:30", "Stage B / Desert Lot", "12,13A"] },
        { slug: "unit_management", name: "Unit Management", group: "Production", fields: ["Unit", "Director", "Location", "Call Time", "Crew"], columns: ["unit_name", "director", "location", "call_time", "crew_count"], sample: ["Main Unit A", "Aria Vance", "Stage B", "06:30", "28"] },
        { slug: "inventory", name: "Production Inventory Management", group: "Production", fields: ["Asset Tag", "Name", "Category", "Unit", "Status"], columns: ["asset_tag", "name", "category", "assigned_unit", "status"], sample: ["CAM-001", "ARRI Alexa 35 Package", "Camera", "Main Unit A", "Checked Out"] },
        { slug: "finance", name: "Finance Manager", group: "Production", fields: ["Category", "Description", "Type", "Amount", "Status"], columns: ["category", "description", "entry_type", "amount", "status"], sample: ["Camera", "Anamorphic lens kit week 1", "expense", "12500", "Approved"] },
        { slug: "editor_sheet", name: "Editor Sheet", group: "Post-Production", fields: ["Reel", "TC In", "TC Out", "Clip", "Rating"], columns: ["reel", "timecode_in", "timecode_out", "clip_name", "select_rating"], sample: ["R1", "01:02:14:00", "01:02:20:12", "A014C003_261220.mxf", "5"] },
        { slug: "media_viewer", name: "Media Viewer", group: "Post-Production", fields: ["Filename", "Type", "Resolution", "Codec", "Proxy"], columns: ["filename", "media_type", "resolution", "codec", "proxy_ready"], sample: ["A014C003.mxf", "video", "4096x2160", "ProRes 4444", "1"] },
        { slug: "account_manager", name: "Account Manager", group: "Studio", fields: ["Username", "Display Name", "Role", "Department", "Permissions"], columns: ["username", "display_name", "role", "department", "permissions"], sample: ["aria.vance", "Aria Vance", "Director", "Direction", "admin"] },
        { slug: "employee_manager", name: "Employee Manager", group: "Studio", fields: ["Code", "Full Name", "Role", "Department", "Presence"], columns: ["emp_code", "full_name", "role", "department", "presence"], sample: ["EMP-001", "Marcus Chen", "DP", "Cinematography", "on-set"] }
    ]

    readonly property var currentApp: appDefs[selectedIndex]

    ListModel { id: recordEntries }

    function loadRecords() {
        recordEntries.clear()
        var rows = productionStore.listItems(currentApp.slug, activeProject)
        for (var r = 0; r < rows.length; r++) {
            var values = []
            for (var c = 0; c < currentApp.columns.length; c++)
                values.push(rows[r][currentApp.columns[c]] === undefined ? "" : rows[r][currentApp.columns[c]])
            recordEntries.append({ recordId: rows[r].id, values: values.join("  |  ") })
        }
    }

    Component.onCompleted: loadRecords()

    RowLayout {
        anchors.fill: parent
        anchors.margins: 16
        spacing: 14

        // Sidebar: 14 apps grouped by stage
        Rectangle {
            Layout.preferredWidth: 272
            Layout.fillHeight: true
            radius: 16
            color: "#131926"
            border.color: "#24FFFFFF"
            border.width: 1

            ColumnLayout {
                anchors.fill: parent
                anchors.margins: 12
                spacing: 8

                Label {
                    text: "RADIANTFRUIT©"
                    color: "#F59E0B"
                    font.bold: true
                    font.pixelSize: 16
                    Accessible.role: Accessible.Heading
                    Accessible.name: text
                }

                Label {
                    text: "Project: " + win.activeProject
                    color: "#94A3B8"
                    font.pixelSize: 11
                }

                TextField {
                    Layout.fillWidth: true
                    placeholderText: "Filter 14 studio apps..."
                    onTextChanged: win.searchQuery = text.toLowerCase()
                    Accessible.role: Accessible.EditableText
                    Accessible.name: "Filter studio apps"
                }

                ListView {
                    Layout.fillWidth: true
                    Layout.fillHeight: true
                    clip: true
                    model: win.appDefs
                    delegate: ItemDelegate {
                        width: ListView.view.width
                        visible: win.searchQuery === "" || modelData.name.toLowerCase().indexOf(win.searchQuery) !== -1
                        height: visible ? implicitHeight : 0
                        text: modelData.name
                        highlighted: index === win.selectedIndex
                        onClicked: {
                            win.selectedIndex = index
                            win.loadRecords()
                            win.statusMessage = "Loaded " + modelData.name + " (" + modelData.group + ")"
                        }
                        Accessible.role: Accessible.ListItem
                        Accessible.name: modelData.name + ", " + modelData.group
                    }
                }
            }
        }

        // Main Workspace: Header + Quick-Add Form + Table Rows + Status Bar
        Rectangle {
            Layout.fillWidth: true
            Layout.fillHeight: true
            radius: 16
            color: "#131926"
            border.color: "#24FFFFFF"
            border.width: 1

            ColumnLayout {
                anchors.fill: parent
                anchors.margins: 22
                spacing: 14

                RowLayout {
                    Layout.fillWidth: true
                    ColumnLayout {
                        spacing: 2
                        Label {
                            text: win.currentApp.name
                            color: "#F8FAFC"
                            font.bold: true
                            font.pixelSize: 22
                            Accessible.role: Accessible.Heading
                            Accessible.name: text
                        }
                        Label {
                            text: win.currentApp.group + "  •  Backend: radiantfruit.apps.studio_suite (" + win.currentApp.slug + ")"
                            color: "#94A3B8"
                            font.pixelSize: 12
                        }
                    }
                    Item { Layout.fillWidth: true }
                    Button {
                        text: "Export"
                        onClicked: win.statusMessage = "Use CLI: radiant-app " + win.currentApp.slug + " --dump"
                        Accessible.role: Accessible.Button
                        Accessible.name: "Export current app data"
                    }
                }

                // Dynamic Add-Record Form
                Rectangle {
                    Layout.fillWidth: true
                    radius: 12
                    color: "#0B0F19"
                    border.color: "#1EFFFFFF"
                    border.width: 1
                    implicitHeight: formCol.implicitHeight + 24

                    ColumnLayout {
                        id: formCol
                        anchors.fill: parent
                        anchors.margins: 12
                        spacing: 10

                        Label { text: "New Entry"; color: "#FBBF24"; font.bold: true; font.pixelSize: 12 }

                        GridLayout {
                            Layout.fillWidth: true
                            columns: 3
                            columnSpacing: 10
                            rowSpacing: 8

                            Repeater {
                                id: fieldRepeater
                                model: win.currentApp.fields
                                delegate: ColumnLayout {
                                    Layout.fillWidth: true
                                    spacing: 3
                                    Label { text: modelData; color: "#CBD5E1"; font.pixelSize: 11 }
                                    TextField {
                                        Layout.fillWidth: true
                                        placeholderText: win.currentApp.sample[index] || ""
                                        Accessible.role: Accessible.EditableText
                                        Accessible.name: modelData
                                    }
                                }
                            }
                        }

                        RowLayout {
                            Layout.fillWidth: true
                            Item { Layout.fillWidth: true }
                            Button {
                                text: "Add Record"
                                onClicked: {
                                    var vals = []
                                    for (var i = 0; i < fieldRepeater.count; i++) {
                                        var item = fieldRepeater.itemAt(i)
                                        var tf = item.children[1]
                                        vals.push(tf.text !== "" ? tf.text : (win.currentApp.sample[i] || ""))
                                        tf.text = ""
                                    }
                                    if (productionStore.addItem(win.currentApp.slug, win.activeProject, vals)) {
                                        win.loadRecords()
                                        win.statusMessage = "Saved to production.db"
                                    } else {
                                        win.statusMessage = "Could not save record to production.db"
                                    }
                                }
                                Accessible.role: Accessible.Button
                                Accessible.name: "Add record"
                            }
                        }
                    }
                }

                // Records List
                Label {
                    text: win.currentApp.fields.join("   |   ")
                    color: "#94A3B8"
                    font.pixelSize: 11
                    font.bold: true
                }

                ListView {
                    Layout.fillWidth: true
                    Layout.fillHeight: true
                    clip: true
                    spacing: 6
                    model: recordEntries
                    delegate: Rectangle {
                        width: ListView.view.width
                        height: 44
                        radius: 10
                        color: "#1B2336"
                        border.color: "#1AFFFFFF"
                        border.width: 1
                        RowLayout {
                            anchors.fill: parent
                            anchors.leftMargin: 12
                            anchors.rightMargin: 12
                            Label {
                                text: model.values
                                color: "#F8FAFC"
                                font.pixelSize: 12
                                elide: Text.ElideRight
                                Layout.fillWidth: true
                            }
                            Button {
                                text: "Remove"
                                onClicked: {
                                    if (productionStore.removeItem(win.currentApp.slug, model.recordId)) {
                                        win.loadRecords()
                                        win.statusMessage = "Removed record from production.db"
                                    } else {
                                        win.statusMessage = "Could not remove record"
                                    }
                                }
                                Accessible.role: Accessible.Button
                                Accessible.name: "Remove record"
                            }
                        }
                    }
                }

                Label {
                    text: win.statusMessage
                    color: "#10B981"
                    font.pixelSize: 11
                }
            }
        }
    }
}
