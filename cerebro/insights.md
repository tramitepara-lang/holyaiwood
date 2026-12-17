# 🧠 Cerebro — Insights — 2026-12-17T07:30:48+00:00

> Cerebro piensa, no solo registra. Recomendaciones para UPTIME basadas en lo que vio en el scan.
> Hallazgo: la API `/trending` de HuggingFace **no filtra por search** — usamos `/api/models?search=` (más fiable).

## 📊 Top movers (latest scan)

*Último scan: `2026-12-17T07:30:45+00:00`*

- **BeatAPI/awesome-minimax-h3-prompts** ⭐231 — 🎬 Curated MiniMax H3 video generation prompts — cinematic, ads, anime, UGC, product videos, and more. Includes playable examples and creator attribution. (2026-12-14)
- **watchingyourback1/ai-video-pricing-index** ⭐136 — AI video pricing data and MCP tools for HappyWan, Seedance 2.5, Kling 4.0 and Wan 3.0. Compare US subscriptions and API costs per clip by model, resolution and duration, with source links and check dates. (2026-12-17)
- **ratneshjha/local-director** ⭐59 — Turn a story into a storyboard, stills and AI video clips with ComfyUI and a local LLM (2026-12-17)
- **BeatAPI/awesome-seedance-2-5-prompts** ⭐32 — 🎬 Curated Seedance 2.5 video generation prompts — cinematic, anime, UGC, ads, storytelling, and more. Includes playable examples and creator attribution. (2026-11-30)
- **magichourhq/skills** ⭐20 — AI media generation skills for Codex, Claude Code and other agents. Images, video and audio workflows using Magic Hour MCP or API. (2026-12-14)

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
*Cerebro insights — 2026-12-17T07:30:45+00:00 — updated 2026-12-17T07:30:48+00:00*
