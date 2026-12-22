#!/usr/bin/env python3
"""RADIANTFRUIT Production Suite: offline-first SQLite backends for all 14 studio apps.

Apps included:
1. Story              (story)
2. Screenplay         (screenplay)
3. Shot Division      (shot_division)
4. References         (references)
5. Call Sheet         (call_sheet)
6. Editor Sheet       (editor_sheet)
7. Character Card     (character_card)
8. Unit Management    (unit_management)
9. Production Inventory Management (inventory)
10. Shot Planner      (shot_planner — delegates to shot_planner.py)
11. Finance Manager   (finance)
12. Media Viewer      (media_viewer)
13. Account Manager   (account_manager)
14. Employee Manager  (employee_manager)
"""

from __future__ import annotations

import json
import sqlite3
from pathlib import Path
from typing import Any

from radiantfruit.apps.shot_planner import ShotPlannerStore

DEFAULT_DB = Path.home() / ".local" / "share" / "radiantfruit" / "production.db"

APP_REGISTRY: dict[str, dict[str, str]] = {
    "story": {"name": "Story", "table": "stories", "category": "Pre-Production"},
    "screenplay": {"name": "Screenplay", "table": "screenplay_scenes", "category": "Pre-Production"},
    "shot_division": {"name": "Shot Division", "table": "shot_divisions", "category": "Pre-Production"},
    "references": {"name": "References", "table": "references_items", "category": "Pre-Production"},
    "call_sheet": {"name": "Call Sheet", "table": "call_sheets", "category": "Production"},
    "editor_sheet": {"name": "Editor Sheet", "table": "editor_sheets", "category": "Post-Production"},
    "character_card": {"name": "Character Card", "table": "characters", "category": "Pre-Production"},
    "unit_management": {"name": "Unit Management", "table": "units", "category": "Production"},
    "inventory": {"name": "Production Inventory Management", "table": "inventory_items", "category": "Production"},
    "shot_planner": {"name": "Shot Planner", "table": "shots", "category": "Pre-Production"},
    "finance": {"name": "Finance Manager", "table": "finance_entries", "category": "Production"},
    "media_viewer": {"name": "Media Viewer", "table": "media_assets", "category": "Post-Production"},
    "account_manager": {"name": "Account Manager", "table": "accounts", "category": "Studio"},
    "employee_manager": {"name": "Employee Manager", "table": "employees", "category": "Studio"},
}

# The QML forms use concise labels; keep their SQLite columns in one place so
# the UI and the production database share the same field order.
QML_COLUMNS: dict[str, tuple[str, ...]] = {
    "story": ("title", "act", "beat", "logline", "status"),
    "screenplay": ("scene_no", "slugline", "pages", "content_fountain", "status"),
    "shot_division": ("scene_no", "division_code", "framing", "movement", "duration_sec"),
    "references": ("board", "title", "uri", "palette_hex", "tags"),
    "character_card": ("name", "role", "actor", "arc_summary", "wardrobe_notes"),
    "shot_planner": ("scene_no", "shot_no", "division", "camera", "lens_mm"),
    "call_sheet": ("shoot_day", "shoot_date", "general_call", "location", "scenes_csv"),
    "unit_management": ("unit_name", "director", "location", "call_time", "crew_count"),
    "inventory": ("asset_tag", "name", "category", "assigned_unit", "status"),
    "finance": ("category", "description", "entry_type", "amount", "status"),
    "editor_sheet": ("reel", "timecode_in", "timecode_out", "clip_name", "select_rating"),
    "media_viewer": ("filename", "media_type", "resolution", "codec", "proxy_ready"),
    "account_manager": ("username", "display_name", "role", "department", "permissions"),
    "employee_manager": ("emp_code", "full_name", "role", "department", "presence"),
}

SCHEMA_SQL = """
CREATE TABLE IF NOT EXISTS stories (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    project_id TEXT NOT NULL,
    title TEXT NOT NULL,
    act TEXT NOT NULL,
    beat TEXT NOT NULL,
    logline TEXT NOT NULL,
    status TEXT NOT NULL DEFAULT 'draft'
);
CREATE TABLE IF NOT EXISTS screenplay_scenes (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    project_id TEXT NOT NULL,
    scene_no TEXT NOT NULL,
    slugline TEXT NOT NULL,
    content_fountain TEXT NOT NULL,
    pages REAL NOT NULL DEFAULT 1.0,
    status TEXT NOT NULL DEFAULT 'draft'
);
CREATE TABLE IF NOT EXISTS shot_divisions (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    project_id TEXT NOT NULL,
    scene_no TEXT NOT NULL,
    division_code TEXT NOT NULL,
    framing TEXT NOT NULL,
    movement TEXT NOT NULL,
    duration_sec REAL NOT NULL DEFAULT 4.0,
    status TEXT NOT NULL DEFAULT 'planned'
);
CREATE TABLE IF NOT EXISTS references_items (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    project_id TEXT NOT NULL,
    board TEXT NOT NULL,
    title TEXT NOT NULL,
    uri TEXT NOT NULL,
    palette_hex TEXT NOT NULL DEFAULT '',
    tags TEXT NOT NULL DEFAULT ''
);
CREATE TABLE IF NOT EXISTS call_sheets (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    project_id TEXT NOT NULL,
    shoot_day INTEGER NOT NULL,
    shoot_date TEXT NOT NULL,
    general_call TEXT NOT NULL,
    location TEXT NOT NULL,
    scenes_csv TEXT NOT NULL DEFAULT '',
    changes_json TEXT NOT NULL DEFAULT '[]'
);
CREATE TABLE IF NOT EXISTS editor_sheets (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    project_id TEXT NOT NULL,
    reel TEXT NOT NULL,
    timecode_in TEXT NOT NULL,
    timecode_out TEXT NOT NULL,
    clip_name TEXT NOT NULL,
    notes TEXT NOT NULL DEFAULT '',
    select_rating INTEGER NOT NULL DEFAULT 3,
    status TEXT NOT NULL DEFAULT 'review'
);
CREATE TABLE IF NOT EXISTS characters (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    project_id TEXT NOT NULL,
    name TEXT NOT NULL,
    role TEXT NOT NULL,
    actor TEXT NOT NULL DEFAULT '',
    arc_summary TEXT NOT NULL DEFAULT '',
    wardrobe_notes TEXT NOT NULL DEFAULT ''
);
CREATE TABLE IF NOT EXISTS units (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    project_id TEXT NOT NULL,
    unit_name TEXT NOT NULL,
    director TEXT NOT NULL,
    location TEXT NOT NULL,
    call_time TEXT NOT NULL,
    crew_count INTEGER NOT NULL DEFAULT 1,
    status TEXT NOT NULL DEFAULT 'standby'
);
CREATE TABLE IF NOT EXISTS inventory_items (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    asset_tag TEXT NOT NULL UNIQUE,
    name TEXT NOT NULL,
    category TEXT NOT NULL,
    quantity INTEGER NOT NULL DEFAULT 1,
    assigned_unit TEXT NOT NULL DEFAULT '',
    condition TEXT NOT NULL DEFAULT 'good',
    status TEXT NOT NULL DEFAULT 'available'
);
CREATE TABLE IF NOT EXISTS finance_entries (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    project_id TEXT NOT NULL,
    category TEXT NOT NULL,
    description TEXT NOT NULL,
    entry_type TEXT NOT NULL,
    amount REAL NOT NULL,
    currency TEXT NOT NULL DEFAULT 'USD',
    status TEXT NOT NULL DEFAULT 'pending'
);
CREATE TABLE IF NOT EXISTS media_assets (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    project_id TEXT NOT NULL,
    filename TEXT NOT NULL,
    media_type TEXT NOT NULL,
    resolution TEXT NOT NULL DEFAULT '',
    fps REAL NOT NULL DEFAULT 24.0,
    codec TEXT NOT NULL DEFAULT '',
    proxy_ready INTEGER NOT NULL DEFAULT 0,
    notes TEXT NOT NULL DEFAULT ''
);
CREATE TABLE IF NOT EXISTS accounts (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    username TEXT NOT NULL UNIQUE,
    display_name TEXT NOT NULL,
    role TEXT NOT NULL,
    department TEXT NOT NULL,
    permissions TEXT NOT NULL DEFAULT 'read',
    active INTEGER NOT NULL DEFAULT 1
);
CREATE TABLE IF NOT EXISTS employees (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    emp_code TEXT NOT NULL UNIQUE,
    full_name TEXT NOT NULL,
    role TEXT NOT NULL,
    department TEXT NOT NULL,
    email TEXT NOT NULL DEFAULT '',
    presence TEXT NOT NULL DEFAULT 'offline',
    day_rate REAL NOT NULL DEFAULT 0.0
);
"""


class ProductionSuiteStore:
    """Unified offline-first SQLite store for all 14 RADIANTFRUIT studio apps."""

    def __init__(self, db_path: Path = DEFAULT_DB) -> None:
        self.db_path = db_path
        self.db_path.parent.mkdir(parents=True, exist_ok=True)
        self.conn = sqlite3.connect(str(self.db_path))
        self.conn.row_factory = sqlite3.Row
        self.conn.executescript(SCHEMA_SQL)
        self.conn.commit()
        self.shot_planner = ShotPlannerStore(self.db_path)

    def list_apps(self) -> list[dict[str, str]]:
        return [{"slug": slug, **meta} for slug, meta in APP_REGISTRY.items()]

    def insert(self, app_slug: str, data: dict[str, Any]) -> int:
        if app_slug == "shot_planner":
            return self.shot_planner.add_shot(**data)
        if app_slug not in APP_REGISTRY:
            raise ValueError(f"Unknown app: {app_slug}")
        table = APP_REGISTRY[app_slug]["table"]
        cols = list(data.keys())
        placeholders = ", ".join("?" for _ in cols)
        values = [json.dumps(v) if isinstance(v, (list, dict)) else v for v in data.values()]
        cur = self.conn.execute(
            f"INSERT INTO {table} ({', '.join(cols)}) VALUES ({placeholders})",
            values,
        )
        self.conn.commit()
        return int(cur.lastrowid)

    def list_items(self, app_slug: str, project_id: str | None = None) -> list[dict[str, Any]]:
        if app_slug == "shot_planner":
            return self.shot_planner.list_shots(project_id)
        if app_slug not in APP_REGISTRY:
            raise ValueError(f"Unknown app: {app_slug}")
        table = APP_REGISTRY[app_slug]["table"]
        if project_id and table not in {"inventory_items", "accounts", "employees"}:
            rows = self.conn.execute(f"SELECT * FROM {table} WHERE project_id = ?", (project_id,)).fetchall()
        else:
            rows = self.conn.execute(f"SELECT * FROM {table}").fetchall()
        return [dict(r) for r in rows]

    def add_qml_item(self, app_slug: str, project_id: str, values: list[Any]) -> int:
        """Insert one record from the five-field StudioSuite QML form."""
        columns = QML_COLUMNS.get(app_slug)
        if columns is None or len(values) != len(columns):
            raise ValueError(f"Invalid QML form data for app: {app_slug}")

        def coerce(column: str, value: Any) -> Any:
            if column in {"shoot_day", "crew_count", "select_rating", "proxy_ready"}:
                return int(value)
            if column in {"pages", "duration_sec", "lens_mm", "amount"}:
                return float(value)
            return str(value)

        data = {column: coerce(column, value) for column, value in zip(columns, values)}
        if app_slug not in {"inventory", "account_manager", "employee_manager"}:
            data["project_id"] = project_id
        if app_slug == "shot_planner":
            return self.shot_planner.add_shot(**data)
        return self.insert(app_slug, data)

    def delete_item(self, app_slug: str, item_id: int) -> bool:
        """Delete a row by its primary key from the selected app table."""
        if app_slug not in APP_REGISTRY:
            raise ValueError(f"Unknown app: {app_slug}")
        table = APP_REGISTRY[app_slug]["table"]
        cursor = self.conn.execute(f"DELETE FROM {table} WHERE id = ?", (item_id,))
        self.conn.commit()
        return cursor.rowcount > 0

    def export_screenplay_fountain(self, project_id: str, out_path: Path) -> Path:
        scenes = self.list_items("screenplay", project_id)
        out_path.parent.mkdir(parents=True, exist_ok=True)
        blocks = [f"Title: {project_id}\n", ""]
        for s in scenes:
            blocks.append(f"{s['slugline'].upper()}\n")
            blocks.append(f"{s['content_fountain']}\n")
        out_path.write_text("\n".join(blocks), encoding="utf-8")
        return out_path

    def finance_summary(self, project_id: str) -> dict[str, float]:
        rows = self.list_items("finance", project_id)
        budget = sum(float(r["amount"]) for r in rows if r["entry_type"] == "budget")
        expense = sum(float(r["amount"]) for r in rows if r["entry_type"] == "expense")
        return {"budget": round(budget, 2), "expense": round(expense, 2), "remaining": round(budget - expense, 2)}

    def seed_demo(self) -> None:
        if self.list_items("story"):
            return
        self.insert("story", {"project_id": "proj-solar-drift", "title": "Solar Drift", "act": "Act I", "beat": "Inciting Incident", "logline": "A deep-space scout detects an impossible sunrise.", "status": "approved"})
        self.insert("screenplay", {"project_id": "proj-solar-drift", "scene_no": "12", "slugline": "EXT. DESERT RIDGE - DAWN", "content_fountain": "ARIA adjusts her anamorphic viewfinder as dust catches the first amber ray.", "pages": 1.5, "status": "locked"})
        self.insert("shot_division", {"project_id": "proj-solar-drift", "scene_no": "12", "division_code": "12A", "framing": "Extreme Wide", "movement": "Slow Dolly In", "duration_sec": 6.0, "status": "planned"})
        self.insert("references", {"project_id": "proj-solar-drift", "board": "Golden Hour Looks", "title": "Amber Horizon Flare", "uri": "file:///srv/projects/solar-drift/refs/dawn.jpg", "palette_hex": "#F59E0B,#0B0F19", "tags": "anamorphic,lighting"})
        self.insert("call_sheet", {"project_id": "proj-solar-drift", "shoot_day": 14, "shoot_date": "2026-12-20", "general_call": "06:30", "location": "Stage B / Desert Lot", "scenes_csv": "12,13A", "changes_json": ["Call shifted from 07:00 to 06:30"]})
        self.insert("editor_sheet", {"project_id": "proj-solar-drift", "reel": "R1", "timecode_in": "01:02:14:00", "timecode_out": "01:02:20:12", "clip_name": "A014C003_261220.mxf", "notes": "Best performance take", "select_rating": 5, "status": "selected"})
        self.insert("character_card", {"project_id": "proj-solar-drift", "name": "Aria Vance", "role": "Lead", "actor": "TBD", "arc_summary": "Moves from caution to bold discovery", "wardrobe_notes": "Flight jacket v2"})
        self.insert("unit_management", {"project_id": "proj-solar-drift", "unit_name": "Main Unit A", "director": "Aria Vance", "location": "Stage B", "call_time": "06:30", "crew_count": 28, "status": "active"})
        self.insert("inventory", {"asset_tag": "CAM-001", "name": "ARRI Alexa 35 Package", "category": "Camera", "quantity": 1, "assigned_unit": "Main Unit A", "condition": "excellent", "status": "checked_out"})
        self.insert("shot_planner", {"project_id": "proj-solar-drift", "scene_no": "12", "shot_no": "12A", "division": "Wide", "camera": "ARRI Alexa 35", "lens_mm": 35.0, "status": "planned"})
        self.insert("finance", {"project_id": "proj-solar-drift", "category": "Camera", "description": "Camera package rental", "entry_type": "budget", "amount": 50000.0, "currency": "USD", "status": "approved"})
        self.insert("finance", {"project_id": "proj-solar-drift", "category": "Camera", "description": "Anamorphic lens kit week 1", "entry_type": "expense", "amount": 12500.0, "currency": "USD", "status": "approved"})
        self.insert("media_viewer", {"project_id": "proj-solar-drift", "filename": "A014C003.mxf", "media_type": "video", "resolution": "4096x2160", "fps": 24.0, "codec": "ProRes 4444", "proxy_ready": 1, "notes": "Synced with sound roll 14"})
        self.insert("account_manager", {"username": "aria.vance", "display_name": "Aria Vance", "role": "Director", "department": "direction", "permissions": "admin", "active": 1})
        self.insert("employee_manager", {"emp_code": "EMP-001", "full_name": "Marcus Chen", "role": "DP", "department": "cinematography", "email": "marcus@radiantfruit.local", "presence": "on-set", "day_rate": 1400.0})
