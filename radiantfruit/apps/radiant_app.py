#!/usr/bin/env python3
"""radiant-app: CLI & Qt/QML launcher for all 14 RADIANTFRUIT studio production apps."""

from __future__ import annotations

import argparse
import json
import os
import sqlite3
from pathlib import Path

from radiantfruit.apps.studio_suite import APP_REGISTRY, ProductionSuiteStore


def launch_studio(qml_file: Path, store: ProductionSuiteStore) -> bool:
    """Run the QML shell with a Python bridge to the shared SQLite database."""
    try:
        from PySide6.QtCore import QObject, Slot
        from PySide6.QtGui import QGuiApplication
        from PySide6.QtQml import QQmlApplicationEngine
    except ImportError:
        return False

    class ProductionStoreBridge(QObject):
        @Slot(str, str, result="QVariantList")
        def listItems(self, app_slug: str, project_id: str) -> list[dict]:
            return store.list_items(app_slug, project_id)

        @Slot(str, str, list, result=bool)
        def addItem(self, app_slug: str, project_id: str, values: list) -> bool:
            try:
                store.add_qml_item(app_slug, project_id, values)
                return True
            except (TypeError, ValueError, KeyError, sqlite3.Error):
                return False

        @Slot(str, int, result=bool)
        def removeItem(self, app_slug: str, item_id: int) -> bool:
            try:
                return store.delete_item(app_slug, item_id)
            except (TypeError, ValueError, KeyError, sqlite3.Error):
                return False

    app = QGuiApplication([])
    engine = QQmlApplicationEngine()
    bridge = ProductionStoreBridge()
    engine.rootContext().setContextProperty("productionStore", bridge)
    engine.load(str(qml_file))
    if not engine.rootObjects():
        return False
    app.exec()
    return True


def main() -> None:
    parser = argparse.ArgumentParser(prog="radiant-app")
    parser.add_argument("app", nargs="?", help="App slug (e.g. story, screenplay, call_sheet)")
    parser.add_argument("--list", action="store_true", help="List all 14 pre-installed apps")
    parser.add_argument("--dump", action="store_true", help="Dump stored rows as JSON")
    parser.add_argument("--project", default="proj-solar-drift", help="Project ID filter")
    args = parser.parse_args()

    store = ProductionSuiteStore()
    store.seed_demo()

    if args.list or not args.app:
        print(json.dumps(store.list_apps(), indent=2))
        return

    if args.app not in APP_REGISTRY:
        raise SystemExit(f"Unknown app '{args.app}'. Use --list to see all 14 apps.")

    if args.dump:
        print(json.dumps(store.list_items(args.app, args.project), indent=2))
        return

    qml_file = Path(__file__).resolve().parent / "StudioSuiteApp.qml"
    if (os.environ.get("WAYLAND_DISPLAY") or os.environ.get("DISPLAY")) and launch_studio(qml_file, store):
        return
    meta = APP_REGISTRY[args.app]
    print(f"=== {meta['name']} ({meta['category']}) ===")
    print(json.dumps(store.list_items(args.app, args.project), indent=2))


if __name__ == "__main__":
    main()
