#!/bin/bash
# Build the COLOR hyperrealistic final film — color grade + audio mix
set -e
FFMPEG=/usr/local/lib/python3.13/site-packages/imageio_ffmpeg/binaries/ffmpeg-linux-x86_64-v9.0.2

# 1. Concatenate all 8 scenes
cat > /tmp/concat.txt << 'EOF'
file '/home/user/holyaiwood/uptime/t2v/scene_01.mp4'
file '/home/user/holyaiwood/uptime/t2v/scene_02.mp4'
file '/home/user/holyaiwood/uptime/t2v/scene_03.mp4'
file '/home/user/holyaiwood/uptime/t2v/scene_04.mp4'
file '/home/user/holyaiwood/uptime/t2v/scene_05.mp4'
file '/home/user/holyaiwood/uptime/t2v/scene_06.mp4'
file '/home/user/holyaiwood/uptime/t2v/scene_07.mp4'
file '/home/user/holyaiwood/uptime/t2v/scene_08.mp4'
EOF
$FFMPEG -y -f concat -safe 0 -i /tmp/concat.txt -c copy uptime/post/film_color_raw.mp4 2>&1 | tail -2

# 2. Color grade post-process: contrast + saturation + leve grain + leve vignette
$FFMPEG -y -i uptime/post/film_color_raw.mp4 \
  -vf "eq=contrast=1.18:saturation=1.20:gamma=1.02,noise=alls=4:allf=t+u,vignette=angle=PI/4" \
  -c:v libx264 -crf 21 -preset medium -pix_fmt yuv420p \
  uptime/post/film_color_graded.mp4 2>&1 | tail -3

# 3. Mix audio (atmos base + 4 cue tracks)
$FFMPEG -y -i uptime/post/film_color_graded.mp4 \
  -i uptime/audio/film_full_audio.wav \
  -i uptime/audio/scene_02.wav \
  -i uptime/audio/scene_05.wav \
  -i uptime/audio/scene_07.wav \
  -i uptime/audio/scene_08.wav \
  -filter_complex "[1:a]volume=0.7[base];[2:a]adelay=7500|7500,volume=0.55[s2];[3:a]adelay=30000|30000,volume=0.55[s5];[4:a]adelay=45000|45000,volume=0.85[s7];[5:a]adelay=52500|52500,volume=0.6[s8];[base][s2][s5][s7][s8]amix=inputs=5:normalize=0[mix]" \
  -map 0:v -map "[mix]" -c:v copy -c:a aac -b:a 192k -t 60 \
  uptime/post/film_color_final.mp4 2>&1 | tail -4

echo "=== DONE ==="
ls -la uptime/post/film_color*.mp4
