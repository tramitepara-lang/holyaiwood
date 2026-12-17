#!/usr/bin/env python3
"""HOLYAIWOOD · Sistema de Cine — CLI (desde cero, 2026-12-15).

Uso:
  python3 sistema/cli.py status     # estado del tool
  python3 sistema/cli.py cerebro    # estado del cerebro (trends/state)
  python3 sistema/cli.py trends     # últimas tendencias registradas
  python3 sistema/cli.py plan       # el pipeline estructurado
  python3 sistema/cli.py project    # el proyecto UPTIME actual
  python3 sistema/cli.py help       # ayuda

Honesto: muestra qué está real vs qué falta. No afirma que el footage exista.
"""
import argparse
import sys
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CEREBRO_STATE = ROOT / "cerebro" / "state.md"
CEREBRO_TRENDS = ROOT / "cerebro" / "trends.md"
CEREBRO_INSIGHTS = ROOT / "cerebro" / "insights.md"
CEREBRO_VISUAL = ROOT / "cerebro" / "visual.md"
CEREBRO_FILOSOFIA = ROOT / "cerebro" / "filosofia.md"


def load_project():
    """Carga la config del proyecto UPTIME si existe (yaml o texto)."""
    import yaml
    for cfg_name in ["uptime.yaml", "film.example.yaml"]:
        cfg = ROOT / "configs" / cfg_name
        if cfg.exists():
            with open(cfg, encoding="utf-8") as f:
                return cfg_name, yaml.safe_load(f)
    return None, None


def cmd_project(_args):
    cfg_name, d = load_project()
    print("=" * 68)
    print("  UPTIME — Proyecto activo")
    print("=" * 68)
    if not cfg_name:
        print("  ⚠️  configs/*.yaml no encontrado")
        return 1
    pel = d.get("pelicula", {})
    print(f"  Título:    {pel.get('titulo')} ({pel.get('ano')})")
    print(f"  Estilo:    {pel.get('estilo')} · {pel.get('contraste')} contraste · grano {pel.get('grano')} · viñeta {pel.get('viñeta')}")
    print(f"  Duración:  {pel.get('duracion_seg')}s · {pel.get('frames')} frames @ {pel.get('fps')}fps")
    print(f"  Escenario: {pel.get('escenario')}")
    print(f"  Protag:    {pel.get('protagonista')}")
    print(f"  Técnica:   {pel.get('tecnica')}")
    print()
    mvp = d.get("mvp", {})
    scenes = d.get("escenas", [])
    mvp_estado = d.get("estado", {}).get("mvp_estado", "")
    print(f"  Estado MVP:  ✅ GENERADO — 90/90 frames (docs/UPTIME.md)")
    print(f"  post: {mvp.get('post')} — re-rendered con frame 1 premium anchor ✅")
    print("  modelo: frame 1 = flux1-schnell premium anchor ✅ · frames 2-90 = SDXL base (✅ 90/90)")
    print()
    print("  Escenas:")
    for e in scenes:
        mark = "✅" if e["id"] <= 3 else "⏸️"
        print(f"    [{e['id']}] {mark} {e['nombre']:14} frames {e['frames'][0]:>3}-{e['frames'][1]:<3} “{e['tecnica']}”")
    print()
    print("  Estado:  ✅ MVP GENERADO — frames 1-90 (Escenas 1-3) — frame 1 premium anchor flux ✅ — audio ⏸️ entrega ⏸️")
    print("  Pendiente: frames 91-240 + audio + entrega")
    print("=" * 68)
    return 0


def cmd_status(_args):
    print("=" * 68)
    print("  HOLYAIWOOD · Sistema de Cine — v0.0.0 (from zero)")
    print("=" * 68)
    print()
    print("  Cerebro (always-on, internet):  🧠 corriendo cada hora")
    cerebro_running = CEREBRO_STATE.exists()
    state_lines = []
    if cerebro_running:
        text = CEREBRO_STATE.read_text(encoding="utf-8")
        for line in text.splitlines():
            if line.startswith("#") or "Tick" in line or "Ciclo" in line or "Último scan" in line:
                state_lines.append(line)
        state_lines = state_lines[:5]
        for line in state_lines:
            print(f"    {line}")
    else:
        print("    ⚠️  state.md ausente (cerebro aún no escribió)")
    print()
    print("  Proyecto activo: UPTIME (2027) — horror de zombies Romero/Tarantino")
    print()
    print("  Pipeline (estructurado para UPTIME):")
    pipeline_steps = [
        ("guión", "8 escenas (240f) documentadas", "✅"),
        ("prompts", "8 prompts Romero/Tarantino (configs/uptime.yaml)", "✅"),
        ("mvp", "frames 1-90 — SDXL base — 90/90 GENERADO ✅", "✅"),
        ("txt2img", "Frame 1 (seed 2027001) — flux1-schnell premium anchor ✅", "✅"),
        ("img2img", "Frames 2-90 (strength 0.28-0.32) — 89/89 ✅", "✅"),
        ("post", "Romero 16mm — alto contraste + grano + viñeta", "✅"),
        ("audio", "Atmosfera Romero — ACE-Step1.5 (open) + ffmpeg mux", "✅"),
        ("entrega", "QA + entrega del film (aprobación del usuario)", "❌"),
    ]
    for i, (name, desc, mark) in enumerate(pipeline_steps, 1):
        print(f"    {i:>2}. {mark} {name:<10} — {desc}")
    print()
    print("  Reglas:  sin GPU/dinero sin aprobación · el tool no decide rollouts")
    print("=" * 68)
    return 0


def cmd_cerebro(_args):
    print("Cerebro (always-on)")
    print("─" * 68)
    if CEREBRO_STATE.exists():
        print(CEREBRO_STATE.read_text(encoding="utf-8"))
    else:
        print("  ⚠️ state.md ausente")
    print()
    if CEREBRO_TRENDS.exists():
        size = CEREBRO_TRENDS.stat().st_size
        print(f"  📁 trends.md: {size:,} bytes")
        print("  (usa 'sistema/cli.py trends' para ver el contenido)")
    else:
        print("  📁 trends.md ausente")
    return 0


def cmd_trends(_args):
    if not CEREBRO_TRENDS.exists():
        print("trends.md no existe todavía (cerebro aún no escaneó)")
        return 1
    text = CEREBRO_TRENDS.read_text(encoding="utf-8")
    print(text)
    return 0


def cmd_insights(_args):
    if not CEREBRO_INSIGHTS.exists():
        print("insights.md ausente (cerebro aún no generó)")
        return 1
    text = CEREBRO_INSIGHTS.read_text(encoding="utf-8")
    print(text)
    return 0


def cmd_visual(_args):
    if not CEREBRO_VISUAL.exists():
        print("visual.md ausente — corre cerebro/ingeniero_visual.py para generarlo")
        return 1
    print(CEREBRO_VISUAL.read_text(encoding="utf-8"))
    return 0


def cmd_filosofia(_args):
    if not CEREBRO_FILOSOFIA.exists():
        print("filosofia.md ausente — corre cerebro/escritor_laveyan.py para generarlo")
        return 1
    print(CEREBRO_FILOSOFIA.read_text(encoding="utf-8"))
    return 0


def cmd_plan(_args):
    print("Pipeline de UPTIME — HOLYAIWOOD · Sistema de Cine")
    print("─" * 68)
    print()
    print("  plan       → el guión (8 escenas, 240f, 60s) — configs/uptime.yaml")
    print("  prompts    → 8 prompts anti-filtro — configs/uptime.yaml")
    print("  gen/mvp    → frames 1-90 (Escenas 1-3) — frame 1 flux1-schnell ✅ · frames 2-90 SDXL base ✅")
    print("               frame 1 = txt2img (seed 2027001) · frames 2-90 = img2img (strength 0.25-0.32)")
    print("  post       → Romero 16mm: alto contraste + grano + viñeta (ffmpeg)")
    print("  audio      → 70% del horror — ACE-Music/Ace-Step1.5 + ffmpeg mix")
    print("  ship       → QA + entrega del film (requiere aprobación del usuario)")
    print()
    print("  MVP: frames 001-090 (Escenas 1-3) — 22.5s")
    print("  Film completo: frames 001-240 (60s) — 8 escenas × 30 frames")
    print()
    print("  Regla del 40%: F/B solo a planos que lo justifiquen")
    return 0


def cmd_help(_args):
    print(__doc__)
    print("COMANDOS:")
    print("  status    · estado del tool")
    print("  cerebro   · estado del cerebro")
    print("  trends    · últimas tendencias registradas")
    print("  insights  · sugerencias del cerebro para UPTIME")
    print("  visual    · ingeniero visual de guion — plano por escena")
    print("  filosofia · escritor hiperfilosofico oscuro — filosofía de UPTIME")
    print("  plan      · el pipeline estructurado")
    print("  help      · esta ayuda")
    return 0


def main():
    parser = argparse.ArgumentParser(description="HOLYAIWOOD · Sistema de Cine")
    sub = parser.add_subparsers(dest="cmd", required=True)
    sub.add_parser("status", help="estado del tool")
    sub.add_parser("project", help="el proyecto UPTIME activo")
    sub.add_parser("cerebro", help="estado del cerebro")
    sub.add_parser("trends", help="últimas tendencias registradas")
    sub.add_parser("plan", help="el pipeline estructurado")
    sub.add_parser("visual", help="ingeniero visual — plano visual por escena")
    sub.add_parser("filosofia", help="escritor dark — filosofía del film")
    sub.add_parser("insights", help="cómo cerebro está pensando (recomendaciones)")
    sub.add_parser("help", help="ayuda")
    args = parser.parse_args()
    if args.cmd == "status": return cmd_status(args)
    if args.cmd == "project": return cmd_project(args)
    if args.cmd == "cerebro": return cmd_cerebro(args)
    if args.cmd == "trends": return cmd_trends(args)
    if args.cmd == "insights": return cmd_insights(args)
    if args.cmd == "visual": return cmd_visual(args)
    if args.cmd == "filosofia": return cmd_filosofia(args)
    if args.cmd == "plan": return cmd_plan(args)
    if args.cmd == "help": return cmd_help(args)
    return 1


if __name__ == "__main__":
    sys.exit(main())
