# 🧠 Cerebro — Insights — 2026-12-18T13:29:41+00:00

> Cerebro piensa, no solo registra. Recomendaciones para UPTIME basadas en lo que vio en el scan.
> Hallazgo: la API `/trending` de HuggingFace **no filtra por search** — usamos `/api/models?search=` (más fiable).

## 📊 Top movers (latest scan)

*Último scan: `2026-12-18T13:29:38+00:00`*

- **Likely7/Veyra-NRVideo** ⭐7246 — Bring PS5 GTA6 to 120FPS with DLSS 5. An advanced Windows video player and capture enhancement tool featuring real-time preview for videos, images, and capture card sources. Combine AI-powered Super Resolution, DLSS5 image enhancement, and Frame Generation to deliver a next-generation visual experience. (2026-12-18)
- **ZeroLu/awesome-seedance** ⭐2926 — The ultimate collection of high-fidelity Seedance 2.0 prompts and Seedance AI resources. Discover Seedance 2.0 how to use for cinematic film, anime, UGC, social media, meme and advertising. Includes Seedance API guides and advanced video generation workflows. (2026-12-18)
- **FurkanGozukara/Stable-Diffusion** ⭐2799 — FLUX, Stable Diffusion, SDXL, SD3, LoRA, Fine Tuning, DreamBooth, Training, Automatic1111, Forge WebUI, SwarmUI, DeepFake, TTS, Animation, Text To Video, Tutorials, Guides, Lectures, Courses, ComfyUI, Google Colab, RunPod, Kaggle, NoteBooks, ControlNet, TTS, Voice Cloning, AI, AI News, ML, ML News, News, Tech, Tech News, Kohya, Midjourney, RunPod (2026-12-16)
- **ThinkFlowLab/OpenDirector** ⭐938 — Build an easy-to-use workflow for the next generation of video creation with agent (2026-12-18)
- **shootthesound/Fizgig** ⭐898 — Fizgig — LoRA & Fine-tune Studio for Klein 9B, Krea 2, MiniMax H3, Qwen Image 2.1, Anima & Z-Image Turbo and Ace-Step XL: train, fine-tune, profile, repair and extract LoRAs & LoKR for Image, Video & Music Models (2026-12-17)

## 🎯 Recomendaciones para UPTIME (libre albedrío)

### #1 [HIGH] Audio track (70% del horror)
- **Actual:** ElevenLabs free tier — no generado aún
- **Propuesto:** ACE-Music/Ace-Step1.5 (NON-gated, ⭐1025, ⬇️122K)
- **Por qué:** Open, sin license-acceptance, text-to-audio. Ideal para arrastre húmedo, gorgoteo, respiración, masticar.
- **Cómo:** uptime/audio.py — Modal A100 · seed determinista · cues por escena (arrastre, respiración, gorgoteo, masticar)
- **Costo:** GPU Modal — A100 40GB · sin servicios pagos · ~15-30min/track

### #2 [HIGH] Frames 2-90 (img2img)
- **Actual:** SDXL base (✅ 90/90) — aceptable, no Premium
- **Propuesto:** Comfy-Org/Ideogram-4 (NON-gated, ⭐281, ⬇️187K) — image-to-image premium
- **Por qué:** Open, imagen premium — fuerte upgrade vs SDXL base. Frame 1 ya usa flux1-schnell premium.
- **Cómo:** uptime/mvp.py → gen_img2img_chain: cargar 'Comfy-Org/Ideogram-4' en vez de 'stabilityai/stable-diffusion-xl-base-1.0'
- **Costo:** Modal A100 — similar al actual · re-render completo ~2-3h

### #3 [MEDIUM] Film final (frames 91-240)
- **Actual:** Iman-estática por frame (SDXL chain)
- **Propuesto:** Comfy-Org/Wan-2.2 o Wan-AI/Wan2.1-T2V-14B (NON-gated, ⬇️2M-15M) — text-to-video
- **Por qué:** Open, imagen-to-video nativo — mejor enfoque para 60s de film real (E4-E8 frames 91-240).
- **Cómo:** uptime/film.py — nuevo Modal function — wan-2.2 image-to-video por escena
- **Costo:** Modal A100 — similar · ~3-4h para 150 frames

### #4 [MEDIUM] Subtitles/assembly final
- **Actual:** ffmpeg post-process (imageio-ffmpeg)
- **Propuesto:** hyperframes (104k ⭐) or OpenMontage (88k ⭐) — pipelines final `frames → film`
- **Por qué:** Cerebro vio que ambos están traccionando — HeyGen y open-source.
- **Cómo:** Evaluar hyperframes HTML→MP4 para subtítulos + credits + audio assembly
- **Costo:** Libre — open-source

### #5 [LOW] Specificer los prompts (E4-E8)
- **Actual:** Prompts SDXL bases con cámara/motion + 16mm B&N
- **Propuesto:** ImagineVid/Awesome-wan-3-0-prompts-and-skills — IA real de prompts con camera patterns + native audio
- **Por qué:** Cerebro encontró este repo con prompts Wan 3.0 bien documentados — camera patterns + audio nativo — aplicable a E4-E8 (La Huida, La Caída).
- **Cómo:** Actualizar los prompts de E4-E8 en configs/uptime.yaml con patrones camera-camara.
- **Costo:** Libre — open-source

## 🔓 Modelos disponibles sin licencia (gated: False)

| Uso | Modelo (HF) | ⭐ / ⬇️ | Status |
|---|---|---|---|
| Image (frames 2-90) | Comfy-Org/Ideogram-4 | ⭐281 / ⬇️187K | ✅ Open |
| Image (premium) | ideogram-ai/ideogram-4-fp8 | ⭐887 / ⬇️78K | 🚫 Gated |
| Audio track (70%) | ACE-Music/Ace-Step1.5 | ⭐1025 / ⬇️122K | ✅ Open |
| Audio track (alt) | MiniMaxAI/MiniMax-Music3 | ⭐1568 / ⬇️5.9K | ✅ Open |
| Video final | Comfy-Org/Wan-2.2 | ⭐1100 / ⬇️15M | ✅ Open |
| Video final (alt) | Wan-AI/Wan2.1-T2V-14B | ⭐1606 / ⬇️192K | ✅ Open |
| Audio (alt 2) | ACE-Music/ACE-Music-V1-Flash | ⭐850 / ⬇️6.7K | ✅ Open |

## ⚠️ Honest limits

- Cerebro NO ve salud de repos desde hace 30+ días — basado en updated_at solo
- HF search devuelve resultados similares por query (no diferencia ideogram vs audio vs wan hoy) — usamos /api/models
- Kaggle API no es parseable vía subprocess — solo primeras 8 líneas capturadas
- No hay tracking histórico de growth (stars/week) — solo listing
- Recomendaciones NO son aprobaciones — el usuario decide

---
*Cerebro insights — 2026-12-18T13:29:38+00:00 — updated 2026-12-18T13:29:41+00:00*
