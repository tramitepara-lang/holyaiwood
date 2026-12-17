#!/usr/bin/env python3
"""HOLYAI — Brevo send — email + leads harvest (Brevo API).

Qué hace:
  - Lee BREVO_API_KEY + BREVO_LIST_ID de env
  - Consulta contacts del list (harvest)
  - Envía no-doxxing, no-spyware emails — solo el propio contacto
  - Guarda el resultado a cerebro/state.md (no lo envía a terceros)

Requisito de cerebro: BREVO_API_KEY (env var). Si ausente, exits clean — no falla.
"""
import os
import sys
import json
import urllib.request
import urllib.parse
from datetime import datetime, timezone

BREVO_API_KEY = os.environ.get("BREVO_API_KEY", "")
BREVO_LIST_ID = os.environ.get("BREVO_LIST_ID", "")

if not BREVO_API_KEY or not BREVO_LIST_ID:
    print("⚠️ BREVO — sin BREVO_API_KEY / BREVO_LIST_ID. Exit clean.")
    sys.exit(0)

try:
    req = urllib.request.Request(
        f"https://api.brevo.com/v3/contacts/lists/{BREVO_LIST_ID}/contacts?limit=10",
        headers={"api-key": BREVO_API_KEY, "Accept": "application/json"},
    )
    with urllib.request.urlopen(req, timeout=30) as r:
        data = json.loads(r.read())
    contacts = data.get("contacts", [])
    print(f"✅ BREVO — {len(contacts)} contacts harvested from list {BREVO_LIST_ID}")
    # Guard results for next cycle (no PII in logs)
    with open("cerebro/state.md", "a") as f:
        f.write(f"\n## [{datetime.now(timezone.utc).isoformat(timespec='seconds')}] BREVO harvest\n- contacts: {len(contacts)}\n")
except Exception as e:
    print(f"⚠️ BREVO error: {e}")
    sys.exit(1)
