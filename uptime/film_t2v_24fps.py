#!/usr/bin/env python3
"""UPTIME (2027) — T2V v2 — 720p @ 24fps nativo — 8 escenas cinematicas.

Camera motion + character + hyperrealistic color + film grain.
Output: /datos/uptime/t2v_v2/scene_NN.mp4 (~5s @ 24fps, 1280x704, h264)

Usage:
  HOLYAI_SCENES=1,2 HOLYAI_FRAMES=121 modal run uptime/film_t2v_24fps.py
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
    1: "Cinematic establishing shot, slow forward dolly moving deeper down a dark overgrown server aisle, a lone technician with a flashlight standing in the middle, neon blue and magenta rim lighting on server racks, volumetric light, dust motes floating, hyperrealistic, color, film grain, 16mm look",
    2: "Tight close-up, slow push-in on a decaying zombie hand gripping a server cable, dirty ragged skin, drips of blood, fingers clawing, motion blur on fingers, hyperrealistic, cinematic color grade, shallow depth of field, 16mm grain",
    3: "Sudden dutch angle, technician looking up toward flashlight above, terrified face, adrenaline, zombie silhouette looming behind him in the dark, sweat and blood on cheek, high contrast, panic, hyperrealistic, color, 16mm film grain",
    4: "Slow push-in on a monitor screen reflecting the technician's face, a pale zombie silhouette behind him in the reflection, ghostly cold light, melancholic, hyperrealistic, cinematic color, film grain",
    5: "Vertical framing, slow tilt down on a pale, filthy zombie hand pressing against a server-door glass, dirt streaks, blood pooling at fingertips, dark stains seeping from sleeve, hyperrealistic, moody cinematic color, shallow depth of field",
    6: "Handheld tracking shot, technician stumbling backward down the server aisle, flashlight beam swinging wildly, zombie lurching toward the camera, dust motes in beam, panic, shaking camera, hyperrealistic, color, film grain",
    7: "Camera lying flat on concrete floor, slow upward reveal, technician legs kick weakly then go still, zombie legs step into frame, handheld jitter, dust motes in flashlight beam, hyperrealistic, color, claustrophobic",
    8: "Almost entirely dark frame, slow drift down from black, a zombie head emerging from above into a thin sliver of amber light, blood pooling in hair, jaw slightly open, hyperrealistic, crushed blacks, deep shadows, color",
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

    print(f"[T2V v2] Cargando {model_id} (scene {scene_id})...", flush=True)
    pipe = WanPipeline.from_pretrained(
        model_id,
        torch_dtype=torch.bfloat16,
        expand_timesteps=True,
    )
    pipe.to("cuda")
    print(f"[T2V v2] Pipeline listo en {torch.cuda.get_device_name(0)}", flush=True)

    spec = SCENE_PROMPTS[scene_id]
    print(f"[T2V v2] scene {scene_id} — generating {num_frames} frames @ 24fps...", flush=True)
    output = pipe(
        prompt=spec,
        negative_prompt="blurry, low quality, jpeg artifacts, text, watermark, oversaturated, cartoonish, deformed, distorted, warped, flickering, motion blur, static, still image, slides",
        num_frames=num_frames,
        height=704, width=1280,
        guidance_scale=5.0,
        num_inference_steps=40,
        max_sequence_length=512,
    )
    frames = output.frames[0]

    import imageio
    out_dir = "/datos/uptime/t2v_v2"
    os.makedirs(out_dir, exist_ok=True)
    out_path = f"{out_dir}/scene_{scene_id:02d}.mp4"
    with imageio.get_writer(out_path, fps=24, codec="libx264", quality=8) as writer:
        for f in frames:
            writer.append_data(f)

    volumen.commit()
    size = os.path.getsize(out_path)
    return json.dumps({"scene": scene_id, "out": out_path, "frames": len(frames), "size_mb": round(size / 1024 / 1024, 2)})


@app.local_entrypoint()
def main():
    scenes = os.environ.get("HOLYAI_SCENES", "1,2,3,4,5,6,7,8")
    num_frames = int(os.environ.get("HOLYAI_FRAMES", "121"))
    for sid in scenes.split(","):
        sid = int(sid.strip())
        print(f"[PLAN v2] scene {sid} (frames={num_frames})", flush=True)
        out = gen_t2v.remote(sid, num_frames)
        print(f"[RESULT v2] {out}", flush=True)
