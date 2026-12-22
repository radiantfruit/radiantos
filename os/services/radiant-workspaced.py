#!/usr/bin/env python3
"""radiant-workspaced: Department profile loader and KDE Activity switcher (R9)."""

from __future__ import annotations

import argparse
import json
import tomllib
from pathlib import Path
from typing import Any

SYSTEM_DEPTS = Path("/usr/share/radiantos/departments")
REPO_DEPTS = Path(__file__).resolve().parent.parent / "departments"
USER_DEPTS = Path.home() / ".config" / "radiantos" / "departments"
ACTIVE_STATE = Path.home() / ".config" / "radiantos" / "active-department.json"


def load_department(dept_id: str, system_dir: Path | None = None, user_dir: Path | None = None) -> dict[str, Any]:
    sys_dir = system_dir or (SYSTEM_DEPTS if SYSTEM_DEPTS.exists() else REPO_DEPTS)
    usr_dir = user_dir or USER_DEPTS
    base_file = sys_dir / f"{dept_id}.toml"
    if not base_file.exists():
        raise FileNotFoundError(f"Department profile not found: {dept_id}")
    data = tomllib.loads(base_file.read_text(encoding="utf-8"))["department"]
    override_file = usr_dir / f"{dept_id}.toml"
    if override_file.exists():
        override = tomllib.loads(override_file.read_text(encoding="utf-8")).get("department", {})
        data.update(override)
    return data


def list_departments(system_dir: Path | None = None) -> list[str]:
    sys_dir = system_dir or (SYSTEM_DEPTS if SYSTEM_DEPTS.exists() else REPO_DEPTS)
    return sorted(p.stem for p in sys_dir.glob("*.toml"))


def apply_department(dept_id: str) -> dict[str, Any]:
    profile = load_department(dept_id)
    ACTIVE_STATE.parent.mkdir(parents=True, exist_ok=True)
    ACTIVE_STATE.write_text(json.dumps(profile, indent=2) + "\n", encoding="utf-8")
    return profile


def main() -> None:
    parser = argparse.ArgumentParser(prog="radiant-workspaced")
    parser.add_argument("--list", action="store_true")
    parser.add_argument("--apply", metavar="DEPT")
    args = parser.parse_args()
    if args.list:
        print("\n".join(list_departments()))
    elif args.apply:
        print(json.dumps(apply_department(args.apply), indent=2))
    else:
        parser.print_help()


if __name__ == "__main__":
    main()
