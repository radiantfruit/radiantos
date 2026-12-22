#!/usr/bin/env python3
"""Camera Simulator optics engine: sensor formats, focal length, aperture -> FOV & hyperfocal/DoF."""

from __future__ import annotations

import math
from dataclasses import dataclass

SENSORS = {
    "ARRI Alexa 35 (Super 35)": (27.99, 19.22),
    "Full Frame (36x24mm)": (36.0, 24.0),
    "RED V-Raptor VV": (40.96, 21.60),
    "Micro Four Thirds": (17.3, 13.0),
}


@dataclass(frozen=True)
class OpticsResult:
    hfov_deg: float
    vfov_deg: float
    hyperfocal_m: float
    near_focus_m: float
    far_focus_m: float


def calculate_optics(
    sensor_name: str,
    focal_mm: float,
    t_stop: float,
    focus_dist_m: float,
    coc_mm: float = 0.025,
) -> OpticsResult:
    if sensor_name not in SENSORS:
        raise ValueError(f"Unknown sensor: {sensor_name}")
    w_mm, h_mm = SENSORS[sensor_name]
    hfov = 2.0 * math.degrees(math.atan(w_mm / (2.0 * focal_mm)))
    vfov = 2.0 * math.degrees(math.atan(h_mm / (2.0 * focal_mm)))
    hyperfocal_mm = (focal_mm * focal_mm) / (t_stop * coc_mm) + focal_mm
    dist_mm = focus_dist_m * 1000.0
    near_mm = (dist_mm * (hyperfocal_mm - focal_mm)) / (hyperfocal_mm + dist_mm - 2.0 * focal_mm)
    denom = hyperfocal_mm - dist_mm
    far_mm = float("inf") if denom <= 0 else (dist_mm * (hyperfocal_mm - focal_mm)) / denom
    return OpticsResult(
        hfov_deg=round(hfov, 2),
        vfov_deg=round(vfov, 2),
        hyperfocal_m=round(hyperfocal_mm / 1000.0, 2),
        near_focus_m=round(near_mm / 1000.0, 2),
        far_focus_m=round(far_mm / 1000.0, 2) if math.isfinite(far_mm) else float("inf"),
    )
