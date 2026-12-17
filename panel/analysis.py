#!/usr/bin/env python3
"""Holyaiwood Panel — video analysis module.

Extracts per-file metadata via imageio-ffmpeg's ffmpeg binary (no global deps).
"""
import re
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

# All created artifacts — panel catalogue
ARTIFACTS = [
    {"id": "film_v2_final", "name": "🎬 FILM v2 FINAL (E1-E4) — 720p 24fps + diálogo",
     "file": "uptime/post/film_v2_final.mp4", "kind": "video",
     "tag": "NEW PREMIUM 720p 24fps", "vibe": "🎬",
     "desc": "Film v2 — E1-E4 720p/24fps nativo + TTS dialogue + color grade + grain. E5-E8 PENDIENTES: Modal workspace pausado."},
    {"id": "film_v2_con_dialogo", "name": "FILM v2 — 720p 24fps CON DIÁLOGO",
     "file": "uptime/post/film_v2_con_dialogo.mp4", "kind": "video",
     "tag": "NEW PREMIUM 720p", "vibe": "🎬",
     "desc": "Film v2 — E1-E4 720p 24fps nativo + TTS dialogue + atmosphere. E5-E8 pendientes: Modal workspace pausado."},
    {"id": "film_v2_parcial", "name": "FILM v2 — 720p 24fps (E1-E4)",
     "file": "uptime/post/film_v2_parcial.mp4", "kind": "video",
     "tag": "NEW PREMIUM 720p", "vibe": "🎬",
     "desc": "Film v2 — 4/8 escenas 720p 24fps nativo (E1-E4). E5-E8 pendientes: Modal workspace pausado."},
    {"id": "film_color_24fps", "name": "FILM COLOR — hiperrealista (24fps)",
     "file": "uptime/post/film_color_24fps.mp4", "kind": "video",
     "tag": "NEW PREMIUM", "vibe": "🎬",
     "desc": "Film COMPLETO v2 — 8 escenas, color hyperrealistic, 24fps, 832x480, h264 + AAC. Wan2.2 T2V + minterpolate."},
    {"id": "film_scenic", "name": "Film Scenic — atmosfera + cue tracks",
     "file": "uptime/post/film_scenic.mp4", "kind": "video",
     "tag": "PREMIUM", "vibe": "🎬",
     "desc": "Film completo 60s — atmosfera ACE-Step + 4 cue tracks (E2/E5/E7/E8) mezclados. 240 frames @ 4fps, h264 + AAC."},
    {"id": "film_final", "name": "Film Final — atmosfera completa",
     "file": "uptime/post/film_final.mp4", "kind": "video",
     "tag": "BEST", "vibe": "🎬",
     "desc": "Film completo 60s — 60s ACE-Step atmosférica. 240 frames @ 4fps, h264 + AAC 192kbps."},
    {"id": "film_full", "name": "Film Full — Romero 16mm post-proceso",
     "file": "uptime/post/film_full.mp4", "kind": "video",
     "tag": "RAW", "vibe": "🎬",
     "desc": "240 frames @ 4fps — grayscale → contraste 1.8 → grano gaussiano → viñeta radial. h264 sin audio (video-only)."},
    {"id": "mvp_final", "name": "MVP Final (legacy, 22.5s)",
     "file": "uptime/post/mvp_final.mp4", "kind": "video",
     "tag": "LEGACY", "vibe": "🎬",
     "desc": "MVP Escenas 1-3 (frames 1-90) — atmosfera + video Romero."},
    {"id": "mvp_romero", "name": "MVP Romero (legacy, 22.5s)",
     "file": "uptime/post/mvp_romero.mp4", "kind": "video",
     "tag": "LEGACY", "vibe": "🎬",
     "desc": "Frames 1-90 — post-proceso Romero (video-only)."},
    {"id": "scene1_romero", "name": "Scene 1 Romero (legacy, 7.5s)",
     "file": "uptime/post/scene1_romero.mp4", "kind": "video",
     "tag": "LEGACY", "vibe": "🎬",
     "desc": "Frames 1-30 — post-proceso Romero (video-only)."},
    {"id": "scene_06_i2v", "name": "i2v Wan2.2 — E6 La Huida",
     "file": "uptime/i2v/scene_06.mp4", "kind": "video",
     "tag": "I2V", "vibe": "🎬",
     "desc": "Wan2.2 I2V premium — técnico huidando — 17 frames @ 4fps, 832x480."},
    {"id": "scene_07_i2v", "name": "i2v Wan2.2 — E7 La Caída",
     "file": "uptime/i2v/scene_07.mp4", "kind": "video",
     "tag": "I2V", "vibe": "🎬",
     "desc": "Wan2.2 I2V premium — caída POV — 17 frames @ 4fps, 832x480."},
    {"id": "scene_08_i2v", "name": "i2v Wan2.2 — E8 El Final",
     "file": "uptime/i2v/scene_08.mp4", "kind": "video",
     "tag": "I2V", "vibe": "🎬",
     "desc": "Wan2.2 I2V premium — zombi leaning in — 17 frames @ 4fps, 832x480."},
    {"id": "film_full_audio", "name": "Audio full-length — 60s atmosphere",
     "file": "uptime/audio/film_full_audio.wav", "kind": "audio",
     "tag": "AUDIO", "vibe": "🎵",
     "desc": "ACE-Step xl-turbo — atmosfera Romero — 60s, 48kHz stereo, RMS 0.16."},
    {"id": "mvp_audio", "name": "MVP Audio — 22.5s atmosphere (legacy)",
     "file": "uptime/audio/mvp_audio.wav", "kind": "audio",
     "tag": "LEGACY", "vibe": "🎵",
     "desc": "ACE-Step xl-turbo — atmosfera Romero — 22.5s, 48kHz stereo."},
    {"id": "scene_02", "name": "CUE — E2 La Sombra (arrastre húmedo)",
     "file": "uptime/audio/scene_02.wav", "kind": "audio",
     "tag": "CUE", "vibe": "🎵",
     "desc": "Cue track — arrastre lento, húmedo — 7.5s."},
    {"id": "scene_05", "name": "CUE — E5 La Mano (gore auditivo)",
     "file": "uptime/audio/scene_05.wav", "kind": "audio",
     "tag": "CUE", "vibe": "🎵",
     "desc": "Cue track — gorgoteo bajo subliminal — 7.5s."},
    {"id": "scene_07", "name": "CUE — E7 La Caída (golpe + respiración)",
     "file": "uptime/audio/scene_07.wav", "kind": "audio",
     "tag": "CUE", "vibe": "🎵",
     "desc": "Cue track — golpe seco + silencio + respiración agitada — 7.5s."},
    {"id": "scene_08", "name": "CUE — E8 El Final (servidor + masticar)",
     "file": "uptime/audio/scene_08.wav", "kind": "audio",
     "tag": "CUE", "vibe": "🎵",
     "desc": "Cue track — zumbido servidores + masticar lento — 7.5s."},
    {"id": "visual_md", "name": "Ingeniero Visual — plano visual 8 escenas",
     "file": "cerebro/visual.md", "kind": "doc",
     "tag": "AGENT", "vibe": "👁",
     "desc": "Plano visual por escena — composición, cámara, luz, gore, motion."},
    {"id": "filosofia_md", "name": "Escritor LaVeyano — filosofía del film",
     "file": "cerebro/filosofia.md", "kind": "doc",
     "tag": "AGENT", "vibe": "💀",
     "desc": "Marco oscuro filosófico del film — ficción gótica, no doctrina de culto."},
    {"id": "insights_md", "name": "Cerebro — Insights (5 recomendaciones)",
     "file": "cerebro/insights.md", "kind": "doc",
     "tag": "AGENT", "vibe": "🧠",
     "desc": "Recomendaciones del cerebro para UPTIME (basadas en scan real)."},
    {"id": "state_md", "name": "Cerebro — Estado actual (state.md)",
     "file": "cerebro/state.md", "kind": "doc",
     "tag": "LIVE", "vibe": "🧠",
     "desc": "Heartbeat cerebro — ciclo, foco, pendientes."},
    {"id": "trends_md", "name": "Cerebro — Tendencias (trends.md)",
     "file": "cerebro/trends.md", "kind": "doc",
     "tag": "LIVE", "vibe": "📡",
     "desc": "Tendencias GitHub/HF/Kaggle — 8 queries, 32 modelos."},
]


def _ffmpeg_exe():
    try:
        import imageio_ffmpeg
        return imageio_ffmpeg.get_ffmpeg_exe()
    except Exception:
        return "ffmpeg"


def _parse_ffmpeg_stderr(stderr: str) -> dict:
    info = {
        "duration": None, "fps": None, "resolution": None,
        "bitrate": None, "vcodec": None, "acodec": None,
        "vbitrate": None, "abirate": None, "vwidth": None, "vheight": None,
        "vframe_count": None, "audio_channels": None,
    }
    m = re.search(r"Duration:\s*([0-9:.]+)", stderr)
    if m:
        try:
            parts = [float(p) for p in m.group(1).split(":")]
            if len(parts) == 3:
                info["duration"] = parts[0] * 3600 + parts[1] * 60 + parts[2]
        except Exception:
            pass
    for line in stderr.splitlines():
        if "Stream" not in line:
            continue
        if "Video:" in line:
            m = re.search(r"Video:\s*(\S+)", line)
            if m:
                info["vcodec"] = m.group(1)
            m = re.search(r",\s*(\d+)x(\d+),", line)
            if m:
                info["vwidth"] = int(m.group(1))
                info["vheight"] = int(m.group(2))
                info["resolution"] = f"{m.group(1)}x{m.group(2)}"
            m = re.search(r"\b(\d+)\s*fps\b", line)
            if m:
                info["fps"] = float(m.group(1))
            m = re.search(r"\b(\d+)\s*kb/s\b", line)
            if m:
                info["vbitrate"] = int(m.group(1))
        elif "Audio:" in line:
            m = re.search(r"Audio:\s*(\S+)", line)
            if m:
                info["acodec"] = m.group(1)
            m = re.search(r"\b(\d+)\s*kb/s\b", line)
            if m:
                info["abirate"] = int(m.group(1))
            m = re.search(r"(stereo|mono|5\.1|7\.1)", line)
            if m:
                info["audio_channels"] = {"stereo": 2, "mono": 1}.get(m.group(1), m.group(1))
    m = re.search(r"bitrate:\s*([0-9\.]+)\s*kb/s", stderr)
    if m:
        info["bitrate"] = float(m.group(1))
    m = re.search(r"frame=\s*([0-9]+)", stderr)
    return info


def analyze_file(rel_path: str) -> dict:
    """Analyze a created artifact — returns metadata dict."""
    path = ROOT / rel_path
    out = {"file": rel_path, "size_bytes": None, "size_mb": None, "exists": path.exists()}
    if not path.exists():
        return out
    out["size_bytes"] = path.stat().st_size
    out["size_mb"] = round(path.stat().st_size / 1024 / 1024, 2)

    if rel_path.endswith((".mp4", ".mov", ".mkv")):
        ffmpeg = _ffmpeg_exe()
        try:
            r = subprocess.run(
                [ffmpeg, "-i", str(path)],
                capture_output=True, text=True, timeout=60,
            )
            info = _parse_ffmpeg_stderr(r.stderr)
            out.update(info)
        except Exception as e:
            out["error"] = str(e)
    elif rel_path.endswith(".wav"):
        try:
            import soundfile as sf
            data, sr = sf.read(str(path))
            import numpy as np
            out["duration"] = round(len(data) / sr, 2)
            out["sample_rate"] = sr
            out["channels"] = int(data.shape[1]) if data.ndim > 1 else 1
            out["rms"] = round(float(np.sqrt(np.mean(data ** 2))), 3)
            out["peak"] = round(float(np.abs(data).max()), 3) if data.size else 0
        except Exception as e:
            out["error"] = str(e)
    elif rel_path.endswith(".md"):
        try:
            text = path.read_text(encoding="utf-8")
            out["lines"] = len(text.splitlines())
            out["chars"] = len(text)
        except Exception as e:
            out["error"] = str(e)
    return out


def catalog() -> list:
    """Return full catalogue with analysis for every artifact."""
    out = []
    for a in ARTIFACTS:
        meta = analyze_file(a["file"])
        out.append({**a, **meta})
    return out
