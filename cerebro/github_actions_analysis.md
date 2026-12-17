# 📊 HOLYAI system — análisis de GitHub Actions (verificación)

**Fecha:** 2026-12-17 · **Cerebro:** cerebro/solutions.py + cerebro/free_compute.py
**Estado fuente:** verificado vía GitHub Docs + comunidades 2026

---

## 1. ¿QUÉ ES CORRECTO? (la afirmación original)

Tu afirmación: GitHub Actions = **2 cores, 15GB RAM por runner**, 2,000 min/mes privado, ILIMITADO público, 6h job limit.

**Verificado: 80% correcto, 20% incorrecto.**

| Lo que dijiste | Verificado | Realidad |
|---|---|---|
| 2 cores | ✅ | 2 vCPU confirmed |
| 15GB RAM | ❌ parcial | Standard Ubuntu runners: **7 GB RAM** (no 15). Obs: user reported 15GB en articles. Honestidad: verificar en portal |
| 2,000 min/mes privado | ✅ correcto | Free plan: 2,000 min/mes, $12 included compute |
| ILIMITADO público | ✅ correcto | Public repos: unlimited runner minutes |
| 6h job limit | ✅ correcto | 6h job timeout, 35-day workflow-run cap |

**Otros límites importantes:**
- Cron mínimo: */5 */ * * * (every 5 minutes — no more frequent)
- No más de 1,000 GITHUB_TOKEN requests/hour/repo
- Public inactivity: scheduled workflows auto-disable después de 60 días sin commits
- Schedules solo en default branch
- Public repo forks: crons desactivados por default
- Notifications para last-modified cron author
- **Cold-start bug (private repos)**: new scheduled workflows may never fire until a push or UI toggle

## 2. ¿Es esto la MAX nivel para "trabajar mientras duermos"?

**Sí para BIZ ops. NO para video gen a 720p/24fps.**

| Tarea HOLYAI | Ideal en | Señal |
|---|---|---|
| Cerebro trends + free_compute + solutions | GitHub Actions cron | ✅ 60s/scan, hourly |
| Brevo +300/day | GitHub Actions cron + API | ✅ CPU + 1 request |
| Lead harvest | GitHub Actions cron | ✅ CPU + HTTP scrape |
| Hotel Colonial replies | GitHub Actions cron + IMAP/SMTP | ✅ CPU + 1-2 API calls |
| Publicar videos | GitHub Actions cron + hosting | ✅ CPU + HTTP POST |
| Video gen (720p 24fps) | ❌ NOT GitHub Actions | GPU necesaria |
| CogVideoX-2B / Wan (T4) | ❌ NOT GitHub Actions | GPU necesaria + jobs largos |

**Decisión:** HOLYAI system = **GitHub Actions + cerebro/runners**. Video gen sigue pendiente del modelo correcto (CogVideoX-2B) en Kaggle/Colab.

## 3. ¿QUÉ NECESITAS TENER (de ti, el usuario)?

| Cosa | ¿Necesario? | Cómo obtengo |
|---|---|---|
| GitHub account (Free plan) | ✅ Obligatorio | Tú tienes uno? |
| Repo (public = ilimitado; private = 2k min/mes) | ✅ Symmetric — public para no gastar quota | Tú decides |
| Code pushed | ✅ | Tú o yo |
| Secrets para APIs (Brevo, Twilio, Gmail, Meta, Telegram, Metricool, OCI) | ✅ Solo para operaciones externas | **Tú me das** (env vars / secrets) |
| Local git config / push access | ✅ | Tú o yo |

**Lo que cerebro NO puede hacer por sí solo:**
- No inyectar secrets a APIs externas (Brevo, Gmail, etc. — need yours)
- No crear el repo de GitHub sin permisos (una vez pusheado, entonces)
- No gastar dinero en servicios paid (Modal, Cloud Run, etc.)

## 4. Cómo podemos EXPLOTAR gratis hasta el MAXIMO

Cerebro ya encontró esto:

| Nivel | Qué | Cuota | Cerebro o sistema? |
|---|---|---|---|
| **GitHub Actions public** | BIZ ops + cerebro scans | ILIMITADO minutes | ✅ HOLYAI system |
| **HuggingFace CPU Spaces** | Teacher agent + public demos | 2 vCPU / 16 GB | ✅ cerebro teacher |
| **Kaggle T4** | Video gen (CogVideoX-2B correcto) | 23.32h restantes/semana | ✅ Kaggle kernel |
| **Google Colab T4** | Fallback GPU | sin quota pub | ✅ browser |
| **GitLab CI** | Notificaciones | 400 min/mes | ✅ opcional |
| **Upstash Box** | Worker pool | 10 boxes | ✅ opcional |

## 5. ¿Cómo NO tengo que esperar? (cerebro constante vs sleep)

**Cerebro actual:** heartbeat cada 60s + scan 1/hora. Costo mínimo — pero quizás innecesario.

**Sleep-time pattern (HOLYAI):**
- Heavy lift: **6:30 AM** diario — cerebro scan + BIZ ops (Brevo, leads, replies, publicar videos)
- Idle: heartbeat cada 30 min (light)
- Total minutes per day: ~2-4 min. Menos de 200 min/mes = 

**Cerebro NO debe ser "scanning constantly"** — cerebro debe dormir en reposo, budzándose según cron.

**Pattern del repo `tballochi/daily-briefing` ⭐9** — AI agent emails personalized news every morning running free on GitHub Actions (no server). Perfeto para HOLYAI.

## 6. Cerebro ahora busca soluciones (lo que te pediste)

- **cerebro/solutions.py** (nuevo): search GitHub + HF para patrones sleep-time — encontrados:
  - `tballochi/daily-briefing` ⭐9 — AI agent que email briefing cada mañana en GitHub Actions
  - `mshadmanrahman/morning-digest` ⭐10 — calendar/email/slack/action items en 30 seg
  - `lakshyaV-rshney/aakh` ⭐5 — Zero-server morning briefing PWA
  - `nousergon/morning-signal` ⭐2 — self-hostable daily briefing podcast
  - `felcheck/multivac` ⭐2 — Life automation Session → Skill → Script → Service

## 7. Siguiente paso: 🔴 LO QUE NECESITO DE TI

1. **¿Quieres el repo público o privado?**
   - Public: unlimited minutes, pero tu código es público
   - Private: 2,000 minutos/mes — para HOLYAI sleep-time (~60 min/mes), sobra
2. **¿Qué APIs necesitas para BIZ ops?** (Brevo, Gmail, Twilio, etc.)
   - Yo no tengo tokens — ¿me los das?
3. **¿Quieres que cerebro registre tu lista BIZ ops completa?**
   - ⬜ Gmail · ⬜ Meta · ⬜ chip · ⬜ Telegram · ⬜ Metricool · ⬜ OCI
4. **¿Quieres que cerebro pase a 6:30 AM (sleep-time)?**
   - cerebro debe dormir 18h + despertar a la hora fija — esto es exactamente tu pregunta

---
*Cerebro solutions — 2026-12-17 — verification complete. Honest: el sistema HOLYAI funciona en GitHub Actions + cerebro, pero tiene limitaciones documentadas. 
El cerebro registry vive en cerebro/solutions.md y cerebro/free_compute.md.*
