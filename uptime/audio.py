#!/usr/bin/env python3
"""UPTIME — Audio track via ACE-Music/Ace-Step1.5 (open, MIT).

Genera pista de audio atmosférica Romero/Tarantino para el MVP (22.5s).

  prompt: eerie creepy ambient score for zombie horror, dark gothic drone,
          slow ominous tension, haunting low choir-drone, thunder-like rumble
  duration: 22.5s (matches MVP video: 90 frames @ 4fps)
  sample_rate: 32000

Cerebro recomendó ACE-Step1.5 (open, commercial-ready, ~122K downloads).
Sustituto: musicgen-small (no tiene soporte en diffusers 0.43.0).
El model `ACE-Music/Ace-Step1.5` requiere diffusers >= 0.43.0 + transformers >= 4.55.

Usage (Modal):
  modal run uptime/audio.py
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
def gen_audio_mvp():
    """Genera pista de audio atmosférica del MVP — 22.5s full."""
    import torch
    import numpy as np
    import soundfile as sf
    from diffusers import AceStepPipeline

    os.environ["HF_HOME"] = "/datos/hf_cache"
    print("[UPTIME] Cargando ACE-Step xl-turbo (diffusion, turbo, no CFG)...", flush=True)
    pipe = AceStepPipeline.from_pretrained(
        "ACE-Step/acestep-v15-xl-turbo-diffusers",
        torch_dtype=torch.bfloat16,
    )
    pipe.to("cuda")
    pipe.vae.enable_tiling()
    print(f"[UPTIME] ACE-Step listo en {torch.cuda.get_device_name(0)}", flush=True)

    duration_seconds = 22.5
    prompt = (
        "eerie creepy ambient score for zombie horror, dark gothic drone, "
        "slow ominous tension, haunting low choir-drone, thunder-like distant rumble"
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
    # El pipeline devuelve AudioPipelineOutput con .audios (list of tensors)
    # audios[0] es (channels, samples) — (2, T) para stereo 48kHz
    audio_tensor = audio.audios[0] if hasattr(audio, "audios") else audio
    audio_clip = audio_tensor.detach().float().cpu().numpy()

    # Audio shape: (channels, samples) → normalize + write 48kHz stereo
    if audio_clip.ndim == 3:
        audio_clip = audio_clip[0]
    # (channels, samples) → (samples, channels) for soundfile
    audio_clip = audio_clip.T
    print(f"[UPTIME] Audio raw shape {audio_tensor.shape}, dtype {audio_tensor.dtype}", flush=True)
    print(f"[UPTIME] Audio BEFORE normalize min {audio_clip.min():.4f} max {audio_clip.max():.4f} mean {audio_clip.mean():.4f} std {audio_clip.std():.4f}", flush=True)

    print(f"[UPTIME] Audio generado — shape {audio_clip.shape}", flush=True)

    # 48000 Hz — 1080960 samples / 22.5s ≈ 48000
    sample_rate = getattr(pipe, "sample_rate", 48000)

    out_dir = "/datos/uptime/audio"
    os.makedirs(out_dir, exist_ok=True)
    out_path = f"{out_dir}/mvp_audio.wav"
    sf.write(out_path, audio_clip, sample_rate)
    print(f"[UPTIME] audio_output: {out_path}", flush=True)

    volumen.commit()
    return json.dumps({"out": out_path, "duration_seconds": audio_clip.shape[0] / sample_rate, "sample_rate": sample_rate})


@app.local_entrypoint()
def main():
    print("[PLAN] audio MVP — 22.5s atmosphere + score (ACE-Step1.5)")
    out = gen_audio_mvp.remote()
    print(f"[RESULT] {out}")
