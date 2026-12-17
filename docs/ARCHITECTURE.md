# 🏛️ Arquitectura — HOLYAIWOOD · Sistema de Cine

```
.
├── cerebro/                   # always-on thinker (con internet)
│   ├── brain.py              # heartbeat 30s + scan hora
│   ├── hub.py                # GitHub / HF / Kaggle — internet real
│   ├── state.md              # estado del cerebro (heartbeat)
│   ├── trends.md             # trends log (append, cada hora)
│   └── state.md
│
├── sistema/                   # CLI — todo el poder estructurado
│   ├── __init__.py
│   └── cli.py                # status / cerebro / trends / plan / help
│
├── configs/                   # proyectos de película (film-agnostic)
│   └── film.example.yaml
│
├── docs/                      # TOOL.md · ARCHITECTURE.md · ESTADO.md
│
├── tests/                     # smoke tests
│   └── test_cerebro.py
│
└── archive/                   # viejo proyecto (Elena v7) — fuera de foco
    └── old_elena_v7/
```

## Capas

1. **Cerebro** (always-on) — heartbeat + scan hora. Vive en background.
2. **CLI** (`sistema/cli.py`) — superficie de lectura/observación. No decide rollouts.
3. **Config** (configs/) — la película que se va a hacer (user-editable).
4. **Pipeline** (estructura) — 10 fases dibujadas; implementadas conforme vaya el usuario.
5. **Docs** — honestos: qué existe, qué falta.

## Cómo el cerebro mejora sin gastar nada

- Lee estado del tool cada 30s
- Cada hora: GitHub / HuggingFace / Kaggle → trends.md (append)
- El usuario decide qué mejorar implementando — no el cerebro

## Cómo el cerebro NO se pierde

- Si internet cae: registra el error y sigue (timeouts 20-25s)
- Si una API falla: registra y no bloquea el loop
- No envía datos personales a terceros
