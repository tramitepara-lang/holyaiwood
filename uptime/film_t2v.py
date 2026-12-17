#!/usr/bin/env python3
"""UPTIME (2027) — T2V Color hiperrealista — all 8 scenes.

Generates color, hyperrealistic movie clips via Wan2.2-TI2V-5B.

Output: /datos/uptime/t2v/scene_NN.mp4 (~7.5s each, 4fps, 832x480, h264)

Usage:
  HOLYAI_SCENES=1,2,3,4,5,6,7,8 HOLYAI_FRAMES=33 modal run uptime/film_t2v.py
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

SCENE_PROMPTS = {
    1: "A lone technician in a dark, overgrown server room, flashlight beam cutting through dust, rows of blinking server racks, neon lights casting long shadows, cinematic color grade, volumetric light, film grain",
    2: "Extreme close up on a decaying zombie hand pressing against a cracked server cable in a locker door, pale grey skin, bloodied, clawing fingers, cinematic color, high contrast, moody",
    3: "Extreme close up on a technician's face, illuminated by flashlight from below, wide eyes in primal terror, a zombie lunges from behind, blood splashed on forearm, cinematic color, dramatic under-lighting, film grain",
    4: "Close up on a technician's face reflected in a dark monitor screen, a zombie silhouette looms behind him in the faint reflection, ghostly mirror light, cinematic color, melancholic",
    5: "Extreme close up on a pale, bloodied zombie hand pressing against a cracked server door glass, dirt-covered, dark stains seeping from sleeve, cinematic color, moody",
    6: "Shaky, disoriented camera angle, technician stumbles backward through server aisle, flashlight beam swinging wildly, zombie lurching behind him, dust motes in beam, cinematic color, panic",
    7: "Camera lying on concrete floor, tilted Dutch angle, technician's legs kick weakly then go still, zombie silhouette fills frame above, dust motes in flashlight beam, cinematic color, claustrophobic",
    8: "Almost entirely dark frame, faint sliver of light at the top edge, zombie head leaning down into frame from above, grey skin, blood pooling in hair, jaw open, cinematic color, crushed blacks",
}


@app.function(
    image=imagen,
    gpu="A100-40GB",
    timeout=3600,
    volumes={"/datos": volumen},
)
def gen_t2v(scene_id: int, num_frames: int) -> str:
    import torch
    from diffusers import WanPipeline

    os.environ["HF_HOME"] = "/datos/hf_cache"
    model_id = "Wan-AI/Wan2.2-TI2V-5B-Diffusers"

    print(f"[T2V] Cargando {model_id} (scene {scene_id})...", flush=True)
    pipe = WanPipeline.from_pretrained(
        model_id,
        torch_dtype=torch.bfloat16,
        expand_timesteps=True,
    )
    pipe.to("cuda")
    print(f"[T2V] Pipeline listo en {torch.cuda.get_device_name(0)}", flush=True)

    spec = SCENE_PROMPTS[scene_id]
    print(f"[T2V] scene {scene_id} — generating {num_frames} frames @ 4fps...", flush=True)
    output = pipe(
        prompt=spec,
        negative_prompt="blurry, low quality, jpeg artifacts, text, watermark, oversaturated, cartoonish",
        num_frames=num_frames,
        height=480, width=832,
        guidance_scale=5.0,
        num_inference_steps=40,
    )
    frames = output.frames[0]

    import imageio
    out_dir = "/datos/uptime/t2v"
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
    scenes = os.environ.get("HOLYAI_SCENES", "1,2,3,4,5,6,7,8")
    num_frames = int(os.environ.get("HOLYAI_FRAMES", "33"))
    for sid in scenes.split(","):
        sid = int(sid.strip())
        print(f"[PLAN] scene {sid} (frames={num_frames})", flush=True)
        out = gen_t2v.remote(sid, num_frames)
        print(f"[RESULT] {out}", flush=True)
