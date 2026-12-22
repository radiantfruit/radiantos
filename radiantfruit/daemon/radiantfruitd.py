#!/usr/bin/env python3
"""RADIANTFRUIT studio daemon (org.radiantfruit.Studio1) with offline-first SQLite cache."""

from __future__ import annotations

import json
import sqlite3
from pathlib import Path
from typing import Any

DEFAULT_SEED = Path(__file__).resolve().parent.parent / "api" / "seed.json"
DEFAULT_DB = Path.home() / ".local" / "share" / "radiantfruit" / "studio.db"


class StudioCache:
    """Offline-first SQLite store backing org.radiantfruit.Studio1."""

    def __init__(self, db_path: Path = DEFAULT_DB, seed_path: Path = DEFAULT_SEED) -> None:
        self.db_path = db_path
        self.seed_path = seed_path
        self.db_path.parent.mkdir(parents=True, exist_ok=True)
        self.conn = sqlite3.connect(str(self.db_path))
        self.conn.row_factory = sqlite3.Row
        self._init_schema()
        self._seed_if_empty()

    def _init_schema(self) -> None:
        self.conn.executescript(
            """
            CREATE TABLE IF NOT EXISTS projects (
                id TEXT PRIMARY KEY,
                title TEXT NOT NULL,
                status TEXT NOT NULL,
                fps REAL NOT NULL,
                resolution TEXT NOT NULL,
                root_path TEXT NOT NULL
            );
            CREATE TABLE IF NOT EXISTS departments (
                id TEXT PRIMARY KEY,
                name TEXT NOT NULL
            );
            CREATE TABLE IF NOT EXISTS employees (
                id TEXT PRIMARY KEY,
                name TEXT NOT NULL,
                role TEXT NOT NULL,
                department TEXT NOT NULL,
                presence TEXT NOT NULL
            );
            CREATE TABLE IF NOT EXISTS tasks (
                id TEXT PRIMARY KEY,
                project_id TEXT NOT NULL,
                department TEXT NOT NULL,
                assignee_id TEXT NOT NULL,
                title TEXT NOT NULL,
                status TEXT NOT NULL
            );
            CREATE TABLE IF NOT EXISTS call_sheets (
                id TEXT PRIMARY KEY,
                project_id TEXT NOT NULL,
                shoot_day INTEGER NOT NULL,
                date TEXT NOT NULL,
                general_call TEXT NOT NULL,
                location TEXT NOT NULL,
                changes_json TEXT NOT NULL
            );
            """
        )
        self.conn.commit()

    def _seed_if_empty(self) -> None:
        count = self.conn.execute("SELECT COUNT(*) FROM projects").fetchone()[0]
        if count > 0 or not self.seed_path.exists():
            return
        seed = json.loads(self.seed_path.read_text(encoding="utf-8"))
        for d in seed["departments"]:
            self.conn.execute("INSERT INTO departments (id, name) VALUES (?, ?)", (d["id"], d["name"]))
        for p in seed["projects"]:
            self.conn.execute(
                "INSERT INTO projects (id, title, status, fps, resolution, root_path) VALUES (?, ?, ?, ?, ?, ?)",
                (p["id"], p["title"], p["status"], p["fps"], p["resolution"], p["root_path"]),
            )
        for e in seed["employees"]:
            self.conn.execute(
                "INSERT INTO employees (id, name, role, department, presence) VALUES (?, ?, ?, ?, ?)",
                (e["id"], e["name"], e["role"], e["department"], e["presence"]),
            )
        for t in seed["tasks"]:
            self.conn.execute(
                "INSERT INTO tasks (id, project_id, department, assignee_id, title, status) VALUES (?, ?, ?, ?, ?, ?)",
                (t["id"], t["project_id"], t["department"], t["assignee_id"], t["title"], t["status"]),
            )
        for c in seed["call_sheets"]:
            self.conn.execute(
                "INSERT INTO call_sheets (id, project_id, shoot_day, date, general_call, location, changes_json) VALUES (?, ?, ?, ?, ?, ?, ?)",
                (c["id"], c["project_id"], c["shoot_day"], c["date"], c["general_call"], c["location"], json.dumps(c["changes"])),
            )
        self.conn.commit()

    def list_rows(self, table: str) -> list[dict[str, Any]]:
        if table not in {"projects", "departments", "employees", "tasks", "call_sheets"}:
            raise ValueError(f"Invalid table: {table}")
        rows = self.conn.execute(f"SELECT * FROM {table}").fetchall()
        return [dict(r) for r in rows]


def run_dbus_service() -> None:
    from dasbus.connection import SessionMessageBus
    from gi.repository import GLib

    cache = StudioCache()

    class Studio1:
        __dbus_xml__ = """
        <node>
          <interface name="org.radiantfruit.Studio1">
            <method name="GetProjectsJson">
              <arg type="s" name="result" direction="out"/>
            </method>
            <method name="GetDepartmentsJson">
              <arg type="s" name="result" direction="out"/>
            </method>
            <method name="GetEmployeesJson">
              <arg type="s" name="result" direction="out"/>
            </method>
            <method name="GetTasksJson">
              <arg type="s" name="result" direction="out"/>
            </method>
          </interface>
        </node>
        """

        def GetProjectsJson(self) -> str:
            return json.dumps(cache.list_rows("projects"))

        def GetDepartmentsJson(self) -> str:
            return json.dumps(cache.list_rows("departments"))

        def GetEmployeesJson(self) -> str:
            return json.dumps(cache.list_rows("employees"))

        def GetTasksJson(self) -> str:
            return json.dumps(cache.list_rows("tasks"))

    bus = SessionMessageBus()
    bus.publish_object("/org/radiantfruit/Studio1", Studio1())
    bus.register_service("org.radiantfruit.Studio1")
    GLib.MainLoop().run()


if __name__ == "__main__":
    run_dbus_service()
