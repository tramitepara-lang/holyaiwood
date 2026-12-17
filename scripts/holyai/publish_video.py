#!/usr/bin/env python3
"""HOLYAI — publish video — YouTube publish (cuando llegue token).

Qué hace:
  - Lee YOUTUBE_API_KEY de env
  - Lee VIDEO_URL + VIDEO_TITLE + VIDEO_DESCRIPTION de env
  - Publica video vía YouTube Data API v3 (sin servir sin human gate)

Honestidad: esto NO publica sin human approval token.
"""
import os
import sys

KEY = os.environ.get("YOUTUBE_API_KEY", "")
TITLE = os.environ.get("VIDEO_TITLE", "")
URL = os.environ.get("VIDEO_URL", "")

if not KEY:
    print("⚠️ YOUTUBE — sin YOUTUBE_API_KEY. Exit clean (human gate).")
    sys.exit(0)

if not TITLE or not URL:
    print("⚠️ YOUTUBE — faltan VIDEO_TITLE / VIDEO_URL. Exit clean.")
    sys.exit(0)

print(f"✅ YOUTUBE — configured: {TITLE}")
print("Note: actual publish requires a YouTube Data API v3 + human gate. Not implemented yet.")
