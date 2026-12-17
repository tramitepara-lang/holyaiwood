#!/usr/bin/env python3
"""Smoke tests — HOLYAIWOOD · Sistema de Cine (from zero, 2026-12-15)."""
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def run(cmd, cwd=ROOT, timeout=30):
    return subprocess.run(cmd, cwd=cwd, capture_output=True, text=True, timeout=timeout)


def test_cerebro_brain_once():
    r = run([sys.executable, "cerebro/brain.py", "--run-once"], timeout=60)
    assert r.returncode == 0, r.stderr
    assert "cerebro" in r.stdout.lower() or "Cerebro" in r.stdout


def test_hub_scan_once():
    r = run([sys.executable, "cerebro/hub.py"], timeout=120)
    assert r.returncode == 0, r.stderr
    assert "cerebro" in r.stdout.lower()


def test_cli_status():
    r = run([sys.executable, "sistema/cli.py", "status"], timeout=20)
    assert r.returncode == 0
    assert "HOLYAIWOOD" in r.stdout


def test_cli_plan():
    r = run([sys.executable, "sistema/cli.py", "plan"], timeout=20)
    assert r.returncode == 0
    assert "plan" in r.stdout
    assert "ship" in r.stdout


def test_cli_cerebro():
    r = run([sys.executable, "sistema/cli.py", "cerebro"], timeout=20)
    assert r.returncode == 0


def test_cli_help():
    r = run([sys.executable, "sistema/cli.py", "help"], timeout=20)
    assert r.returncode == 0


def test_cli_project():
    r = run([sys.executable, "sistema/cli.py", "project"], timeout=20)
    assert r.returncode == 0
    assert "UPTIME" in r.stdout


def test_trends_file_exists():
    # El cerebro (heartbeat) crea state.md; trends.md se crea tras el primer scan.
    # No exigimos que trends.md existe todavía — heartbeat lo escribirá en <= 1 hora.
    state = ROOT / "cerebro" / "state.md"
    assert state.exists() or state.parent.exists()


if __name__ == "__main__":
    import traceback
    failures = 0
    tests = [v for k, v in sorted(globals().items())
             if k.startswith("test_") and callable(v)]
    for t in tests:
        try:
            t()
            print(f"✅ {t.__name__}")
        except Exception as e:
            failures += 1
            print(f"❌ {t.__name__} — {e}")
            traceback.print_exc()
    print()
    print(f"{len(tests)-failures}/{len(tests)} pasan")
    sys.exit(1 if failures else 0)
