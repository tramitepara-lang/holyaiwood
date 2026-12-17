#!/usr/bin/env python3
"""UPTIME (2027) — MVP generation via Modal A100.

Estructura:
  - Frame 1 = flux1-schnell (txt2img, seed 2027001) — premium Romero anchor
  - Frames 2-90 = SDXL base (img2img encadenada, strength por escena)

Secrets: secret de Modal "hf-token" (HF_TOKEN) — accesible server-side en el function.
Output: volumen holyaiwood-uptime → /datos/uptime/mvp/frame_NNN.png

Uso:
  HOLYAI_START_FRAME=1 HOLYAI_END_FRAME=90 modal run uptime/mvp.py
"""
import json
import os
import sys
import modal

app = modal.App("holyaiwood-uptime")

volumen = modal.Volume.from_name("holyaiwood-uptime", create_if_missing=True)

imagen = (
    modal.Image.debian_slim(python_version="3.11")
    .apt_install("ffmpeg")
    .pip_install("torch==2.6.0", index_url="https://download.pytorch.org/whl/cu124")
    .pip_install(
        "diffusers==0.32.0", "transformers==4.44.2", "accelerate",
        "sentencepiece", "protobuf",
        "safetensors", "pillow>=10.2.0", "numpy", "pyyaml",
        "imageio==2.34.2", "imageio-ffmpeg==0.5.1",
    )
    .add_local_dir("./configs", "/root/configs", copy=True)
)


@app.function(
    image=imagen,
    gpu="A100-40GB",
    timeout=1800,
    secrets=[modal.Secret.from_name("hf-token")],
    volumes={"/datos": volumen},
)
def gen_frame1_flux() -> str:
    """Frame 1 — flux1-schnell txt2img. Premium Romero anchor."""
    import torch
    import yaml
    from PIL import Image
    from diffusers import FluxPipeline

    os.environ["HF_HOME"] = "/datos/hf_cache"
    cfg = yaml.safe_load(open("/root/configs/uptime.yaml"))
    scene = next(s for s in cfg["escenas"] if s["id"] == 1)
    # Fluxo premium anchor (flux1-schnell): usa prompt_flux (más corto, cabe en 77 tokens CLIP)
    # El prompt largo del config es para el pipeline SDXL (frames 2-90)
    prompt = scene.get("prompt_flux") or scene["prompt"]
    seed = scene["seed"]

    print("[UPTIME] Cargando flux1-schnell...", flush=True)
    pipe = FluxPipeline.from_pretrained(
        "black-forest-labs/FLUX.1-schnell",
        torch_dtype=torch.float16,
    )
    pipe.to("cuda")
    print(f"[UPTIME] flux listo en {torch.cuda.get_device_name(0)}", flush=True)

    generator = torch.Generator(device="cuda").manual_seed(seed)
    result = pipe(
        prompt=prompt,
        height=480, width=832,
        num_inference_steps=4,
        guidance_scale=0.0,
        generator=generator,
    )
    img = result.images[0]
    out_dir = "/datos/uptime/mvp"
    os.makedirs(out_dir, exist_ok=True)
    out_path = f"{out_dir}/frame_001.png"
    img.save(out_path)

    volumen.commit()
    return json.dumps({"frame": 1, "out": out_path})


@app.function(
    image=imagen,
    gpu="A100-40GB",
    timeout=3600,
    volumes={"/datos": volumen},
)
def gen_img2img_chain(scene_ids: list, frames: list) -> str:
    """Frames 2-90 — SDXL base, img2img encadenada."""
    import torch
    import yaml
    import os
    from diffusers import StableDiffusionXLPipeline
    from PIL import Image

    os.environ["HF_HOME"] = "/datos/hf_cache"
    cfg = yaml.safe_load(open("/root/configs/uptime.yaml"))
    scenes = {s["id"]: s for s in cfg["escenas"]}

    out_dir = "/datos/uptime/mvp"
    os.makedirs(out_dir, exist_ok=True)

    dtype = torch.float16
    print("[UPTIME] Cargando SDXL base...", flush=True)
    pipe = StableDiffusionXLPipeline.from_pretrained(
        "stabilityai/stable-diffusion-xl-base-1.0",
        torch_dtype=dtype,
    )
    pipe.to("cuda")
    print(f"[UPTIME] SDXL listo en {torch.cuda.get_device_name(0)}", flush=True)

    done = 0
    for f in frames:
        for sid in scene_ids:
            scene = scenes[sid]
            if scene["frames"][0] <= f <= scene["frames"][1]:
                prompt = scene["prompt"]
                seed = scene["seed"]
                strength = scene["strength"] or 0.30
                neg = scene.get("negative_prompt", "")
                break
        else:
            print(f"[UPTIME] frame {f} — scene no encontrada, se salta", flush=True)
            continue

        # img2img encadenada — input = frame anterior
        base = Image.open(f"{out_dir}/frame_{f-1:03d}.png").convert("RGB")
        generator = torch.Generator(device="cuda").manual_seed(seed + f * 7)
        result = pipe(
            prompt=prompt,
            negative_prompt=neg,
            image=base,
            strength=strength,
            height=480, width=832,
            num_inference_steps=50,
            guidance_scale=8.0,
            generator=generator,
        )
        img = result.images[0]
        out_path = f"{out_dir}/frame_{f:03d}.png"
        img.save(out_path)
        print(f"[UPTIME] frame {f:03d} ✅ (img2img strength={strength:.2f})", flush=True)
        done += 1

    volumen.commit()
    return json.dumps({"done": done, "total": len(frames), "out_dir": out_dir})


@app.local_entrypoint()
def main():
    start = int(os.environ.get("HOLYAI_START_FRAME", "1"))
    end = int(os.environ.get("HOLYAI_END_FRAME", "90"))

    # Auto-detect scenes from the frame range (Escenas 1-8 = 240 frames, 30f/escena)
    import yaml
    from pathlib import Path
    cfg = yaml.safe_load(open("configs/uptime.yaml"))
    all_scenes = cfg["escenas"]
    scene_ids = sorted({
        s["id"] for s in all_scenes
        if s["frames"][0] <= end and s["frames"][1] >= start
    })

    if start == 1 and os.environ.get("HOLYAI_INCLUDE_FRAME_1", "1") == "1":
        # Frame 1 = flux1-schnell premium anchor
        print("[PLAN] Frame 1 — flux1-schnell (premium anchor)")
        out = gen_frame1_flux.remote()
        print(f"[RESULT] frame 1: {out}")
        start = max(start + 1, 2)

    frames = list(range(start, end + 1))
    if frames:
        print(f"[PLAN] Frames {start}-{end} ({len(frames)} frames, SDXL img2img, scenes={scene_ids})")
        out = gen_img2img_chain.remote(scene_ids, frames)
        print(f"[RESULT] {out}")
