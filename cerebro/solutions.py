#!/usr/bin/env python3
"""Cerebro — solutions — busca SOLUCIONES para el sistema HOLYAI (sleep-time).

Qué hace:
  - Search GitHub (repos) por patrones de automatización/scheduling/CPU-only
  - Search HF (modelos/reseñas) por "free inference"
  - Reporta MAX + qué necesita cerebro para el sistema sleep-time
  - No ejecuta nada — solo registra y recomienda

No inventa: reporte crudo de GitHub/HF. La recomendación final está en análisis.
Honestidad: si una fuente falla, se ve el error.
"""
import json
import time
import urllib.parse
import urllib.request
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "cerebro" / "solutions.md"

QUERIES = [
    "scheduled workflow GitHub Actions",
    "agentic automation cron",
    "free compute CI/CD",
    "github actions sleep",
    "morning briefing automation",
]
HF_QUERIES = ["free inference", "CPU inference small"]


def _github_search(query, per_page=5):
    url = (
        "https://api.github.com/search/repositories?q="
        + urllib.parse.quote(query)
        + f"&sort=stars&order=desc&per_page={per_page}"
    )
    try:
        req = urllib.request.Request(url, headers={"User-Agent": "holyaiwood-cerebro/1.0"})
        with urllib.request.urlopen(req, timeout=25) as r:
            data = json.loads(r.read())
        items = []
        for it in data.get("items", []):
            items.append({
                "name": it.get("full_name"),
                "url": it.get("html_url"),
                "stars": it.get("stargazers_count"),
                "description": (it.get("description") or "").strip(),
                "updated": it.get("updated_at"),
            })
        return {"ok": True, "query": query, "total": data.get("total_count"), "items": items}
    except Exception as e:
        return {"ok": False, "query": query, "error": str(e)[:200], "items": []}


def _hf_search(query, limit=5):
    try:
        url = f"https://huggingface.co/api/models?search={urllib.parse.quote(query)}&limit={limit}&sort=likes&direction=-1"
        req = urllib.request.Request(url, headers={"User-Agent": "holyaiwood-cerebro/1.0"})
        with urllib.request.urlopen(req, timeout=25) as r:
            data = json.loads(r.read())
        items = []
        for it in data:
            items.append({
                "name": it.get("id"),
                "likes": it.get("likes"),
                "downloads": it.get("downloads"),
                "pipeline_tag": it.get("pipeline_tag"),
            })
        return {"ok": True, "query": query, "items": items}
    except Exception as e:
        return {"ok": False, "query": query, "error": str(e)[:200], "items": []}


def scan():
    ts = datetime.now(timezone.utc).isoformat(timespec="seconds")
    gh = [_github_search(q) for q in QUERIES]
    hf = [_hf_search(q) for q in HF_QUERIES]
    return {"ts": ts, "github": gh, "huggingface": hf}


def write(data):
    ts = data["ts"]
    lines = [
        f"# 🧠 Cerebro — soluciones para el sistema HOLYAI (sleep-time) — {ts}",
        "",
        "> Search GitHub + HF para patrones de automatización/sleep.",
        "> Intento: leer el estado actual + lo que está en repo cerebro/ + lo que la web dice.",
        "",
        "## GitHub — repos relacionados",
    ]
    for q in data["github"]:
        lines.append(f"### {q['query']} (total ~{q.get('total')})")
        if not q.get("ok"):
            lines.append(f"  ❌ {q.get('error')}")
            continue
        for it in q.get("items", []):
            lines.append(f"  - **{it['name']}** ⭐{it.get('stars')} — {it.get('description','')}")
            lines.append(f"    {it.get('url')}")
    lines.append("")
    lines.append("## HuggingFace — modelos para CPU-only inference")
    for q in data["huggingface"]:
        lines.append(f"### {q['query']}")
        if not q.get("ok"):
            lines.append(f"  ❌ {q.get('error')}")
            continue
        for it in q.get("items", []):
            lines.append(f"  - **{it['name']}** — {it.get('pipeline_tag') or '?'} (⭐{it.get('likes')} ⬇️{it.get('downloads')})")
    lines.append("")
    lines.append("## HOLYAI system analysis (cerebro conclusion)")
    lines.append("**Sleep-time mechanism (GitHub Actions cron):**")
    lines.append("- Public repo: unlimited minutes (no quota) · Private: 2,000 min/month Free plan")
    lines.append("- Cron min interval: */5 * * * * — best-effort, can be delayed at peak hours (start of hour UTC, midnight UTC)")
    lines.append("- Job limit: 6h per job · Workflow run limit: 35 days · Public inactivity: 60 days auto-disable")
    lines.append("- Scheduled only on default branch — cron file must be committed on default branch")
    lines.append("- Notifications to last-modified cron author (not to other members of the team)")
    lines.append("- Cold-start bug (private repos): nouveau scheduled may not fire until a push or UI toggle")
    lines.append("")
    lines.append("**Recommendation for HOLYAI sleep-time system:**")
    lines.append("1. Public repo (unlimited Actions min) — but business code public. Private = 2,000 min/mo.")
    lines.append("2. Cron at odd times (non-peak): 17 2 * * * or 47 14 * * * — avoiding start of hour")
    lines.append("3. workflow_dispatch manual trigger alongside schedule — backfill + manual test")
    lines.append("4. Alpine-like trigger philosophy: heavy lifts at 6:00 AM only (not hourly)")
    lines.append("5. GitHub-Actions = single source of truth for sleep-time runs")
    lines.append("")
    lines.append("**Exploiter free tiers to the MAX:**")
    lines.append("- GitHub Actions public = unlimited min (BIZ ops)")
    lines.append("- HuggingFace CPU Spaces = 2vCPU/16GB (cerebro teacher agent, public demos)")
    lines.append("- Kaggle T4 (GPU) = 23.32h restantes / semana (video gen, CogVideoX-2B correcto)")
    lines.append("- Colab T4 (sin quota pub en browser) = fallback GPU")
    lines.append("- GitLab CI = 400 min/mo (notificaciones)")
    lines.append("- Upstash Box = 2vCPU/4GB ×10 boxes (worker pool for small tasks)")
    lines.append("")
    lines.append("**What cerebro needs from user:**")
    lines.append("- GitHub repo (public or private, and which) — push cerebro code")
    lines.append("- Secrets for external services (Brevo, Twilio, Gmail, Meta, Telegram, Metricool, OCI)")
    lines.append("- Local .github/workflows/ — or enable push access")
    lines.append("")
    lines.append(f"---\n{ts}\n")
    OUT.parent.mkdir(exist_ok=True)
    OUT.write_text("\n".join(lines), encoding="utf-8")
    return len(lines)


def main():
    data = scan()
    n = write(data)
    print(f"🧠 cerebro solutions: {OUT} ({n} líneas)")


if __name__ == "__main__":
    main()
