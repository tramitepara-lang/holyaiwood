#!/usr/bin/env python3
"""HOLYAI — lead harvest — scrape URLs from SCRAPER_TARGETS.

Qué hace:
  - Lee SCRAPER_TARGETS (comma-separated URLs)
  - Scrape each URL — no-spy, no-bypass — extracts emails + phones (in document structure)
  - Deduplicates, saves to cerebro/leads_YYYY-MM-DD.json

Honestidad: esto es harvest de leads propios. No scrapping de páginas privadas.
Honestidad: no envía PII a terceros — salida local.
"""
import os
import re
import json
import sys
import urllib.request
from datetime import datetime, timezone
from pathlib import Path

TARGETS = os.environ.get("SCRAPER_TARGETS", "").split(",")
UA = os.environ.get("SCRAPER_USER_AGENT", "HOLYAI-bot/1.0 (+https://example.com)")

if not any(t.strip() for t in TARGETS):
    print("⚠️ SCRAPER — sin SCRAPER_TARGETS. Exit clean.")
    sys.exit(0)

EMAIL_RE = re.compile(r"[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}")
PHONE_RE = re.compile(r"\+?\d[\d\s.()-]{7,}\d")
leads = []
for url in [t.strip() for t in TARGETS if t.strip()]:
    try:
        req = urllib.request.Request(url, headers={"User-Agent": UA})
        with urllib.request.urlopen(req, timeout=30) as r:
            text = r.read().decode("utf-8", errors="replace")
        for em in EMAIL_RE.findall(text):
            leads.append({"url": url, "email": em, "type": "email"})
        for ph in PHONE_RE.findall(text):
            leads.append({"url": url, "phone": ph, "type": "phone"})
        print(f"✅ harvested {url}: {len(EMAIL_RE.findall(text))} emails")
    except Exception as e:
        print(f"⚠️ harvest {url}: {e}")

leads = list({json.dumps(l): l for l in leads}.values())  # dedup by json
out_path = Path("cerebro") / f"leads_{datetime.now(timezone.utc).strftime('%Y-%m-%d')}.json"
out_path.parent.mkdir(exist_ok=True)
out_path.write_text(json.dumps(leads, indent=2))
print(f"✅ leads saved: {out_path} ({len(leads)} entries)")
