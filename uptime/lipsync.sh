#!/bin/bash
# LatentSync lip-sync pipeline for Kaden close-ups (E3/E4) — ready when GPU available
# Usage: bash uptime/lipsync.sh  (requires GPU + whisper + LatentSync weights)
set -e
echo "[lipsync] Requires GPU workspace — ready for use once Modal/Kaggle available"
echo "[lipsync] E3 face: uptime/t2v_v2/scene_03.mp4 (E3 punch-in with Kaden face)"
echo "[lipsync] E4 face: uptime/t2v_v2/scene_04.mp4 (monitor reflection)"
echo "[lipsync] Voiceover tracks: uptime/audio/voice_e1.wav, voice_e3.wav"
echo "[lipsync] Model: LatentSync v1.6 (Apache 2.0, 18GB VRAM)"
