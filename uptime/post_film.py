#!/usr/bin/env python3
"""UPTIME (2027) — Full film post-process + assembly (240 frames).

Lee uptime/mvp/frame_NNN.png del volumen (frames 1-240) y escribe:
  - /datos/uptime/post/film_full.mp4   (240 frames @ 4fps = 60s, h264 832x480)

Post Romero 16mm:
  grayscale → contrast curve (alto contraste) → grain gaussiano → vignette radial

Usage:
  modal run uptime/post_film.py
"""
import json
import os
import subprocess
import modal

app = modal.App("holyaiwood-uptime")

volumen = modal.Volume.from_name("holyaiwood-uptime", create_if_missing=True)

imagen = (
    modal.Image.debian_slim(python_version="3.11")
    .apt_install("ffmpeg")
    .pip_install(
        "pillow>=10.2.0", "numpy",
        "imageio==2.34.2", "imageio-ffmpeg==0.5.1",
    )
)

FPS = 4
WIDTH, HEIGHT = 832, 480


@app.function(
    image=imagen,
    timeout=1800,
    volumes={"/datos": volumen},
)
def post_film(total_frames: int = 240) -> str:
    import numpy as np
    from PIL import Image
    import imageio_ffmpeg

    src_dir = "/datos/uptime/mvp"
    out_dir = "/datos/uptime/post"
    tmp_dir = "/datos/uptime/_post_tmp"
    os.makedirs(out_dir, exist_ok=True)
    os.makedirs(tmp_dir, exist_ok=True)

    # limpiar tmp
    for f in os.listdir(tmp_dir):
        os.remove(os.path.join(tmp_dir, f))

    print(f"[POST] Post-procesando {total_frames} frames...", flush=True)

    def post_frame(arr, seed):
        # grayscale already applied by convert
        a = arr.astype(np.float32) / 255.0
        mid = 0.42
        contrast = 1.8
        a = np.clip((a - mid) * contrast + mid, 0.0, 1.0)
        rng = np.random.default_rng(seed * 7919 + 13)
        grain = rng.normal(0.0, 0.085, a.shape)
        a = np.clip(a + grain, 0.0, 1.0)
        h, w = a.shape
        yy, xx = np.mgrid[0:h, 0:w]
        dist = np.sqrt((xx - w / 2) ** 2 + (yy - h / 2) ** 2) / np.sqrt((w / 2) ** 2 + (h / 2) ** 2)
        vig = 1.0 - 0.55 * np.clip(dist ** 1.7, 0.0, 1.0)
        a = a * vig
        return (a * 255).astype(np.uint8)

    for n in range(1, total_frames + 1):
        img = Image.open(f"{src_dir}/frame_{n:03d}.png")
        arr = post_frame(np.array(img.convert("L")), seed=n)
        out_png = os.path.join(tmp_dir, f"frame_{n:03d}.png")
        Image.fromarray(arr).save(out_png)
        if n % 40 == 0:
            print(f"[POST] progress {n}/{total_frames}", flush=True)

    # ffmpeg image2 concat
    ffmpeg = imageio_ffmpeg.get_ffmpeg_exe()
    out_path = f"{out_dir}/film_full.mp4"
    cmd = [
        ffmpeg, "-y",
        "-framerate", str(FPS),
        "-i", os.path.join(tmp_dir, "frame_%03d.png"),
        "-c:v", "libx264",
        "-crf", "22",
        "-preset", "medium",
        "-pix_fmt", "yuv420p",
        "-r", str(FPS),
        out_path,
    ]
    print("[POST] ffmpeg concat → film_full.mp4", flush=True)
    subprocess.run(cmd, check=True)

    # limpiar tmp
    for f in os.listdir(tmp_dir):
        os.remove(os.path.join(tmp_dir, f))

    volumen.commit()
    size = os.path.getsize(out_path)
    return json.dumps({"out": out_path, "size_mb": round(size / 1024 / 1024, 2), "frames": total_frames, "fps": FPS, "duration_s": total_frames / FPS})


@app.local_entrypoint()
def main():
    out = post_film.remote(240)
    print(f"[RESULT] {out}")
