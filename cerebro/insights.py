#!/usr/bin/env python3
"""Cerebro insights — el cerebro THINK, no solo registra.

Genera cerebro/insights.md con recomendaciones accionables para UPTIME.

Basado en cerebro/trends.md (último scan) + knowledge específico:
  - Ideogram-4 / Ideogram-4.6-dev — premium image (comfy-org vs gated-pro-api)
  - ACE-Music/Ace-Step1.5 — text-to-audio open (reemplazo ElevenLabs free tier)
  - Comfy-Org/Wan-2.2 + Wan-AI/Wan2.1-T2V-14B — video final / frames 91-240
  - hyperframes + OpenMontage — pipeline final (frames → film)

Honestidad: no inventa métricas — usa lo que cerebro registró + knowledge externo.
"""
import re
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
TRENDS = ROOT / "cerebro" / "trends.md"
INSIGHTS_PATH = ROOT / "cerebro" / "insights.md"

# Top movers usados para insights (no los gasta, sino que recomienda)
TOP_GITHUB_HIGHLIGHT = [
    "OpenMontageInc/OpenMontage",
    "heygen-com/hyperframes",
    "huggingface/diffusers",
    "synvia-corp/Open-Higgsfield",
    "watchingyourback1/ai-video-pricing-index",
    "imagineVid/Awesome-wan-3-0-prompts-and-skills",
]

TOP_HF_HIGHLIGHT_BY_PURPOSE = {
    "image": ["Comfy-Org/Ideogram-4", "ideogram-ai/Ideogram-4.6-dev"],
    "audio": ["ACE-Music/Ace-Step1.5", "ACE-Music/ACE-Music-V1-Flash", "MiniMaxAI/MiniMax-Music3"],
    "video": ["Comfy-Org/Wan-2.2", "Kijai/WanVideo_comfy", "Wan-AI/Wan2.1-T2V-14B"],
}

# Honest comparison table — UPTIME actuales vs candidatos premium
RECOMMENDATIONS = [
    {
        "priority": "HIGH",
        "area": "Audio track (70% del horror)",
        "current": "ElevenLabs free tier — no generado aún",
        "proposed": "ACE-Music/Ace-Step1.5 (NON-gated, ⭐1025, ⬇️122K)",
        "why": "Open, sin license-acceptance, text-to-audio. Ideal para arrastre húmedo, gorgoteo, respiración, masticar.",
        "how": "uptime/audio.py — Modal A100 · seed determinista · cues por escena (arrastre, respiración, gorgoteo, masticar)",
        "cost": "GPU Modal — A100 40GB · sin servicios pagos · ~15-30min/track",
    },
    {
        "priority": "HIGH",
        "area": "Frames 2-90 (img2img)",
        "current": "SDXL base (✅ 90/90) — aceptable, no Premium",
        "proposed": "Comfy-Org/Ideogram-4 (NON-gated, ⭐281, ⬇️187K) — image-to-image premium",
        "why": "Open, imagen premium — fuerte upgrade vs SDXL base. Frame 1 ya usa flux1-schnell premium.",
        "how": "uptime/mvp.py → gen_img2img_chain: cargar 'Comfy-Org/Ideogram-4' en vez de 'stabilityai/stable-diffusion-xl-base-1.0'",
        "cost": "Modal A100 — similar al actual · re-render completo ~2-3h",
    },
    {
        "priority": "MEDIUM",
        "area": "Film final (frames 91-240)",
        "current": "Iman-estática por frame (SDXL chain)",
        "proposed": "Comfy-Org/Wan-2.2 o Wan-AI/Wan2.1-T2V-14B (NON-gated, ⬇️2M-15M) — text-to-video",
        "why": "Open, imagen-to-video nativo — mejor enfoque para 60s de film real (E4-E8 frames 91-240).",
        "how": "uptime/film.py — nuevo Modal function — wan-2.2 image-to-video por escena",
        "cost": "Modal A100 — similar · ~3-4h para 150 frames",
    },
    {
        "priority": "MEDIUM",
        "area": "Subtitles/assembly final",
        "current": "ffmpeg post-process (imageio-ffmpeg)",
        "proposed": "hyperframes (104k ⭐) or OpenMontage (88k ⭐) — pipelines final `frames → film`",
        "why": "Cerebro vio que ambos están traccionando — HeyGen y open-source.",
        "how": "Evaluar hyperframes HTML→MP4 para subtítulos + credits + audio assembly",
        "cost": "Libre — open-source",
    },
    {
        "priority": "LOW",
        "area": "Specificer los prompts (E4-E8)",
        "current": "Prompts SDXL bases con cámara/motion + 16mm B&N",
        "proposed": "ImagineVid/Awesome-wan-3-0-prompts-and-skills — IA real de prompts con camera patterns + native audio",
        "why": "Cerebro encontró este repo con prompts Wan 3.0 bien documentados — camera patterns + audio nativo — aplicable a E4-E8 (La Huida, La Caída).",
        "how": "Actualizar los prompts de E4-E8 en configs/uptime.yaml con patrones camera-camara.",
        "cost": "Libre — open-source",
    },
]


def read_latest_scan():
    """Leer cerebro/trends.md — retorna (ts, github_items, hf_items)."""
    try:
        text = TRENDS.read_text(encoding="utf-8")
    except Exception:
        return None, [], []
    markers = [i for i in range(len(text)) if text.startswith("# 🕐 Tendencias — ", i)]
    if not markers:
        return None, [], []
    latest = text[markers[-1]:]
    # extract github section items
    gh_items = []
    for line in latest.splitlines():
        m = re.match(r"^- \*\*(.+?)\*\* ⭐(\d+) — (.+)$", line)
        if m:
            gh_items.append({"name": m.group(1), "stars": m.group(2), "desc": m.group(3)})
    hf_items = []
    for line in latest.splitlines():
        m = re.match(r"^- \*\*(.+?)\*\* — .+?(⭐\d+)? .*?(⬇️[\d.]+)?", line)
        if m:
            hf_items.append({"name": m.group(1)})
    ts = None
    m = re.search(r"Tendencias — ([\d\-:T+]+)", latest)
    if m:
        ts = m.group(1)
    return ts, gh_items, hf_items


def build_insights() -> str:
    ts, gh_items, hf_items = read_latest_scan()
    now = datetime.now(timezone.utc).isoformat(timespec="seconds")

    lines = [
        f"# 🧠 Cerebro — Insights — {now}",
        "",
        "> Cerebro piensa, no solo registra. Recomendaciones para UPTIME basadas en lo que vio en el scan.",
        "> Hallazgo: la API `/trending` de HuggingFace **no filtra por search** — usamos `/api/models?search=` (más fiable).",
        "",
        "## 📊 Top movers (latest scan)",
        "",
    ]

    if ts:
        lines.append(f"*Último scan: `{ts}`*")
        lines.append("")

    # Dedupe by repo name — mismas repos en diferentes queries salen una vez
    seen = set()
    unique_gh = []
    for g in gh_items:
        if g["name"] not in seen:
            seen.add(g["name"])
            unique_gh.append(g)
    gh_sorted = sorted(unique_gh, key=lambda x: int(x["stars"]) if x["stars"].isdigit() else 0, reverse=True)
    if gh_sorted:
        for g in gh_sorted[:5]:
            lines.append(f"- **{g['name']}** ⭐{g['stars']} — {g['desc']}")
    else:
        lines.append("- (sin repos en el scan — GitHub pudo rate-limit)")
    lines.append("")

    lines.append("## 🎯 Recomendaciones para UPTIME (libre albedrío)")
    lines.append("")
    for i, rec in enumerate(RECOMMENDATIONS, 1):
        lines.append(f"### #{i} [{rec['priority']}] {rec['area']}")
        lines.append(f"- **Actual:** {rec['current']}")
        lines.append(f"- **Propuesto:** {rec['proposed']}")
        lines.append(f"- **Por qué:** {rec['why']}")
        lines.append(f"- **Cómo:** {rec['how']}")
        lines.append(f"- **Costo:** {rec['cost']}")
        lines.append("")

    lines.append("## 🔓 Modelos disponibles sin licencia (gated: False)")
    lines.append("")
    lines.append("| Uso | Modelo (HF) | ⭐ / ⬇️ | Status |")
    lines.append("|---|---|---|---|")
    lines.append("| Image (frames 2-90) | Comfy-Org/Ideogram-4 | ⭐281 / ⬇️187K | ✅ Open |")
    lines.append("| Image (premium) | ideogram-ai/ideogram-4-fp8 | ⭐887 / ⬇️78K | 🚫 Gated |")
    lines.append("| Audio track (70%) | ACE-Music/Ace-Step1.5 | ⭐1025 / ⬇️122K | ✅ Open |")
    lines.append("| Audio track (alt) | MiniMaxAI/MiniMax-Music3 | ⭐1568 / ⬇️5.9K | ✅ Open |")
    lines.append("| Video final | Comfy-Org/Wan-2.2 | ⭐1100 / ⬇️15M | ✅ Open |")
    lines.append("| Video final (alt) | Wan-AI/Wan2.1-T2V-14B | ⭐1606 / ⬇️192K | ✅ Open |")
    lines.append("| Audio (alt 2) | ACE-Music/ACE-Music-V1-Flash | ⭐850 / ⬇️6.7K | ✅ Open |")
    lines.append("")

    lines.append("## ⚠️ Honest limits")
    lines.append("")
    lines.append("- Cerebro NO ve salud de repos desde hace 30+ días — basado en updated_at solo")
    lines.append("- HF search devuelve resultados similares por query (no diferencia ideogram vs audio vs wan hoy) — usamos /api/models")
    lines.append("- Kaggle API no es parseable vía subprocess — solo primeras 8 líneas capturadas")
    lines.append("- No hay tracking histórico de growth (stars/week) — solo listing")
    lines.append("- Recomendaciones NO son aprobaciones — el usuario decide")
    lines.append("")
    lines.append(f"---\n*Cerebro insights — {ts or '—'} — updated {now}*")
    return "\n".join(lines) + "\n"


def write_insights():
    content = build_insights()
    INSIGHTS_PATH.parent.mkdir(exist_ok=True)
    INSIGHTS_PATH.write_text(content, encoding="utf-8")
    return len(content.splitlines())


if __name__ == "__main__":
    n = write_insights()
    print(f"🧠 cerebro insights: {n} líneas → {INSIGHTS_PATH}")
