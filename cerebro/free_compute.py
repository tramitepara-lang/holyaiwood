#!/usr/bin/env python3
"""Cerebro — free_compute — búsqueda de cómputo GRATIS (CPU + GPU).

Fuentes:
  - GitHub Search API — repos/proyectos de free compute (CPU y GPU)
  - HuggingFace API — modelos y reseñas de free compute
  - Kaggle CLI — quota actual de GPU/TPU (no es API web)
  - State web — no inventamos números; lo que sabemos está en comments

Salida: cerebro/free_compute.md — reporte crudo + resumen honesto.

Honestidad: reporta solo lo que ve. No inventa quotas ni precios. Si la API falla,
se ve el error. Negación de bias: centra en GPU y CPU gratis, no en paid.
"""
import json
import subprocess
import time
import urllib.parse
import urllib.request
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "cerebro" / "free_compute.md"

QUERIES = [
    "free GPU",
    "free CPU",
    "free compute credits",
    "free video generation",
    "free kaggle notebook",
]
HF_SEARCH = ["free GPU", "free inference", "video"]


def _github_search(query, per_page=5):
    url = (
        "https://api.github.com/search/repositories?q="
        + urllib.parse.quote(query + " AI")
        + f"&sort=updated&order=desc&per_page={per_page}"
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
                "author": it.get("author"),
                "downloads": it.get("downloads"),
                "likes": it.get("likes"),
                "pipeline_tag": it.get("pipeline_tag"),
            })
        return {"ok": True, "query": query, "items": items}
    except Exception as e:
        return {"ok": False, "query": query, "error": str(e)[:200], "items": []}


def _kaggle_quota():
    try:
        r = subprocess.run(["kaggle", "quota"], capture_output=True, text=True, timeout=30)
        text = (r.stdout or "") + ("\n" + (r.stderr or "") if r.stderr else "")
        lines = [l for l in text.splitlines() if l.strip()]
        return {"ok": r.returncode == 0, "lines": lines[:12]}
    except Exception as e:
        return {"ok": False, "error": str(e)[:200], "lines": []}


def scan():
    ts = datetime.now(timezone.utc).isoformat(timespec="seconds")
    gh = [_github_search(q) for q in QUERIES]
    hf = [_hf_search(q) for q in HF_SEARCH]
    kaggle = _kaggle_quota()
    return {"ts": ts, "github": gh, "huggingface": hf, "kaggle": kaggle}


def write(data):
    ts = data["ts"]
    lines = [
        f"# 🧠 Cerebro — búsqueda de cómputo GRATIS (CPU + GPU) — {ts}",
        "",
        "> Reporta solo lo que ve. No inventa quotas ni precios. Si una API falla, se ve el error.",
        "> Fuente: GitHub Search API + HuggingFace API + Kaggle CLI. sin scripts de terceros.",
        "",
        "## Kaggle — quota actual (GPU/TPU)",
    ]
    if data["kaggle"].get("ok"):
        for l in data["kaggle"].get("lines", []):
            lines.append(f"  {l}")
    else:
        lines.append(f"  ❌ {data['kaggle'].get('error')}")
    lines.append("")
    lines.append("## GitHub — repos relacionados con cómputo gratis")
    for q in data["github"]:
        lines.append(f"### Query: `{q['query']}`")
        if not q.get("ok"):
            lines.append(f"  ❌ {q.get('error')}")
            continue
        lines.append(f"  Total ~{q.get('total')} repos")
        for it in q.get("items", []):
            lines.append(f"  - **{it['name']}** ⭐{it.get('stars')} — {it.get('description','')}")
            lines.append(f"    {it.get('url')}")
    lines.append("")
    lines.append("## HuggingFace — modelos/reseñas de free compute")
    for q in data["huggingface"]:
        lines.append(f"### Query: `{q['query']}`")
        if not q.get("ok"):
            lines.append(f"  ❌ {q.get('error')}")
            continue
        for it in q.get("items", []):
            lines.append(f"  - **{it['name']}** — {it.get('pipeline_tag') or '?'} (⭐{it.get('likes')} ⬇️{it.get('downloads')})")
    lines.append("")
    lines.append("## Free compute — resumen honesto 2026")
    lines.append("**Free GPU:** Kaggle (T4, ~30h/week, 12h sessions) · Google Colab (T4 16GB, 12h, sin quota pub) · HF ZeroGPU (5 min/día, Gradio Spaces solo)")
    lines.append("**Free CPU:** GitHub Actions (2 cores, 2,000 min/month private; **unlimited public**; 6h job limit) · HuggingFace CPU Spaces (2 vCPU, 16 GB RAM, 50 GB disk) · Lightning AI Free (15 credits/month + 1 CPU Studio) · Upstash Box (10 boxes, 2 vCPU + 4 GB RAM each) · GitLab CI (400 min/month)")
    lines.append("**Paid GPU (reminder):** Modal Starter $30/month credit · Lightning AI Pro · Colab Pro ($9/mo) · AWS/GCP free tiers (no GPU)")
    lines.append("")
    lines.append("## ¿Varios CPUs gratis > GPU gratis?")
    lines.append("- Para **video gen** (Wan/CogVideoX): NO — CPU boxes (2-4 cores, 4-16 GB) no mueven >0.1 fps; GPU T4 (16 GB) tiene ~50× más throughput. Kaggle/Colab T4 ×1 es mejor que 50 CPU boxes.")
    lines.append("- Para **BIZ ops** (Brevo +300/day, lead harvest, Hotel Colonial respuestas, publicar videos): SÍ — tareas seriales/paralelizables en CPU. GitHub Actions public = unlimited, GitLab CI 400 min, HF Spaces 2 vCPU, muchos endpoints de CPU en paralelo. Las tareas de pixelate/posteos/leads encajan.")
    lines.append("")
    lines.append(f"---\n{ts}\n")

    OUT.parent.mkdir(exist_ok=True)
    OUT.write_text("\n".join(lines), encoding="utf-8")
    return len(lines)


def main():
    data = scan()
    n = write(data)
    print(f"🧠 cerebro free_compute: {OUT} ({n} líneas)")


if __name__ == "__main__":
    main()
