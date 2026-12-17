#!/usr/bin/env python3
"""Cerebro hub — escanea internet para trends/repos relevantes.

Fuentes:
  - GitHub Search API (repos trending por actualización, "video", "cinema", "ai video", "cinematic")
  - HuggingFace trending models (filtrado por video/cine)
  - Kaggle models + datasets (via Kaggle CLI, la API web devuelve HTML)

Honestidad: reporta lo que ve. No inventa repos ni mejoras.
Si internet cae o la API limita, loggea el error y sigue.
"""
import json
import subprocess
import re
import sys
import time
import urllib.parse
import urllib.request
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CACHE = ROOT / "cerebro" / ".cache.json"
CACHE_TTL_SEC = 3600  # 1 hora — evita rate limits de GitHub API (60 req/hora anon)

# Queries que hacen sentido para construir una máquina de cine con IA
GITHUB_QUERIES = [
    "video generation",
    "cinematic video",
    "ai video",
    "flux video",
    "wan video",
    "ideogram",
    "ace-music",
    "audio generation",
]

# Productos/modelos que queremos seguir (queries literal)
HF_SEARCH = ["video", "audio", "ideogram", "wan"]

KAGGLE_QUERIES = ["video", "wan"]


def _github_search(query, per_page=5):
    url = (
        "https://api.github.com/search/repositories?q="
        + urllib.parse.quote(f"{query} video")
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
                "language": it.get("language"),
                "updated": it.get("updated_at"),
            })
        return {"ok": True, "query": query, "total_count": data.get("total_count"), "items": items}
    except Exception as e:
        return {"ok": False, "query": query, "error": str(e), "items": []}


def _hf_trending():
    """HF /api/models?search= — más fiable que /trending (que ignora el search).
    Demuestra 3 búsquedas específicas del MVP (ideogram, audio, wan)."""
    all_items = []
    errors = []
    for query in HF_SEARCH:
        try:
            url = f"https://huggingface.co/api/models?search={query}&limit=8&sort=likes&direction=-1"
            req = urllib.request.Request(url, headers={"User-Agent": "holyaiwood-cerebro/1.0"})
            with urllib.request.urlopen(req, timeout=25) as r:
                data = json.loads(r.read())
            for it in data:
                all_items.append({
                    "name": it.get("id"),
                    "author": it.get("author"),
                    "downloads": it.get("downloads"),
                    "likes": it.get("likes"),
                    "pipeline_tag": it.get("pipeline_tag"),
                    "gated": it.get("gated"),
                    "search": query,
                })
        except Exception as e:
            errors.append(f"{query}: {e}")
    # Dedupes by id (keep max likes)
    by_id = {}
    for it in all_items:
        existing = by_id.get(it["name"])
        if existing is None or (it["likes"] or 0) > (existing["likes"] or 0):
            by_id[it["name"]] = it
    dedup = list(by_id.values())
    dedup.sort(key=lambda x: (-(x["likes"] or 0)))
    return {"ok": not errors or len(dedup) > 0, "items": dedup, "errors": errors}


def _kaggle_models_datasets():
    """Kaggle CLI (HTML API no parseable). Captura salida raw."""
    out = []
    for query in KAGGLE_QUERIES:
        for kind in ("models", "datasets"):
            try:
                r = subprocess.run(
                    ["kaggle", kind, "list", "--search", query],
                    capture_output=True, text=True, timeout=60,
                )
                text = (r.stdout or "") + ("\n" + (r.stderr or "") if r.stderr else "")
                lines = [l for l in text.splitlines() if l.strip()][:8]
                out.append({
                    "query": query, "kind": kind,
                    "ok": r.returncode == 0,
                    "lines": lines,
                })
            except Exception as e:
                out.append({"query": query, "kind": kind, "ok": False, "error": str(e), "lines": []})
    return out


def load_cache():
    """Cargar último scan del cache si es fresco (< CACHE_TTL_SEC)."""
    try:
        if not CACHE.exists():
            return None
        import time as _t
        data = json.loads(CACHE.read_text(encoding="utf-8"))
        age = _t.time() - data.get("_ts_epoch", 0)
        if age < CACHE_TTL_SEC:
            data["_from_cache"] = True
            data["_stale_age_sec"] = int(age)
            return data
    except Exception:
        pass
    return None


def save_cache(data):
    """Guardar scan + timestamp en cache."""
    import time as _t
    out = dict(data)
    out["_ts_epoch"] = _t.time()
    try:
        CACHE.write_text(json.dumps(out), encoding="utf-8")
    except Exception as e:
        print(f"⚠️ cerebro: cache save failed — {e}")


def scan():
    ts = datetime.now(timezone.utc).isoformat(timespec="seconds")
    print(f"=== Cerebro hub — {ts} ===")
    github_results = [_github_search(q) for q in GITHUB_QUERIES]
    hf = _hf_trending()
    kaggle = _kaggle_models_datasets()

    total_gh_items = sum(len(g.get("items", [])) for g in github_results)
    gh_ok = sum(1 for g in github_results if g.get("ok"))

    summary = {
        "timestamp": ts,
        "github_ok": gh_ok,
        "github_items": total_gh_items,
        "hf_ok": hf.get("ok"),
        "hf_items": len(hf.get("items", [])),
        "kaggle_total_ok": sum(1 for k in kaggle if k.get("ok")),
        "kaggle_total": len(kaggle),
    }
    return {
        "ts": ts,
        "github": github_results,
        "huggingface": hf,
        "kaggle": kaggle,
        "summary": summary,
    }


def write_log(data, log_path):
    log_path.parent.mkdir(exist_ok=True)
    ts = data["ts"]
    lines = [f"# 🕐 Tendencias — {ts}", ""]
    lines.append(f"- GitHub: {data['summary']['github_ok']}/{len(data['github'])} queries OK · {data['summary']['github_items']} repos visibles")
    lines.append(f"- HuggingFace: {'✅' if data['summary']['hf_ok'] else '❌'} ({data['summary']['hf_items']} modelos)")
    lines.append(f"- Kaggle: {data['summary']['kaggle_total_ok']}/{data['summary']['kaggle_total']} checks OK")
    lines.append("")
    lines.append("## GitHub trending (repos)")
    for q in data["github"]:
        if not q.get("ok"):
            lines.append(f"- ❌ **{q.get('query')}** — {q.get('error')}")
            continue
        lines.append(f"### {q['query']} (total ~{q.get('total_count')})")
        for it in q.get("items", []):
            lines.append(f"- **{it['name']}** ⭐{it.get('stars')} — {it.get('description','')} ({it.get('updated','')[:10]})")
            lines.append(f"  {it.get('url')}")
    lines.append("")
    lines.append("## HuggingFace trending (modelos)")
    if data["huggingface"].get("ok"):
        for it in data["huggingface"].get("items", [])[:10]:
            lines.append(f"- **{it['name']}** — {it.get('task') or it.get('pipeline_tag') or '?'} (⭐{it.get('likes')} ⬇️{it.get('downloads')})")
    else:
        lines.append(f"- ❌ {data['huggingface'].get('error')}")
    lines.append("")
    lines.append("## Kaggle (models/datasets)")
    for k in data["kaggle"]:
        status = "✅" if k.get("ok") else "❌"
        lines.append(f"### {status} {k['kind']} — \"{k['query']}\"")
        for l in k.get("lines", []):
            lines.append(f"  {l}")
        if k.get("error"):
            lines.append(f"  ❌ {k['error']}")
    lines.append(f"---\n{ts}\n")

    with open(log_path, "a", encoding="utf-8") as f:
        f.write("\n".join(lines) + "\n")

    # Rotation: keep only the most recent MAX_ENTRIES scans (unbounded growth fix)
    MAX_ENTRIES = 6
    text = log_path.read_text(encoding="utf-8")
    markers = [i for i in range(len(text)) if text.startswith("# 🕐 Tendencias — ", i)]
    if len(markers) > MAX_ENTRIES:
        keep = text[markers[-MAX_ENTRIES]:]
        log_path.write_text(keep, encoding="utf-8")
        print(f"🧠 cerebro: trends.md rotado — {len(markers)} entradas → {MAX_ENTRIES}")
    return len(lines)


def main():
    log_path = Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT / "cerebro" / "trends.md"
    data = load_cache()
    if data is None:
        data = scan()
        save_cache(data)
    elif data.get("_from_cache"):
        print(f"🧠 cerebro: scan cacheado (age {data.get('_stale_age_sec')}s) — ahorro de rate-limit")
    else:
        print("🧠 cerebro: ⚠️ caché stale — re-ejecutando scan fresco")
        data = scan()
        save_cache(data)
    n = write_log(data, log_path)
    print(f"🧠 cerebro: trends.md append ({log_path}, {n} líneas)")
    # insights — cerebro piensa, no solo registra
    try:
        sys.path.insert(0, str(Path(__file__).parent))
        from insights import write_insights
        write_insights()
        print(f"🧠 cerebro: insights.md regenerated")
    except Exception as e:
        print(f"⚠️ cerebro: insights generation failed — {e}")


if __name__ == "__main__":
    main()
