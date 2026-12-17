# HOLYAIWOOD · Sistema de Cine — v0.0.0 (from zero)

## Qué es

Una herramienta nueva, construida desde cero, para una nueva película.
**No arrastra contenido del proyecto anterior** (Elena v7) — eso quedó archivado en `archive/old_elena_v7/`.

Todo lo que aparece aquí está **estructurado pero marcado según su estado real**: ✅ real, ⚠️ esqueleto, ❌ falta.

## Qué hay AHORA (2026-12-15)

### 🧠 Cerebro (always-on, con internet)
- Corre en `cerebro/brain.py --loop` — heartbeat 30s (state.md)
- Cada 1 hora: escanea internet (GitHub trending + HuggingFace trending + Kaggle models/datasets)
- Append a `cerebro/trends.md` — sin auto-rewrite, sin gastos, sin intromisión
- Repos y modelos reales — si internet cae, registra el error y sigue

### 🎬 Pipeline (estructurado)
plan → script → prompts → gen → faces → parallax → film → montaje → audio → ship

- **plan** ✅ estructurado (configs/film.example.yaml)
- **script/prompts/gen/faces/montaje/audio/ship** ❌/⚠️ — sin contenido real yet

### 🛠️ Tests
- `tests/test_cerebro.py` — el cerebro responde en estado conocido

## Qué falta (honesto)

1. Un guión/proyecto real — el usuario lo define
2. GPU aprobada — Modal (producción) / Kaggle (experimentos) — requiere aprobación del usuario
3. Re-render del primer plano — requiere GPU real + aprobación
4. Audio + entrega — requiere film aprobado

## Reglas

- Sin GPU/dinero sin aprobación explícita del usuario
- Sin commits/deploys remotos sin aprobación
- Sin afirmaciones de que algo existe cuando no existe — todo marcado honesto

## Cómo usar

```bash
python3 sistema/cli.py status     # estado del tool
python3 sistema/cli.py cerebro    # estado del cerebro
python3 sistema/cli.py trends     # últimas tendencias registradas
python3 sistema/cli.py plan       # el pipeline estructurado
python3 cerebro/brain.py --loop --interval 30   # arrancar el cerebro
```
