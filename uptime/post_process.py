#!/usr/bin/env python3
"""UPTIME — Post-process Romero 16mm (alto contraste + grano + viñeta).

Lee uptime/frame_001-090/frame_NNN.png y escribe:
  - uptime/post/mvp_romero.mp4     (frames 1-90, 22.5s, 4fps, h264)
  - uptime/post/scene1_romero.mp4  (frames 1-30, 7.5s, 4fps, h264)

Post Romero 16mm:
  grayscale → contrast curve (alto contraste) → grain gaussiano → vignette radial

No requiere ffmpeg global — usa el binary de imageio-ffmpeg
(ffmpeg-linux-x86_64-v*). Honestidad: post-process deterministic con seed por frame.
"""
import subprocess
import sys
import time
from pathlib import Path

import imageio_ffmpeg
import numpy as np
from PIL import Image

ROOT = Path(__file__).resolve().parent
FRAMES_DIR = ROOT / "frame_001-090"
TMP_DIR = ROOT / "_post_tmp"
OUT_DIR = ROOT / "post"
FPS = 4
WIDTH, HEIGHT = 832, 480

# ── Romero 16mm post ─────────────────────────────────────────────────────────


def post_frame(img: Image.Image, seed: int) -> np.ndarray:
    arr = np.array(img.convert("L")).astype(np.float32) / 255.0

    # Alto contraste — "crushed" around mid-tone
    mid = 0.42
    contrast = 1.8
    arr = np.clip((arr - mid) * contrast + mid, 0.0, 1.0)

    # Grano pesado — Gaussiano con seed determinista por frame
    rng = np.random.default_rng(seed * 7919 + 13)
    grain = rng.normal(0.0, 0.085, arr.shape)
    arr = np.clip(arr + grain, 0.0, 1.0)

    # Viñeta radial — oscurece esquinas/bordes
    h, w = arr.shape
    yy, xx = np.mgrid[0:h, 0:w]
    dist = np.sqrt((xx - w / 2) ** 2 + (yy - h / 2) ** 2) / np.sqrt((w / 2) ** 2 + (h / 2) ** 2)
    vig = 1.0 - 0.55 * np.clip(dist ** 1.7, 0.0, 1.0)
    arr = arr * vig

    return (arr * 255).astype(np.uint8)


def save_with_ffmpeg(tmp_dir: Path, pattern: str, out_path: Path, fps: int = FPS):
    ffmpeg = imageio_ffmpeg.get_ffmpeg_exe()
    cmd = [
        ffmpeg,
        "-y",
        "-framerate", str(fps),
        "-i", str(tmp_dir / pattern),
        "-c:v", "libx264",
        "-crf", "22",
        "-preset", "medium",
        "-pix_fmt", "yuv420p",
        "-r", str(fps),
        str(out_path),
    ]
    print(f"[post] ffmpeg → {out_path.name} ({out_path.parent})", flush=True)
    subprocess.run(cmd, check=True)


def process_range(frame_nums, out: Path):
    TMP_DIR.mkdir(parents=True, exist_ok=True)
    # limpiar temporal — solo archivos temporales propios
    for old in TMP_DIR.glob("frame_*.png"):
        old.unlink()
    for n in frame_nums:
        img = Image.open(FRAMES_DIR / f"frame_{n:03d}.png")
        arr = post_frame(img, seed=n)
        out_png = TMP_DIR / f"frame_{n:03d}.png"
        Image.fromarray(arr).save(out_png)
    # ffmpeg image2 pattern: frame_001.png — image2 needs consistent pattern
    # usamos patrón fijo: %03d.png sin el prefijo
    # → copiar a tmp_dir como %03d.png (numeric sequence)
    for n in frame_nums:
        import shutil
        src = TMP_DIR / f"frame_{n:03d}.png"
        dst = TMP_DIR / f"frame_{n:03d}.png"  # same
        # image2 demuxer pattern: use "%06d.png" with image2 — más robusto
        dst2 = TMP_DIR / f"tmp_{n:06d}.png"
        shutil.copy(src, dst2)
    pattern = "tmp_%06d.png"
    save_with_ffmpeg(TMP_DIR, pattern, out, fps=FPS)
    # limpiar temporal
    for f in TMP_DIR.glob("*.png"):
        f.unlink()
    print(f"[post] ✓ {out.name} — {out.stat().st_size / 1024:,.0f} KB", flush=True)


def main():
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    frame_nums = list(range(1, 91))
    print(f"[post] Frames: 1-90 ({len(frame_nums)})", flush=True)
    t0 = time.time()

    print("[post] — mvp_romero.mp4 (frames 1-90)", flush=True)
    process_range(frame_nums, OUT_DIR / "mvp_romero.mp4")

    print("[post] — scene1_romero.mp4 (frames 1-30)", flush=True)
    process_range(list(range(1, 31)), OUT_DIR / "scene1_romero.mp4")

    print(f"[post] Súper done en {time.time() - t0:.1f}s", flush=True)


if __name__ == "__main__":
    sys.exit(main())
