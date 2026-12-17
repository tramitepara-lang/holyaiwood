#!/usr/bin/env python3
"""Holyaiwood Panel — live dashboard for UPTIME assets.

Usage:
  PANEL_PORT=8200 python3 panel/server.py            # main panel
  PANEL_PORT=8300 PANEL_LIVE=1 python3 panel/server.py   # live dashboard

Routes:
  /                → panel HTML (overview)
  /live            → live dashboard HTML (auto-refresh 3s)
  /api/status      → JSON — cerebro state + cycle + focus/pendientes
  /api/videos      → JSON — catalogue + per-file analysis
  /videos/<file>   → stream video file (Accept-Ranges)
  /docs/<file>     → serve .md file as text/markdown
"""
import json
import os
import re
import sys
from datetime import datetime, timezone
from http.server import ThreadingHTTPServer, BaseHTTPRequestHandler
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
from panel.analysis import catalog, ARTIFACTS  # noqa: E402

PANEL_HTML = (ROOT / "panel" / "index.html").read_text(encoding="utf-8")
LIVE_HTML = (ROOT / "panel" / "live.html").read_text(encoding="utf-8")

CACHE = {"videos": None, "ts": 0}
CACHE_TTL_SEC = 30


def cerebro_state():
    state = {}
    for f in ("state.md", "insights.md"):
        p = ROOT / "cerebro" / f
        if p.exists():
            text = p.read_text(encoding="utf-8")
            state[f] = text[:4000]
    return state


def videos_api():
    import time
    now = time.time()
    if CACHE["videos"] is None or now - CACHE["ts"] > CACHE_TTL_SEC:
        CACHE["videos"] = catalog()
        CACHE["ts"] = now
    return CACHE["videos"]


def cerebro_status():
    state_file = ROOT / "cerebro" / "state.md"
    text = state_file.read_text(encoding="utf-8") if state_file.exists() else ""
    cycle = None
    ts_match = re.search(r"Tick:\s*(.+)", text)
    cycle_match = re.search(r"Ciclo:\s*#(\d+)", text)
    scan_match = re.search(r"Último scan de tendencias:\s*(.+)", text)
    if cycle_match:
        cycle = int(cycle_match.group(1))
    return {
        "tick": ts_match.group(1).strip() if ts_match else None,
        "cycle": cycle,
        "last_scan": scan_match.group(1).strip() if scan_match else None,
        "state_excerpt": text[:3000],
        "framework": "HOLYAIWOOD · Sistema de Cine",
        "project": "UPTIME (2027) — horror de zombies Romero/Tarantino",
        "live": True,
    }


class Handler(BaseHTTPRequestHandler):
    protocol_version = "HTTP/1.1"
    server_version = "HolyaiwoodPanel/1.0"
    sys_stdout = None

    def log_message(self, format, *args):
        pass

    def _send_json(self, data, status=200):
        body = json.dumps(data, ensure_ascii=False).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.send_header("Cache-Control", "no-cache, no-store")
        self.end_headers()
        self.wfile.write(body)

    def _send_html(self, html, status=200):
        body = html.encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "text/html; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.send_header("Cache-Control", "no-cache, no-store")
        self.end_headers()
        self.wfile.write(body)

    def _send_text(self, text, content_type="text/markdown; charset=utf-8"):
        body = text.encode("utf-8")
        self.send_response(200)
        self.send_header("Content-Type", content_type)
        self.send_header("Content-Length", str(len(body)))
        self.send_header("Cache-Control", "no-cache, no-store")
        self.end_headers()
        self.wfile.write(body)

    def _send_file(self, path: Path, content_type: str, range_header: str | None = None):
        if not path.exists():
            self._send_json({"error": "not found"}, 404)
            return
        size = path.stat().st_size
        range_start, range_end = 0, size - 1
        is_range = False
        if range_header:
            try:
                rng = range_header.replace("bytes=", "").split("-")
                range_start = int(rng[0]) if rng[0] else 0
                range_end = int(rng[1]) if rng[1] else size - 1
                range_end = min(range_end, size - 1)
                if range_start >= 0 and range_end >= range_start:
                    is_range = True
            except Exception:
                is_range = False
        self.send_response(206 if is_range else 200)
        self.send_header("Content-Type", content_type)
        self.send_header("Accept-Ranges", "bytes")
        self.send_header("Cache-Control", "no-cache, no-store")
        if is_range:
            self.send_header("Content-Range", f"bytes {range_start}-{range_end}/{size}")
            self.send_header("Content-Length", str(range_end - range_start + 1))
        else:
            self.send_header("Content-Length", str(size))
        self.end_headers()
        try:
            with open(path, "rb") as f:
                f.seek(range_start)
                remaining = (range_end - range_start + 1) if is_range else size
                while remaining > 0:
                    chunk = f.read(min(65536, remaining))
                    if not chunk:
                        break
                    self.wfile.write(chunk)
                    remaining -= len(chunk)
        except (BrokenPipeError, ConnectionResetError):
            pass  # client disconnected — normal for streaming

    def do_GET(self):
        from urllib.parse import urlparse
        url = urlparse(self.path)
        path = url.path
        qs = url.query

        live = self.server.live if hasattr(self.server, "live") else False
        if path == "/" or path == "/index.html":
            return self._send_html(LIVE_HTML if live else PANEL_HTML)
        if path == "/live":
            return self._send_html(LIVE_HTML)
        if path == "/panel":
            return self._send_html(PANEL_HTML)
        if path == "/api/status":
            return self._send_json(cerebro_status())
        if path == "/api/videos":
            return self._send_json(videos_api())
        if path.startswith("/videos/"):
            rel = "uptime/" + path[len("/videos/"):]
            return self._send_file(ROOT / rel, "video/mp4", self.headers.get("Range"))
        if path.startswith("/docs/"):
            rel = path[len("/docs/"):]
            f = ROOT / rel
            if f.exists() and f.is_file():
                return self._send_text(f.read_text(encoding="utf-8"), "text/markdown; charset=utf-8")
            return self._send_json({"error": "not found"}, 404)
        return self._send_json({"error": "not found", "path": path}, 404)


def main():
    port = int(os.environ.get("PANEL_PORT", "8200"))
    live = os.environ.get("PANEL_LIVE", "0") == "1"
    server = ThreadingHTTPServer(("0.0.0.0", port), Handler)
    server.live = live
    print(f"👁 HOLYAIWOOD PANEL — port {port} — live={live}", flush=True)
    print(f"  /  → panel overview (all videos + analysis)", flush=True)
    print(f"  /live → live dashboard (auto-refresh)", flush=True)
    print(f"  /api/status → JSON", flush=True)
    print(f"  /api/videos → JSON", flush=True)
    server.serve_forever()


if __name__ == "__main__":
    main()
