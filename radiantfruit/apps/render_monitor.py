#!/usr/bin/env python3
"""Render Monitor parser for Blender and FFmpeg progress logs."""

from __future__ import annotations

import re
from dataclasses import dataclass


@dataclass(frozen=True)
class RenderProgress:
    tool: str
    frame: int
    total_frames: int | None
    percent: float


BLENDER_RE = re.compile(r"Fra:(\d+)\s+Mem:.*?(?:Remaining:([\d:.]+)|Sample\s+(\d+)/(\d+))?")
FFMPEG_FRAME_RE = re.compile(r"frame=\s*(\d+)")


def parse_render_line(line: str, total_frames: int | None = None) -> RenderProgress | None:
    m_b = BLENDER_RE.search(line)
    if m_b:
        frame = int(m_b.group(1))
        pct = round((frame / total_frames) * 100.0, 1) if total_frames and total_frames > 0 else 0.0
        return RenderProgress(tool="blender", frame=frame, total_frames=total_frames, percent=min(pct, 100.0))

    m_f = FFMPEG_FRAME_RE.search(line)
    if m_f:
        frame = int(m_f.group(1))
        pct = round((frame / total_frames) * 100.0, 1) if total_frames and total_frames > 0 else 0.0
        return RenderProgress(tool="ffmpeg", frame=frame, total_frames=total_frames, percent=min(pct, 100.0))

    return None
