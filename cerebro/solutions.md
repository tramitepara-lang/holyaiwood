# 🧠 Cerebro — soluciones para el sistema HOLYAI (sleep-time) — 2026-12-17T07:30:49+00:00

> Search GitHub + HF para patrones de automatización/sleep.
> Intento: leer el estado actual + lo que está en repo cerebro/ + lo que la web dice.

## GitHub — repos relacionados
### scheduled workflow GitHub Actions (total ~None)
  ❌ HTTP Error 403: rate limit exceeded
### agentic automation cron (total ~None)
  ❌ HTTP Error 403: rate limit exceeded
### free compute CI/CD (total ~None)
  ❌ HTTP Error 403: rate limit exceeded
### github actions sleep (total ~None)
  ❌ HTTP Error 403: rate limit exceeded
### morning briefing automation (total ~None)
  ❌ HTTP Error 403: rate limit exceeded

## HuggingFace — modelos para CPU-only inference
### free inference
  - **sparse-encoder/example-inference-free-splade-distilbert-base-uncased-nq** — feature-extraction (⭐5 ⬇️0)
  - **yjoonjang/inference-free-splade-ko-v1** — feature-extraction (⭐4 ⬇️0)
  - **Omartificial-Intelligence-Space/inference-free-splade-distilbert-base-Arabic-cased-nq** — feature-extraction (⭐3 ⬇️0)
  - **nlpai-lab/KURE-Sparse-nano-inference-free** — feature-extraction (⭐2 ⬇️0)
  - **tomaarsen/inference-free-splade-bert-tiny-nq** — feature-extraction (⭐1 ⬇️34)
### CPU inference small

## HOLYAI system analysis (cerebro conclusion)
**Sleep-time mechanism (GitHub Actions cron):**
- Public repo: unlimited minutes (no quota) · Private: 2,000 min/month Free plan
- Cron min interval: */5 * * * * — best-effort, can be delayed at peak hours (start of hour UTC, midnight UTC)
- Job limit: 6h per job · Workflow run limit: 35 days · Public inactivity: 60 days auto-disable
- Scheduled only on default branch — cron file must be committed on default branch
- Notifications to last-modified cron author (not to other members of the team)
- Cold-start bug (private repos): nouveau scheduled may not fire until a push or UI toggle

**Recommendation for HOLYAI sleep-time system:**
1. Public repo (unlimited Actions min) — but business code public. Private = 2,000 min/mo.
2. Cron at odd times (non-peak): 17 2 * * * or 47 14 * * * — avoiding start of hour
3. workflow_dispatch manual trigger alongside schedule — backfill + manual test
4. Alpine-like trigger philosophy: heavy lifts at 6:00 AM only (not hourly)
5. GitHub-Actions = single source of truth for sleep-time runs

**Exploiter free tiers to the MAX:**
- GitHub Actions public = unlimited min (BIZ ops)
- HuggingFace CPU Spaces = 2vCPU/16GB (cerebro teacher agent, public demos)
- Kaggle T4 (GPU) = 23.32h restantes / semana (video gen, CogVideoX-2B correcto)
- Colab T4 (sin quota pub en browser) = fallback GPU
- GitLab CI = 400 min/mo (notificaciones)
- Upstash Box = 2vCPU/4GB ×10 boxes (worker pool for small tasks)

**What cerebro needs from user:**
- GitHub repo (public or private, and which) — push cerebro code
- Secrets for external services (Brevo, Twilio, Gmail, Meta, Telegram, Metricool, OCI)
- Local .github/workflows/ — or enable push access

---
2026-12-17T07:30:49+00:00
