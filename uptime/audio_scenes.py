#!/usr/bin/env python3
"""UPTIME — Scene cue tracks (E2/E5/E7/E8) via ACE-Step xl-turbo.

Tres escenas con audio específico:
  E2 (31-60)  — arrastre lento, húmedo
  E5 (121-150) — gorgoteo bajo, casi subliminal
  E7 (181-210) — golpe seco + silencio + respiración agitada
  E8 (211-240) — zumbido de servidores + masticar lento rítmico

Output: /datos/uptime/audio_scenes/scene_NN.wav (7.5s each, 48kHz stereo)

Usage:
  modal run uptime/audio_scenes.py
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

SCENES = {
    2: {"nombre": "La Sombra", "prompt": (
        "slow heavy zombie footstep drag, wet, deep rumble, submerged groan, "
        "low unsettling atmosphere, haunting echo, sparse"
    )},
    5: {"nombre": "La Mano", "prompt": (
        "deep submerged gore audio — gurgling low pool, thick wet mass, "
        "blood trickle, underground hiss, almost subliminal, distant"
    )},
    7: {"nombre": "La Caída", "prompt": (
        "hard impact thump, silence, ragged panting breath, abrupt shock, "
        "disturbed breath, sparse"
    )},
    8: {"nombre": "El Final", "prompt": (
        "server room hum, slow rhythmic chew, unsettling pulse, "
        "final drone, terminal silence"
    )},
}


@app.function(
    image=imagen,
    gpu="A100-40GB",
    timeout=1200,
    volumes={"/datos": volumen},
)
def gen_scene_audio(scene_id: int):
    import torch
    import numpy as np
    import soundfile as sf
    from diffusers import AceStepPipeline

    os.environ["HF_HOME"] = "/datos/hf_cache"
    print(f"[SCENE {scene_id}] Cargando ACE-Step...", flush=True)
    pipe = AceStepPipeline.from_pretrained(
        "ACE-Step/acestep-v15-xl-turbo-diffusers",
        torch_dtype=torch.bfloat16,
    )
    pipe.to("cuda")
    pipe.vae.enable_tiling()
    print(f"[SCENE {scene_id}] listo en {torch.cuda.get_device_name(0)}", flush=True)

    spec = SCENES[scene_id]
    duration = 7.5
    seed = 2027001 + scene_id * 101
    generator = torch.Generator(device="cuda").manual_seed(seed)

    print(f"[SCENE {scene_id}] Generando {duration}s audio...", flush=True)
    audio = pipe(
        prompt=spec["prompt"],
        audio_duration=duration,
        num_inference_steps=8,
        generator=generator,
    )
    audio_tensor = audio.audios[0] if hasattr(audio, "audios") else audio
    audio_clip = audio_tensor.detach().float().cpu().numpy()
    if audio_clip.ndim == 3:
        audio_clip = audio_clip[0]
    audio_clip = audio_clip.T
    sample_rate = getattr(pipe, "sample_rate", 48000)

    out_dir = f"/datos/uptime/audio_scenes"
    os.makedirs(out_dir, exist_ok=True)
    out_path = f"{out_dir}/scene_{scene_id:02d}.wav"
    sf.write(out_path, audio_clip, sample_rate)
    vol = float(np.sqrt(np.mean(audio_clip ** 2)))
    print(f"[SCENE {scene_id}] audio RMS {vol:.3f} shape {audio_clip.shape}", flush=True)

    volumen.commit()
    return json.dumps({"scene": scene_id, "out": out_path, "duration_seconds": audio_clip.shape[0] / sample_rate, "sample_rate": sample_rate, "rms": vol})


@app.local_entrypoint()
def main():
    for sid in SCENES:
        out = gen_scene_audio.remote(sid)
        print(f"[RESULT] {out}", flush=True)
