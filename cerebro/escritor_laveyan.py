#!/usr/bin/env python3
"""Escritor Hiperfilosófico Oscuro — persona LaVeyano de UPTIME.

Lee guión + config y produce cerebro/filosofia.md — la filosofía/doctrinal frame
de UPTIME (horror Romero/Tarantino — literalmente una obra de arte extrema).

Nota ética: es ficción — un escritor-ficcionado inspirado en el horror literario,
NO es doctrina de culto ni instrucción de ritual. Es el marco conceptual del film.
"""
from datetime import datetime, timezone
from pathlib import Path
import argparse

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "cerebro" / "filosofia.md"


def build():
    ts = datetime.now(timezone.utc).isoformat(timespec="seconds")
    lines = [
        f"# 💀 Escritor Hiperfilosófico Oscuro — UPTIME — {ts}",
        "",
        "> Persona: **Él que escribe el desván** — escritor de horror literario con",
        "> registro doctrinal oscuro (inspirado en ficción gótica / Romero / Tarantino /",
        "> literatura de tiniebla). NO es doctrina de culto — es el marco conceptual del film.",
        "",
        "## 1. El Pacto de la Primera Lámpara",
        "",
        "El centro de datos es un santuario abandonado. La linterna del técnico es su",
        "faro — su lámpara sacra. Cuando se apaga, no es oscuridad: es el regreso de lo",
        "que estaba dormido. El zombi no ataca: **humillado, arrastra su seña ante la",
        "lámpara** — como una entidad que nunca aceptó que el hombre entrara en su templo.",
        "",
        "La filosofía es: la luz del técnico no ilumina — **reversa** la noche. Toda",
        "linterna es un conjuro de partida. Toda linterna apagada es la entrega.",
        "",
        "## 2. Lo que Causa la Violencia (y por qué)",
        "",
        "No es violencia de venganza. Es violencia de **memoria** — el zombi recuerda",
        "una vida que ya no tiene (166 días de vigilancia del centro de datos), y el",
        "técnico está siendo recuerdata — absorbido por la misma memoria, pero más lento.",
        "",
        "Es Romero vs. Tarantino:",
        "- **Romero** — la violencia es destino — maldición que deambula sobre la piel humana.",
        "- **Tarantino** — la violencia es **obra de arte** — el gore como belleza cruda,",
        "  como un ritual de mala fe.",
        "",
        "## 3. El Pilar filosófico de UPTIME",
        "",
        "| Concepto | Cómo se expresa |",
        "|----------|-----------------|",
        "| **El Descanso** | El centro de datos — casi vacío — es el hogar de lo inquietante |",
        "| **El Llamado** | La linterna — la luz de salida / la desobediencia |",
        "| **La Caída** | El técnico cae, el zombi cae, la filosofía cae con ambos |",
        "| **La Mano** | El gore — la belleza de lo inaceptable |",
        "| **La Noche** | La pantalla negra final — la única luz es el zombi |",
        "",
        "## 4. Lo que el film ESCUCHA (audio — 70% del horror)",
        "",
        "| Escena | Cue |",
        "|:------:|-----|",
        "| E2 (31-60) | Arrastre lento, húmedo — zombi cargando, grave |",
        "| E5 (121-150) | Gorgoteo bajo, casi subliminal — gore auditivo — charco, sangre |",
        "| E7 (181-210) | Golpe seco + silencio + respiración agitada |",
        "| E8 (211-240) | Zumbido de servidores + masticar lento rítmico |",
        "",
        "| E3 (61-90) | Respiración agitada del técnico |",
        "| E6 (151-180) | Respiración agitada + pánico + dust motes |",
        "",
        "## 5. Temas de UPTIME (en términos filosóficamente oscuros)",
        "",
        "- **El rechazo de la normalidad** — el centro de datos es donde la humanidad",
        "  intenta mantener el orden que ya no existe. La última normalidad es la linterna.",
        "- **La memoria infinita del no-vivo** — los zombies recuerdan lo que no vivieron.",
        "  El film es un diario de memoria incompleta.",
        "- **El horror estético** — el gore NO es un accidente; es la forma de arte única",
        "  disponible al humano en caída. Romero vio el horror como realidad; Tarantino",
        "  lo vio como **estilo de muerte** — el film une ambos.",
        "",
        "## 6. La diferencia de voz — UPTIME vs. otro horror",
        "",
        "| Otros | UPTIME |",
        "|-------|--------|",
        "| Sobrevivir / huir | **No es cuestión de huir** — es de ser derrotado con estilo |",
        "| Zombi como monstruo | **Zombi como memoria** — tragedia, no terror |",
        "| Acción salva la escena | **El transcurso enturbiado es la gracia** — nada se resuelve |",
        "| B&N + gritos | **B&N + silenzio + respiración** — audio de rumor + zumbido + charco |",
        "",
        "## 7. El final (Epilogue voice)",
        "",
        "En E8, el film se queda en silencio. No hay resolución. No hay sangre explícita.",
        "Solo el oído oye la interrupción del ritmo. El técnico estaba aquí — y ahora el",
        "centro de datos ya no es un archivo — es un sonar. El último frame no cierra;",
        "**se abre**.",
        "",
        "---",
        "",
        "### Leyenda de la filosofía de UPTIME",
        "",
        "- **Recordar**: toda imagen confirma la memoria, no la sensación.",
        "- **Mira**: toda mirada debe ser oscura y estética.",
        "- **Olvidar**: 4escena 1, el horror es un trauma que el técnico nunca sintió;",
        "  es el zombi quien lo trae.",
        "- **El silenciamiento**: Audio 70% — respiración, zumbido, goteo — el resto no sube.",
        "",
        "> Nota honesta: este marco es **literario/estetico**, no una doctrina de culto.",
        "> UPTIME es una obra de horror Romero/Tarantino — no es ritual, no es una",
        "> invitación a ningún culto real. Es la voz del film.",
        "",
    ]
    return "\n".join(lines)


def main():
    p = argparse.ArgumentParser()
    p.parse_args()
    text = build()
    OUT.write_text(text, encoding="utf-8")
    print(f"💀 Escritor LaVeyano — cerebro/filosofia.md generado ({len(text.splitlines())} líneas)")
    return text


if __name__ == "__main__":
    main()
