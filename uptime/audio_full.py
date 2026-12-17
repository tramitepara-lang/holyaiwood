#!/usr/bin/env python3
"""UPTIME — Audio track full-length (60s) via ACE-Step (open, MIT).

Genera pista atmosférica Romero/Tarantino para el film completo (60s).

Usage (Modal):
  modal run uptime/audio_full.py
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
        "safetensors", "pillow>=10.2.0", "numpy", "pyyaml",
        "soundfile", "imageio==2.34.2", "imageio-ffmpeg==0.5.1",
    )
    .add_local_dir("./configs", "/root/configs", copy=True)
)


@app.function(
    image=imagen,
    gpu="A100-40GB",
    timeout=1800,
    volumes={"/datos": volumen},
)
def gen_audio_full():
    import torch
    import numpy as np
    import soundfile as sf
    from diffusers import AceStepPipeline

    os.environ["HF_HOME"] = "/datos/hf_cache"
    print("[UPTIME] Cargando ACE-Step xl-turbo...", flush=True)
    pipe = AceStepPipeline.from_pretrained(
        "ACE-Step/acestep-v15-xl-turbo-diffusers",
        torch_dtype=torch.bfloat16,
    )
    pipe.to("cuda")
    pipe.vae.enable_tiling()
    print(f"[UPTIME] ACE-Step listo en {torch.cuda.get_device_name(0)}", flush=True)

    duration_seconds = 60.0
    prompt = (
        "eerie creepy ambient score for zombie horror, dark gothic drone, "
        "slow ominous tension, haunting low choir-drone, thunder-like distant rumble, "
        "pulsing high tension building to grotesque climax, then silence and final echo"
    )
    seed = 2027001
    generator = torch.Generator(device="cuda").manual_seed(seed)

    print(f"[UPTIME] Generando {duration_seconds}s audio...", flush=True)
    audio = pipe(
        prompt=prompt,
        audio_duration=duration_seconds,
        num_inference_steps=8,
        generator=generator,
    )
    audio_tensor = audio.audios[0] if hasattr(audio, "audios") else audio
    audio_clip = audio_tensor.detach().float().cpu().numpy()

    if audio_clip.ndim == 3:
        audio_clip = audio_clip[0]
    audio_clip = audio_clip.T
    print(f"[UPTIME] Audio shape {audio_clip.shape}", flush=True)

    sample_rate = getattr(pipe, "sample_rate", 48000)

    out_dir = "/datos/uptime/audio"
    os.makedirs(out_dir, exist_ok=True)
    out_path = f"{out_dir}/film_full_audio.wav"
    sf.write(out_path, audio_clip, sample_rate)
    print(f"[UPTIME] audio_output: {out_path}", flush=True)

    volumen.commit()
    return json.dumps({"out": out_path, "duration_seconds": audio_clip.shape[0] / sample_rate, "sample_rate": sample_rate})


@app.local_entrypoint()
def main():
    print("[PLAN] audio full-length — 60s atmosphere + score (ACE-Step1.5)")
    out = gen_audio_full.remote()
    print(f"[RESULT] {out}")
