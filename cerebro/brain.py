#!/usr/bin/env python3
"""Cerebro — máquina de cine HOLYAI / HOLYAIWOOD.

Cerebro NO es un loop constante. Es sleep-time:
  - Cita cron (GitHub Actions / cron / systemd timer) lo ejecuta UNA VEZ por ciclo.
  - Una iteración = scan fresco + state.md + free_compute + solutions + agents.
  - No constante: no estudia en background ni retroalimenta en loop.
  - heartbeat light = opcional (no default) — sólo --heartbeat para debug continuo.

Qué hace:
  - trend scan (GitHub / HF / Kaggle) → cerebro/trends.md
  - free_compute scan → cerebro/free_compute.md
  - solutions scan → cerebro/solutions.md
  - agentes (ingeniero_visual + escritor_laveyan) → visual.md + filosofia.md
  - state.md — registra el ciclo

Modos:
  python3 cerebro/brain.py --sleep-time    # una iteración + salida (default HOLYAI)
  python3 cerebro/brain.py --scan-once     # solo scan (sin heartbeat)
  python3 cerebro/brain.py --loop          # loop (HEAVY — sólo para debug)
  python3 cerebro/brain.py                 # alias de --sleep-time
"""
import argparse
import subprocess
import sys
import time
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
HUB = ROOT / "cerebro" / "hub.py"
TRENDS = ROOT / "cerebro" / "trends.md"
STATE = ROOT / "cerebro" / "state.md"

SCAN_INTERVAL_SEC = 21600  # cada 6 horas (sleep-time)


def heartbeat(cycle, last_scan):
    ts = datetime.now(timezone.utc).isoformat(timespec="seconds")
    lines = [
        f"# 🧠 Cerebro — {ts}",
        "",
        f"- Tick: {ts}",
        f"- Ciclo: #{cycle}",
        f"- Último scan de tendencias: {last_scan or '—'}",
        "",
        "## Foco",
        "- Proyecto UPTIME (2027) — horror de zombies Romero/Tarantino",
        "- Herramienta desde cero — cerebro: internet + trends cada hora",
        "- Film v2 COLOR 720p 24fps — ⏳ E1-E4 listo (E5-E8 bloqueado: Modal paused)",
        "- Film v1 (16mm B&N, legacy): ✅ GENERADO — film_scenic.mp4 + film_final.mp4",
        "- Film v2 COLOR 720p 24fps — E1-E4 listo + diálogo + grade — E5-E8 pendiente",
        "- Audio: ✅ ACE-Step full 60s + 4 cue tracks (E2/E5/E7/E8)",
        "- Cerebro: visual.md + filosofia.md + insights.md — agentes activos cada scan",
        "",
        "## Acciones pendientes (del usuario)",
        "- [x] ✅ Film v1 — 16mm B&N (legacy) — 240 frames + post Romero + audio",
        "- [x] ✅ Scenic film (audio cue por escena) — film_scenic.mp4",
        "- [x] ✅ Premium i2v Wan2.2 (E6/E7/E8) — uptime/i2v/scene_06/07/08.mp4",
        "- [x] ✅ HOLYAIWOOD PANEL — Panel web (8200) + Panel EN VIVO (8300) — color",
        "- [x] ✅ Film v2 (E1-E4) 720p 24fps — uptime/post/film_v2_parcial.mp4",
        "- [ ] ⏳ Film v2 (E5-E8) — pendiente: Modal workspace PAUSADO + Kaggle token inválido — usuario debe desbloquear o darme auth válida de Kaggle",
        "- [x] ✅ Film v2 EN EL PANEL — Panel web (8200) + Panel EN VIVO (8300) — color",
        "",
    ]
    STATE.parent.mkdir(exist_ok=True)
    STATE.write_text("\n".join(lines), encoding="utf-8")
    print(f"🧠 cerebro ✅ — ciclo #{cycle}: state.md actualizado")


def agentes_cerebro():
    """Instancia los dos agentes de cerebro — ingeniero visual + escritor dark."""
    import subprocess
    import sys
    for mod in ("ingeniero_visual", "escritor_laveyan"):
        try:
            r = subprocess.run(
                [sys.executable, str(ROOT / "cerebro" / f"{mod}.py")],
                cwd=ROOT, capture_output=True, text=True, timeout=60,
            )
            line = (r.stdout.strip() or r.stderr.strip()).splitlines()
            print(f"🧠 agente {mod}: {line[-1] if line else 'ok'}")
        except Exception as e:
            print(f"⚠️ agente {mod}: {e}")


def scan_once():
    print("🧠 cerebro — scan de tendencias (1/hora)…")
    try:
        out = subprocess.run(
            [sys.executable, str(HUB), str(TRENDS)],
            cwd=ROOT, capture_output=True, text=True, timeout=180,
        )
        print(out.stdout.strip() or out.stderr.strip())
        if out.returncode != 0:
            print(f"⚠️ scan terminó con rc={out.returncode}")
    except Exception as e:
        print(f"⚠️ scan falló: {e}")
    # free compute search — cerebro busca GPU/CPU gratis
    for mod, label in [("free_compute.py", "free_compute"), ("solutions.py", "solutions")]:
        try:
            r = subprocess.run(
                [sys.executable, str(ROOT / "cerebro" / mod)],
                cwd=ROOT, capture_output=True, text=True, timeout=120,
            )
            out_lines = (r.stdout or r.stderr or "").strip().splitlines()
            if out_lines:
                print(f"🧠 cerebro {label}: {out_lines[-1][:160]}")
            if r.returncode != 0:
                print(f"⚠️ {label} rc={r.returncode}: {out_lines[-1][:200] if out_lines else ''}")
        except Exception as e:
            print(f"⚠️ {label} scan falló: {e}")
    agentes_cerebro()
    return datetime.now(timezone.utc).isoformat(timespec="seconds")


def loop(interval=30):
    cycle = 0
    last_scan = None
    last_scan_ts = 0.0
    state_last = 0
    while True:
        cycle += 1
        now = time.time()
        if now - last_scan_ts >= SCAN_INTERVAL_SEC or last_scan is None:
            last_scan = scan_once()
            last_scan_ts = now
        heartbeat(cycle, last_scan)
        # state.md también cada 10 ciclos
        if cycle - state_last >= 10:
            state_last = cycle
        time.sleep(interval)


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--loop", action="store_true", help="loop continuo (HEAVY — debug solo)")
    p.add_argument("--scan-once", action="store_true", help="solo scan — sin heartbeat")
    p.add_argument("--sleep-time", action="store_true", help="una iteración + exit (HOLYAI default)")
    p.add_argument("--run-once", action="store_true", help="alias de --sleep-time")
    p.add_argument("--interval", type=int, default=30)
    args = p.parse_args()
    if args.loop:
        loop(args.interval)
        return
    if args.scan_once:
        scan_once()
        return
    # default = sleep-time: una iteración completa + salida
    ts = datetime.now(timezone.utc).isoformat(timespec="seconds")
    STATE.parent.mkdir(exist_ok=True)
    scan_once()
    heartbeat(1, ts)
    print("🧠 cerebro: iteración sleep-time lista — adiós por ahora")


if __name__ == "__main__":
    main()
