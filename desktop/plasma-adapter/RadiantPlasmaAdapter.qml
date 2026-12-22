// Single isolated adapter wrapping Plasma 6 TaskManager private QML API (ADR-003).
// Checked at build/CI time so Plasma upgrades fail loudly instead of silently.
import QtQuick
import org.kde.plasma.private.taskmanager as TaskManager

Item {
    id: adapter
    property alias tasksModel: tasksModelInstance

    TaskManager.TasksModel {
        id: tasksModelInstance
        sortMode: TaskManager.TasksModel.SortVirtualDesktop
        groupMode: TaskManager.TasksModel.GroupApplications
    }
}
