#!/bin/bash
# Mux silent render with the final mix, normalize to -14 LUFS (YouTube), AAC 320k.
set -e
cd "$(dirname "$0")/.."
ffmpeg -y -loglevel error -i build/mix_raw.wav -af loudnorm=I=-14:TP=-1.0:LRA=11:print_format=summary -ar 48000 build/mix_final.wav
ffmpeg -y -loglevel error -i build/video.mp4 -i build/mix_final.wav -map 0:v -map 1:a \
  -c:v libx264 -preset slow -crf 19 -pix_fmt yuv420p -profile:v high -level 4.2 -r 30 -g 60 -bf 2 \
  -c:a aac -b:a 320k -ar 48000 -movflags +faststart -t 150 \
  -metadata title="What If Naruto Joined the Akatsuki?" "out/What_If_Naruto_Joined_the_Akatsuki.mp4"
