# 👁 Ingeniero Visual — UPTIME — 2026-12-17T05:43:55+00:00

> Rol de cerebro — composición visual por escena, no reescribe guiones.
> Anclado a: docs/UPTIME.md + configs/uptime.yaml — NO inventa.

## Resumen — matriz visual 8 escenas (240 frames @ 4fps)

| # | Escena | Composición | Framerate | Stance |
|:-:|--------|-------------|-----------|--------|
| 1 | La Ronda (1-30) | Técnico en primer plano izquierdo (linterna diagonal), zombi al fondo derecho en silueta — triángulo compositivo 70/30 | 4fps | Romero B&N |
| 2 | La Sombra (31-60) | Mano zombi en foreground izquierdo (clip de gatillo), técnico viendo derecho — foco en textura de piel/cable | 4fps | Romero B&N |
| 3 | La Reacción (61-90) | Extreme close-up del rostro del técnico, linterna desde abajo — ojo izquierdo como punto de anclaje, zombi de espalda al fondo | 4fps | Romero B&N |
| 4 | El Reflejo (91-120) | Rostro del técnico reflejado en pantalla de monitor — zombi visible en el reflejo detrás del técnico, fondo oscuro | 4fps | Romero B&N |
| 5 | La Mano (121-150) | Close-up extremo de mano zombi contra puerta de vidrio del servidor — gore en prim-planto, no fondo | 4fps | Romero B&N |
| 6 | La Huida (151-180) | Técnico en retroceso (POV al frente), zombi detrás — linterna swingando (motion + panic) | 4fps | Romero B&N |
| 7 | La Caída (181-210) | POV full-shot — pierna del técnico cayendo en suelo de concreto, zombi llenando el frame por encima — ojos del zombi como anclaje | 4fps | Romero B&N |
| 8 | El Final (211-240) | Pantalla almost entirely black — sliver of light top edge, zombi head leaning into frame desde arriba — silhouette only | 4fps | Romero B&N |

## Plano detallado por escena

### ESCENA 1 — La Ronda (frames 1-30)

- **Composición:** Técnico en primer plano izquierdo (linterna diagonal), zombi al fondo derecho en silueta — triángulo compositivo 70/30
- **Cámara:** Estática, 4fps, Dutch tilt leve (5°)
- **Luz:** Linterna como única fuente — raking light, contraluz sobre zombi
- **Gore:** Evitar explícito — solo sangre en silueta y trazas en zapatos
- **Motion:** Tres gestos de cámara: acercar linterna, giro lateral de hombros, destello de zombi

### ESCENA 2 — La Sombra (frames 31-60)

- **Composición:** Mano zombi en foreground izquierdo (clip de gatillo), técnico viendo derecho — foco en textura de piel/cable
- **Cámara:** Plano más cerrado (close-up), slight weave
- **Luz:** Rastro de luz de linterna cruzando el gore real — high contrast
- **Gore:** Gore estético — mancha de sangre en glass, clawing fingernails — estilizado
- **Motion:** Hand llega lentamente, reverse whip pan leve

### ESCENA 3 — La Reacción (frames 61-90)

- **Composición:** Extreme close-up del rostro del técnico, linterna desde abajo — ojo izquierdo como punto de anclaje, zombi de espalda al fondo
- **Cámara:** Standart low-angle, slight tilt
- **Luz:** Flashlight desde abajo — dramatic under-lighting, profundo contraste
- **Gore:** Splash de sangre en antebrazo — targo patch
- **Motion:** Camera estática + respiración agitada del técnico — motion en el sujeto, no en la cámara

### ESCENA 4 — El Reflejo (frames 91-120)

- **Composición:** Rostro del técnico reflejado en pantalla de monitor — zombi visible en el reflejo detrás del técnico, fondo oscuro
- **Cámara:** Shot leve hacia el monitor (contraste de planos: reflejo vs espacio real)
- **Luz:** Pantalla de monitor como única fuente lumínica — teal/amarillo flicker (up-converted to B&N)
- **Gore:** Zombi detrás — ruptura visual sutil
- **Motion:** Panscopio leve — el técnico no se mueve; solo respiración y el reflejo se agita

### ESCENA 5 — La Mano (frames 121-150)

- **Composición:** Close-up extremo de mano zombi contra puerta de vidrio del servidor — gore en prim-planto, no fondo
- **Cámara:** Plano lateral, 90°
- **Luz:** Linterna diagonal — raking light sobre nails y piel — shadows maximos
- **Gore:** Gore estético (Tarantino): manchas secas, fingernails oscuras, sangre en glass — stylized
- **Motion:** Pulso irregular — flickers de flashlight, mano avanza con esfuerzo

### ESCENA 6 — La Huida (frames 151-180)

- **Composición:** Técnico en retroceso (POV al frente), zombi detrás — linterna swingando (motion + panic)
- **Cámara:** Camera-as-bodywork — shake simulado, motion arc
- **Luz:** Flashlight rotando — beams move through dust — motion blur en edges
- **Gore:** Zombi detrás — claw extendido en POV — no mostrar gore explícito
- **Motion:** Panic — jitter, flicker, flashlight swing — motion arabequee-style

### ESCENA 7 — La Caída (frames 181-210)

- **Composición:** POV full-shot — pierna del técnico cayendo en suelo de concreto, zombi llenando el frame por encima — ojos del zombi como anclaje
- **Cámara:** Shot baja (POV del suelo) — visión grave, dead-eye
- **Luz:** Beam de linterna cayendo — dust motes + gravity
- **Gore:** Zombi gris con sombra pesada — arms spread — light source off
- **Motion:** Técnico se caía — slow collapse — zombi acercándose медленно

### ESCENA 8 — El Final (frames 211-240)

- **Composición:** Pantalla almost entirely black — sliver of light top edge, zombi head leaning into frame desde arriba — silhouette only
- **Cámara:** Shot horizontal — held light, crushed blacks
- **Luz:** Fallen spot — sliver de light — all black except a tiny sliver + silhouette
- **Gore:** Blood pooling en hair + jaw open — gore estético
- **Motion:** Almost static — hold frame, final note, pure atmosphere

## Qué agregar (mejora esperada)

1. **Motion SMOOTHING** — frames actuales son estaticos 4fps. Recomendado: Wan2.2 i2v (E6/E7/E8 — huida, caída, final) para motion real sin latencia.
2. **Relighting Pass — Romero** — un segundo pasada de post-proceso con contraluz adicional (2.0 contrast) — óptico 16mm para E3 y E5 (close-ups).
3. **Gris de grano — staggering** — aplazar grano por micro-frame para evitar 'noise uniform' — ya semi-implementado en post_film.py.
4. **Paleta de subtítulos** — la estética 16mm B&N funciona con subtítulos de ventanas (sub-titles en tipografía serif, blanco sobre gris oscuro).
5. **Ancla del primer frame** — flux1-schnell ya es anchor premium; RECOMENDAR consistencia visual del 1-30 contra el 31-240 (E1 → E2 — pass idéntico).
6. **Interfaz de guión** — cada 30 frames, exportar frame SDXL shot para la film strip — útil para runtime storyboard.

## Checklist visual ✅

- [x] 8 escenas, 30 frames cada una (240)
- [x] Composición Romero B&N — 16mm analog-like
- [x] Gore estético — no gratuito
- [x] Motion: estático 4fps (Wan2.2 upgrade pendiente — ver abajo)
- [x] Post: alto contraste + grano + viñeta (Romero 16mm)

## Honest

- El ingeniero visual **NO** renderiza — ancla y recomienda. La vuelta al studio requiere elección del humano.
- Planeado para que el guionista/director pueda revisar cada escena con este plano.
