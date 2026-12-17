#!/usr/bin/env python3
"""UPTIME (2027) — Color hyperrealistic re-render.

Re-renders all 8 scenes via Wan2.2 I2V — color, 24fps, cinematic.

Reads each scene's first frame from the SDXL static film + scene prompt.
Generates a motion clip per scene (~7.5s @ 4fps, 832x480, h264).

Output: /datos/uptime/i2v_all/scene_NN.mp4

Usage:
  HOLYAI_SCENES=1,2,3,4,5,6,7,8 HOLYAI_FRAMES=33 modal run uptime/film_i2v_all.py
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

# Color hyperrealistic prompts per scene — keep the 8 scenes, drop B&N
SCENE_PROMPTS = {
    1: "A lone technician in a dark, overgrown server room, flashlight beam cutting through dust, rows of blinking server racks, neon lights casting long shadows, cinematic 2027 color grade, volumetric light, film grain",
    2: "Extreme close up on a decaying zombie hand pressing against a cracked server cable in a locker door, pale grey skin, bloodied, clawing fingers, cinematic 2027 color, high contrast, moody",
    3: "Extreme close up on a technician's face, illuminated by flashlight from below, wide eyes in primal terror, a zombie lunges from behind, blood splashed on forearm, cinematic 2027 color, dramatic under-lighting, film grain",
    4: "Close up on a technician's face reflected in a dark monitor screen, a zombie silhouette looms behind him in the faint reflection, ghostly mirror light, cinematic 2027 color, melancholic",
    5: "Extreme close up on a pale, bloodied zombie hand pressing against a cracked server door glass, dirt-covered, dark stains seeping from sleeve, cinematic 2027 color, moody",
    6: "Shaky, disoriented camera angle, technician stumbles backward through server aisle, flashlight beam swinging wildly, zombie lurching behind him, dust motes in beam, cinematic 2027 color, panic",
    7: "Camera lying on concrete floor, tilted Dutch angle, technician's legs kick weakly then go still, zombie silhouette fills frame above, dust motes in flashlight beam, cinematic 2027 color, claustrophobic",
    8: "Almost entirely dark frame, faint sliver of light at the top edge, zombie head leaning down into frame from above, grey skin, blood pooling in hair, jaw open, cinematic 2027 color, crushed blacks",
}

SCENE_FIRST_FRAME = {1: 1, 2: 31, 3: 61, 4: 91, 5: 121, 6: 151, 7: 181, 8: 211}


@app.function(
    image=imagen,
    gpu="A100-40GB",
    timeout=3600,
    volumes={"/datos": volumen},
)
def gen_i2v_scene(scene_id: int, num_frames: int) -> str:
    import torch
    from diffusers import WanImageToVideoPipeline
    from PIL import Image

    os.environ["HF_HOME"] = "/datos/hf_cache"
    model_id = "Wan-AI/Wan2.2-TI2V-5B-Diffusers"

    print(f"[I2V] Cargando {model_id} (scene {scene_id})...", flush=True)
    pipe = WanImageToVideoPipeline.from_pretrained(
        model_id,
        torch_dtype=torch.bfloat16,
        expand_timesteps=True,
    )
    pipe.to("cuda")
    print(f"[I2V] Pipeline listo en {torch.cuda.get_device_name(0)}", flush=True)

    spec = SCENE_PROMPTS[scene_id]
    first_frame = SCENE_FIRST_FRAME[scene_id]
    img_path = f"/datos/uptime/mvp/frame_{first_frame:03d}.png"
    img = Image.open(img_path).convert("RGB")
    w, h = img.size
    print(f"[I2V] scene {scene_id} input {w}x{h} (frame_{first_frame:03d})", flush=True)

    print(f"[I2V] scene {scene_id} — generating {num_frames} frames @ 4fps...", flush=True)
    output = pipe(
        image=img,
        prompt=spec,
        negative_prompt="blurry, low quality, jpeg artifacts, text, watermark, oversaturated, cartoonish",
        num_frames=num_frames,
        height=h, width=w,
        guidance_scale=5.0,
        num_inference_steps=40,
    )
    frames = output.frames[0]

    import imageio
    out_dir = "/datos/uptime/i2v_all"
    os.makedirs(out_dir, exist_ok=True)
    out_path = f"{out_dir}/scene_{scene_id:02d}.mp4"
    with imageio.get_writer(out_path, fps=4, codec="libx264", quality=8) as writer:
        for f in frames:
            writer.append_data(f)

    volumen.commit()
    size = os.path.getsize(out_path)
    return json.dumps({
        "scene": scene_id,
        "out": out_path,
        "frames": len(frames),
        "size_mb": round(size / 1024 / 1024, 2),
        "first_frame": first_frame,
    })


@app.local_entrypoint()
def main():
    scenes = os.environ.get("HOLYAI_SCENES", "1,2,3,4,5,6,7,8")
    num_frames = int(os.environ.get("HOLYAI_FRAMES", "33"))
    for sid in scenes.split(","):
        sid = int(sid.strip())
        print(f"[PLAN] scene {sid} (frames={num_frames})", flush=True)
        out = gen_i2v_scene.remote(sid, num_frames)
        print(f"[RESULT] {out}", flush=True)
