# 🟠 HOLYAI — Sleep-time Automation (GitHub Actions)

## What is this
Sistema de automatización para HOLYAIWOOD que corre **mientras duermes** — GitHub Actions cron + cerebro (trends/free-compute/solutions) + BIZ ops (Brevo, leads, Hotel Colonial, publish).

## Cómo funciona

```
┌──────────────────────────────────────────────────────────┐
│  GitHub Actions cron  06:30 AM America/Guatemala          │
│    ↓                                                    │
│  cerebro/brain.py --sleep-time                           │
│    ↓                                                    │
│  ┌────────┬──────────┬──────────┬───────────┐           │
│  │ trends │ free_   │ solutions│ visual+   │           │
│  │ .md    │ compute │ .md      │ filosofia │           │
│  └──┬─────┴───┬─────┴────┬─────┴────┬─────┘           │
│     ▼         ▼          ▼          ▼                  │
│  cerebro/state.md + cerebro/*.md → AUTO-COMMIT            │
│     ▼                                                    │
│  biz ops scripts (BREVO/lead/hotel/youtube)               │
│  — gate por human approval (no auto-send sin humano)      │
└──────────────────────────────────────────────────────────┘
```

## Files clave
- `cerebro/brain.py` — HOLYAI cerebro (default: sleep-time, no loop)
- `cerebro/free_compute.py` — search GitHub/HF/Kaggle quota
- `cerebro/solutions.py` — search patrones sleep-time
- `.github/workflows/holyai-daily.yml` — cron 06:30 AM
- `.env.example` — 9 secretos externos documentados
- `scripts/holyai/` — Brevo, leads, hotel, youtube stubs
- `cerebro/state.md` — log + lista BIZ ops pending

## Requisitos
- GitHub account (Free plan) — para repo
- GitHub repo (public = ilimitado; private = 2,000 min/mes)
- 9 secretos externos (Brevo, Gmail, Meta, Telegram, Metricool, OCI, Twilio, YouTube, Scraper) — los das a cerebro

## Lo que cerebro NO hace (honesto)
- No publica videos sin human gate (publish_video.py requiere token + aprobación)
- No envía emails sin humano (brevo_send.py exits clean sin token)
- No envía PII a terceros (todos env output local — .gitignore)
- No gasta dinero (ningún servicio paid — todo gratis/manual)

## Honest constraints
- Cron solo en default branch
- Scheduled workflows: best-effort (puede demorar en peak hours)
- Job limit: 6h por job, 35 días por workflow
- 60-day public repo inactivity = auto-disable
- Cold-start bug en private repos (no firing hasta primer push)
- Public repo = código público (cuidado con business logic)

## Próximos pasos
1. ✅ Cerebro sleep-time activo
2. ⚠️ Repo GitHub no creado — cerebro espera decisión pública vs privada
3. ⚠️ Secrets externos — cerebro espera 9 secretos del usuario
4. ⚠️ Workflow no disparado — espera push a default branch
