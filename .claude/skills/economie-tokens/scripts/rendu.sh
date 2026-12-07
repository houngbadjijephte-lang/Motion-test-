#!/usr/bin/env bash
# Une ligne par fichier vidéo : durée, taille, i/s, images, poids, son et sonie intégrée (LUFS).
# Usage : rendu.sh fichier.mp4 [autre.mp4 ...]
set -uo pipefail
for f in "$@"; do
  v=$(ffprobe -v error -select_streams v:0 -count_packets -show_entries stream=width,height,r_frame_rate,nb_read_packets,codec_name -of csv=p=0 "$f")
  d=$(ffprobe -v error -show_entries format=duration -of csv=p=0 "$f")
  a=$(ffprobe -v error -select_streams a:0 -show_entries stream=codec_name,sample_rate -of csv=p=0 "$f")
  if [ -n "$a" ]; then
    l=$(ffmpeg -nostats -hide_banner -i "$f" -map 0:a:0 -af ebur128 -f null - 2>&1 | awk '/Integrated loudness/{f=1} f&&/I:/{print $2" LUFS"; exit}')
  else a="sans son"; l=""; fi
  s=$(du -h "$f" | cut -f1)
  printf '%s · %.2f s · vidéo %s · audio %s %s · %s\n' "$(basename "$f")" "$d" "$v" "$a" "$l" "$s"
done
