#!/bin/bash
# E5-E8 render — ready to run when Modal workspace unpauses
# Usage: bash uptime/render_e5_e8.sh
set -e
cd "$(dirname "$0")/.."
echo "[1/3] Rendering E5-E8 via Modal (720p 24fps nativo)..."
HOLYAI_SCENES=5,6,7,8 HOLYAI_FRAMES=121 modal run uptime/film_t2v_24fps.py
echo "[2/3] Downloading scenes 5-8..."
for n in 05 06 07 08; do
  modal volume get holyaiwood-uptime /uptime/t2v_v2/scene_${n}.mp4 uptime/t2v_v2/scene_${n}.mp4 --force
done
echo "[3/3] Assembling final film (E1-E8 + dialogue + audio + grade)..."
bash uptime/assemble_v2.sh
