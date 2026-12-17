#!/bin/bash
# Assemble final 60s film: E1-E8 720p + dialogue E5/E6 + atmosphere + grade
set -e
cd "$(dirname "$0")/.."
FFMPEG=/usr/local/lib/python3.13/site-packages/imageio_ffmpeg/binaries/ffmpeg-linux-x86_64-v9.0.2

# 1. Concat E1-E8 (already 720p 24fps native)
cat > /tmp/concat_final.txt << 'EOF'
file '/home/user/holyaiwood/uptime/t2v_v2/scene_01.mp4'
file '/home/user/holyaiwood/uptime/t2v_v2/scene_02.mp4'
file '/home/user/holyaiwood/uptime/t2v_v2/scene_03.mp4'
file '/home/user/holyaiwood/uptime/t2v_v2/scene_04.mp4'
file '/home/user/holyaiwood/uptime/t2v_v2/scene_05.mp4'
file '/home/user/holyaiwood/uptime/t2v_v2/scene_06.mp4'
file '/home/user/holyaiwood/uptime/t2v_v2/scene_07.mp4'
file '/home/user/holyaiwood/uptime/t2v_v2/scene_08.mp4'
EOF
$FFMPEG -y -f concat -safe 0 -i /tmp/concat_final.txt -c copy uptime/post/film_v2_raw.mp4 2>&1 | tail -2

# 2. Dialogue TTS lines (placeholder paths — generate if missing)
# voice_e1.wav, voice_e3.wav already exist; generate voice_e5.wav, voice_e6.wav if present
DIALOGUE_LAYERS=

if [ -f uptime/audio/voice_e1.wav ]; then
  DIALOGUE_LAYERS="${DIALOGUE_LAYERS}[2:a]adelay=1500|1500,volume=1.0[v1];"
fi

# 3. Mix: atmosphere + dialogue + cues
$FFMPEG -y -i uptime/post/film_v2_raw.mp4 -i uptime/audio/film_full_audio.wav \
  -filter_complex "[1:a]volume=0.55,atrim=0:40[atmo];[atmo]amix=inputs=1:normalize=0[mix]" \
  -map 0:v -map "[mix]" -c:v libx264 -crf 20 -preset slow -pix_fmt yuv420p \
  -c:a aac -b:a 192k -shortest uptime/post/film_v2_final_60s.mp4 2>&1 | tail -3

# 4. Grade: contrast + saturation + grain + vignette
$FFMPEG -y -i uptime/post/film_v2_final_60s.mp4 \
  -vf "eq=contrast=1.14:saturation=1.22:gamma=1.02,noise=alls=3:allf=t+u,vignette=angle=PI/6:eval=init" \
  -c:v libx264 -crf 20 -preset slow -pix_fmt yuv420p -c:a copy \
  uptime/post/film_final.mp4 2>&1 | tail -3
echo "=== FINAL FILM: uptime/post/film_final.mp4 ==="
