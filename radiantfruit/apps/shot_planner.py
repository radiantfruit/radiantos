#!/usr/bin/env python3
"""Shot Planner MVP backend: scenes -> shots -> divisions, SQLite persistence, CSV export."""

from __future__ import annotations

import csv
import sqlite3
from pathlib import Path
from typing import Any


class ShotPlannerStore:
    def __init__(self, db_path: Path) -> None:
        self.db_path = db_path
        self.db_path.parent.mkdir(parents=True, exist_ok=True)
        self.conn = sqlite3.connect(str(db_path))
        self.conn.row_factory = sqlite3.Row
        self.conn.execute(
            """
            CREATE TABLE IF NOT EXISTS shots (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                project_id TEXT NOT NULL,
                scene_no TEXT NOT NULL,
                shot_no TEXT NOT NULL,
                division TEXT NOT NULL,
                camera TEXT NOT NULL,
                lens_mm REAL NOT NULL,
                status TEXT NOT NULL DEFAULT 'planned'
            )
            """
        )
        self.conn.commit()

    def add_shot(
        self,
        project_id: str,
        scene_no: str,
        shot_no: str,
        division: str,
        camera: str,
        lens_mm: float,
        status: str = "planned",
    ) -> int:
        cur = self.conn.execute(
            "INSERT INTO shots (project_id, scene_no, shot_no, division, camera, lens_mm, status) VALUES (?, ?, ?, ?, ?, ?, ?)",
            (project_id, scene_no, shot_no, division, camera, lens_mm, status),
        )
        self.conn.commit()
        return int(cur.lastrowid)

    def list_shots(self, project_id: str | None = None) -> list[dict[str, Any]]:
        if project_id:
            rows = self.conn.execute("SELECT * FROM shots WHERE project_id = ? ORDER BY scene_no, shot_no", (project_id,)).fetchall()
        else:
            rows = self.conn.execute("SELECT * FROM shots ORDER BY scene_no, shot_no").fetchall()
        return [dict(r) for r in rows]

    def export_csv(self, out_path: Path, project_id: str | None = None) -> Path:
        rows = self.list_shots(project_id)
        out_path.parent.mkdir(parents=True, exist_ok=True)
        with out_path.open("w", newline="", encoding="utf-8") as f:
            writer = csv.DictWriter(f, fieldnames=["id", "project_id", "scene_no", "shot_no", "division", "camera", "lens_mm", "status"])
            writer.writeheader()
            writer.writerows(rows)
        return out_path
