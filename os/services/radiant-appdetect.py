#!/usr/bin/env python3
"""radiant-appdetect: Detect installed proprietary studio tools and return OSS fallbacks (R9)."""

from __future__ import annotations

import json
import platform
import shutil
from pathlib import Path

PROPRIETARY_TOOLS = {
    "nuke": {
        "name": "Foundry Nuke",
        "paths": ["/opt/Nuke*/Nuke*", "/usr/local/Nuke*/Nuke*"],
        "fallback": "org.blender.Blender",
        "note": "x86_64 Linux only; falls back to Blender Compositor",
    },
    "houdini": {
        "name": "SideFX Houdini",
        "paths": ["/opt/hfs*/bin/houdini"],
        "fallback": "org.blender.Blender",
        "note": "x86_64 Linux only; falls back to Blender Geometry Nodes",
    },
    "resolve": {
        "name": "DaVinci Resolve",
        "paths": ["/opt/resolve/bin/resolve"],
        "fallback": "org.kde.kdenlive",
        "note": "x86_64 Linux only; falls back to Kdenlive",
    },
    "maya": {
        "name": "Autodesk Maya",
        "paths": ["/usr/autodesk/maya*/bin/maya"],
        "fallback": "org.blender.Blender",
        "note": "x86_64 Linux only; falls back to Blender",
    },
}


def detect_tools() -> dict[str, dict]:
    arch = platform.machine()
    results = {}
    for key, spec in PROPRIETARY_TOOLS.items():
        found_path = None
        if shutil.which(key):
            found_path = shutil.which(key)
        else:
            for pattern in spec["paths"]:
                parent = Path(pattern).parent
                if "*" not in str(parent) and parent.exists():
                    matches = list(parent.glob(Path(pattern).name))
                    if matches:
                        found_path = str(matches[0])
                        break
        results[key] = {
            "name": spec["name"],
            "installed": found_path is not None,
            "path": found_path,
            "fallback": spec["fallback"],
            "arch": arch,
            "note": spec["note"],
        }
    return results


if __name__ == "__main__":
    print(json.dumps(detect_tools(), indent=2))
