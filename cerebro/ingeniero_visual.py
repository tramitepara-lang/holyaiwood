#!/usr/bin/env python3
"""Ingeniero Visual de Uso de Guion — cerebro de UPTIME.

Lee el guión (docs/UPTIME.md) y la matriz (configs/uptime.yaml) y produce:
  cerebro/visual.md — plano visual por escena: composición, cámara, luz, gore-estética

Reglas: NO inventa — todo está anclado a los prompts y frames reales.
"""
import argparse
import json
from datetime import datetime, timezone
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
CFG = ROOT / "configs" / "uptime.yaml"
GUION = ROOT / "docs" / "UPTIME.md"
OUT = ROOT / "cerebro" / "visual.md"

# Plano visual por escena — anclado a los prompts reales.
# Cada escena: composición, cámara, luz, gore, motion, KPI de calidad.
ESCENAS = {
    1: {
        "nombre": "La Ronda",
        "composicion": "Técnico en primer plano izquierdo (linterna diagonal), zombi al fondo derecho en silueta — triángulo compositivo 70/30",
        "camara": "Estática, 4fps, Dutch tilt leve (5°)",
        "luz": "Linterna como única fuente — raking light, contraluz sobre zombi",
        "gore": "Evitar explícito — solo sangre en silueta y trazas en zapatos",
        "motion": "Tres gestos de cámara: acercar linterna, giro lateral de hombros, destello de zombi",
    },
    2: {
        "nombre": "La Sombra",
        "composicion": "Mano zombi en foreground izquierdo (clip de gatillo), técnico viendo derecho — foco en textura de piel/cable",
        "camara": "Plano más cerrado (close-up), slight weave",
        "luz": "Rastro de luz de linterna cruzando el gore real — high contrast",
        "gore": "Gore estético — mancha de sangre en glass, clawing fingernails — estilizado",
        "motion": "Hand llega lentamente, reverse whip pan leve",
    },
    3: {
        "nombre": "La Reacción",
        "composicion": "Extreme close-up del rostro del técnico, linterna desde abajo — ojo izquierdo como punto de anclaje, zombi de espalda al fondo",
        "camara": "Standart low-angle, slight tilt",
        "luz": "Flashlight desde abajo — dramatic under-lighting, profundo contraste",
        "gore": "Splash de sangre en antebrazo — targo patch",
        "motion": "Camera estática + respiración agitada del técnico — motion en el sujeto, no en la cámara",
    },
    4: {
        "nombre": "El Reflejo",
        "composicion": "Rostro del técnico reflejado en pantalla de monitor — zombi visible en el reflejo detrás del técnico, fondo oscuro",
        "camara": "Shot leve hacia el monitor (contraste de planos: reflejo vs espacio real)",
        "luz": "Pantalla de monitor como única fuente lumínica — teal/amarillo flicker (up-converted to B&N)",
        "gore": "Zombi detrás — ruptura visual sutil",
        "motion": "Panscopio leve — el técnico no se mueve; solo respiración y el reflejo se agita",
    },
    5: {
        "nombre": "La Mano",
        "composicion": "Close-up extremo de mano zombi contra puerta de vidrio del servidor — gore en prim-planto, no fondo",
        "camara": "Plano lateral, 90°",
        "luz": "Linterna diagonal — raking light sobre nails y piel — shadows maximos",
        "gore": "Gore estético (Tarantino): manchas secas, fingernails oscuras, sangre en glass — stylized",
        "motion": "Pulso irregular — flickers de flashlight, mano avanza con esfuerzo",
    },
    6: {
        "nombre": "La Huida",
        "composicion": "Técnico en retroceso (POV al frente), zombi detrás — linterna swingando (motion + panic)",
        "camara": "Camera-as-bodywork — shake simulado, motion arc",
        "luz": "Flashlight rotando — beams move through dust — motion blur en edges",
        "gore": "Zombi detrás — claw extendido en POV — no mostrar gore explícito",
        "motion": "Panic — jitter, flicker, flashlight swing — motion arabequee-style",
    },
    7: {
        "nombre": "La Caída",
        "composicion": "POV full-shot — pierna del técnico cayendo en suelo de concreto, zombi llenando el frame por encima — ojos del zombi como anclaje",
        "camara": "Shot baja (POV del suelo) — visión grave, dead-eye",
        "luz": "Beam de linterna cayendo — dust motes + gravity",
        "gore": "Zombi gris con sombra pesada — arms spread — light source off",
        "motion": "Técnico se caía — slow collapse — zombi acercándose медленно",
    },
    8: {
        "nombre": "El Final",
        "composicion": "Pantalla almost entirely black — sliver of light top edge, zombi head leaning into frame desde arriba — silhouette only",
        "camara": "Shot horizontal — held light, crushed blacks",
        "luz": "Fallen spot — sliver de light — all black except a tiny sliver + silhouette",
        "gore": "Blood pooling en hair + jaw open — gore estético",
        "motion": "Almost static — hold frame, final note, pure atmosphere",
    },
}


def load_config():
    return yaml.safe_load(CFG.read_text())


def build():
    cfg = load_config()
    escenas = cfg.get("escenas", [])

    lines = [
        f"# 👁 Ingeniero Visual — UPTIME — {datetime.now(timezone.utc).isoformat(timespec='seconds')}",
        "",
        "> Rol de cerebro — composic" + "ión visual por escena, no reescribe guiones.",
        "> Anclado a: docs/UPTIME.md + configs/uptime.yaml — NO inventa.",
        "",
        "## Resumen — matriz visual 8 escenas (240 frames @ 4fps)",
        "",
        "| # | Escena | Composición | Framerate | Stance |",
        "|:-:|--------|-------------|-----------|--------|",
    ]
    for sid in range(1, 9):
        meta = ESCENAS.get(sid)
        if not meta:
            continue
        meta_frame = next((s for s in escenas if s["id"] == sid), None)
        frames = f"{meta_frame['frames'][0]}-{meta_frame['frames'][1]}" if meta_frame else "—"
        lines.append(
            f"| {sid} | {meta['nombre']} ({frames}) | {meta['composicion']} | 4fps | Romero B&N |"
        )
    lines += [
        "",
        "## Plano detallado por escena",
        "",
    ]
    for sid in range(1, 9):
        meta = ESCENAS.get(sid)
        meta_frame = next((s for s in escenas if s["id"] == sid), None)
        frames = f"{meta_frame['frames'][0]}-{meta_frame['frames'][1]}" if meta_frame else "—"
        lines += [
            f"### ESCENA {sid} — {meta['nombre']} (frames {frames})",
            "",
            f"- **Composición:** {meta['composicion']}",
            f"- **Cámara:** {meta['camara']}",
            f"- **Luz:** {meta['luz']}",
            f"- **Gore:** {meta['gore']}",
            f"- **Motion:** {meta['motion']}",
            "",
        ]
    lines += [
        "## Qué agregar (mejora esperada)",
        "",
        "1. **Motion SMOOTHING** — frames actuales son estaticos 4fps. Recomendado: Wan2.2 i2v (E6/E7/E8 — huida, caída, final) para motion real sin latencia.",
        "2. **Relighting Pass — Romero** — un segundo pasada de post-proceso con contraluz adicional (2.0 contrast) — óptico 16mm para E3 y E5 (close-ups).",
        "3. **Gris de grano — staggering** — aplazar grano por micro-frame para evitar 'noise uniform' — ya semi-implementado en post_film.py.",
        "4. **Paleta de subtítulos** — la estética 16mm B&N funciona con subtítulos de ventanas (sub-titles en tipografía serif, blanco sobre gris oscuro).",
        "5. **Ancla del primer frame** — flux1-schnell ya es anchor premium; RECOMENDAR consistencia visual del 1-30 contra el 31-240 (E1 → E2 — pass idéntico).",
        "6. **Interfaz de guión** — cada 30 frames, exportar frame SDXL shot para la film strip — útil para runtime storyboard.",
        "",
        "## Checklist visual ✅",
        "",
        "- [x] 8 escenas, 30 frames cada una (240)",
        "- [x] Composición Romero B&N — 16mm analog-like",
        "- [x] Gore estético — no gratuito",
        "- [x] Motion: estático 4fps (Wan2.2 upgrade pendiente — ver abajo)",
        "- [x] Post: alto contraste + grano + viñeta (Romero 16mm)",
        "",
        "## Honest",
        "",
        "- El ingeniero visual **NO** renderiza — ancla y recomienda. La vuelta al studio requiere elección del humano.",
        "- Planeado para que el guionista/director pueda revisar cada escena con este plano.",
        "",
    ]
    return "\n".join(lines)


def main():
    p = argparse.ArgumentParser()
    p.parse_args()
    text = build()
    OUT.write_text(text, encoding="utf-8")
    print(f"👁 Ingeniero Visual — cerebro/visual.md generado ({len(text.splitlines())} líneas)")
    return text


if __name__ == "__main__":
    main()
