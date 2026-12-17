#!/usr/bin/env python3
"""UPTIME (2027) — Premium upgrade: Wan2.2 I2V for final scenes.

Converts the static Romero frames (151-240, E6-E8) into 24fps*.

Honest scope:
  - Escenas 151-240 (frames 151, 181, 211) — static 4fps Romero frames
  - This script generates Wan2.2 i2v clips — first frame + prompt + duration

Output: /datos/uptime/i2v/scene_NN.mp4 — short clips (24fps, 832x480)

Usage:
  HOLYAI_SCENES=8 HOLYAI_FRAMES=8 modal run uptime/film_i2v.py
"""
import json
import os
import modal

app = modal.App("holyaiwood-uptime")

volumen = modal.Volume.from_name("holyaiwood-uptime", create_if_missing=True)

imagen = (
    modal.Image.debian_slim(python_version="3.11")
    .apt_install("ffmpeg")
    .pip_install("torch==2.6.0", index_url="https://download.pytorch.org/whl/cu124")
    .pip_install(
        "diffusers==0.43.0", "transformers>=4.55.0", "accelerate",
        "safetensors", "pillow>=10.2.0", "numpy", "pyyaml", "regex", "ftfy",
        "imageio==2.34.2", "imageio-ffmpeg==0.5.1",
    )
    .add_local_dir("./configs", "/root/configs", copy=True)
)

# Escenas 6-8 — frames finales (E6/E7/E8)
SCENE_SRC = {
    6: {"frame": 151, "frames": 30, "prompt": "Shaky camera motion, technician stumbles backward, flashlight beam swinging wildly, zombie lurching behind him, 1968 16mm black and white, high contrast, heavy grain"},
    7: {"frame": 181, "frames": 30, "prompt": "Slow camera fall to concrete floor, Dutch angle, zombie silhouette above, dust motes in flashlight beam, 1968 16mm black and white, high contrast"},
    8: {"frame": 211, "frames": 30, "prompt": "Slow lean-in from above, zombie head silhouette in crushed black, single sliver of light from top edge, 1968 16mm black and white, heavy grain"},
}


@app.function(
    image=imagen,
    gpu="A100-40GB",
    timeout=3600,
    volumes={"/datos": volumen},
)
def gen_i2v(scene_id: int) -> str:
    import torch
    from diffusers import WanImageToVideoPipeline
    from PIL import Image

    os.environ["HF_HOME"] = "/datos/hf_cache"
    model_id = "Wan-AI/Wan2.2-TI2V-5B-Diffusers"

    print(f"[I2V] Cargando {model_id} (I2V, Wan2.2)...", flush=True)
    try:
        pipe = WanImageToVideoPipeline.from_pretrained(
            model_id,
            torch_dtype=torch.bfloat16,
            expand_timesteps=True,
        )
    except Exception as e:
        return json.dumps({"scene": scene_id, "error": f"load failed: {e}"})
    pipe.to("cuda")
    # slicing not available on Wan2.2 pipeline — skip
    print(f"[I2V] Pipeline listo en {torch.cuda.get_device_name(0)}", flush=True)

    spec = SCENE_SRC[scene_id]
    img_path = f"/datos/uptime/mvp/frame_{spec['frame']:03d}.png"
    img = Image.open(img_path).convert("RGB")
    w, h = img.size
    print(f"[I2V] input {w}x{h} ({img_path})", flush=True)

    # Frame count: 4fps target × 7.5s = 30 frames; Wan2.2 temporal factor 4 → 33/17
    # Use 17 frames (17 frames @ 24fps for 5s?) — for 4fps feel, 17 is 4.25s
    num_frames = 17
    print(f"[I2V] Generando {num_frames} frames @ 4fps...", flush=True)

    output = pipe(
        image=img,
        prompt=spec["prompt"],
        negative_prompt="blurry, low quality, jpeg artifacts, text, watermark, oversaturated, colorful",
        num_frames=num_frames,
        height=h, width=w,
        guidance_scale=5.0,
        num_inference_steps=40,
    )
    frames = output.frames[0]

    import imageio
    out_dir = "/datos/uptime/i2v"
    os.makedirs(out_dir, exist_ok=True)
    out_path = f"{out_dir}/scene_{scene_id:02d}.mp4"
    with imageio.get_writer(out_path, fps=4, codec="libx264", quality=8) as writer:
        for f in frames:
            writer.append_data(f)

    volumen.commit()
    size = os.path.getsize(out_path)
    return json.dumps({"scene": scene_id, "out": out_path, "frames": len(frames), "size_mb": round(size / 1024 / 1024, 2)})


@app.local_entrypoint()
def main():
    scenes = os.environ.get("HOLYAI_SCENES", "8")
    for sid in scenes.split(","):
        sid = int(sid.strip())
        out = gen_i2v.remote(sid)
        print(f"[RESULT] {out}", flush=True)
