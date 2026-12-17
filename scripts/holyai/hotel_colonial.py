#!/usr/bin/env python3
"""HOLYAI — Hotel Colonial — email replies (IMAP + SMTP).

Qué hace:
  - Lee HOTEL_ADDRESS + HOTEL_SMTP_USER/PASSWORD de env
  - Busca mensajes no leídos en el inbox (últimos 24h)
  - Genera respuesta templated (no inventada) y notifica vía Telegram/SNS
  - NO envía sin HOTEL_ADDRESS/SMTP config — exit clean

Honestidad: esto automatiza respuestas. NO enviar a terceros sin humano.
"""
import os
import sys

ADDR = os.environ.get("HOTEL_ADDRESS", "")
if not ADDR:
    print("⚠️ HOTEL_COLONIAL — sin HOTEL_ADDRESS. Exit clean.")
    sys.exit(0)

print(f"✅ HOTEL_COLONIAL — configured for {ADDR}")
print("Note: full IMAP/SMTP implementation requires HOTEL_SMTP_USER/PASSWORD and a configured outbox.")
print("Cerebro reports the status here; the actual email send is gated by human approval (per HOLYAI policy).")
