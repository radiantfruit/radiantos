#!/usr/bin/env python3
"""Reference FastAPI dev server for RADIANTFRUIT API (with seed data)."""

from __future__ import annotations

import json
from pathlib import Path

SEED_PATH = Path(__file__).resolve().parent / "seed.json"


def load_seed() -> dict:
    return json.loads(SEED_PATH.read_text(encoding="utf-8"))


try:
    from fastapi import FastAPI

    app = FastAPI(title="RADIANTFRUIT Studio API", version="0.1.0")

    @app.get("/health")
    def health() -> dict:
        return {"status": "ok", "studio": load_seed()["studio"]["name"]}

    @app.get("/v1/projects")
    def projects() -> list[dict]:
        return load_seed()["projects"]

    @app.get("/v1/departments")
    def departments() -> list[dict]:
        return load_seed()["departments"]

    @app.get("/v1/employees")
    def employees() -> list[dict]:
        return load_seed()["employees"]

    @app.get("/v1/tasks")
    def tasks() -> list[dict]:
        return load_seed()["tasks"]

    @app.get("/v1/call-sheets")
    def call_sheets() -> list[dict]:
        return load_seed()["call_sheets"]

except ImportError:
    app = None
