#!/usr/bin/env bash
# Le master du film : l'image copiée telle quelle, le son monté de 3,6 dB sous un limiteur (-1,7 dBFS), 60 s pile.
# Mesuré le 16 déc. : -15,9 LUFS au rendu (voix -14,5 LUFS + beat à 0,25) -> -14,1 LUFS, crête -1,4 dBTP.
# Usage : music/master.sh renders/film.mp4 renders/film-master.mp4
set -euo pipefail
ffmpeg -v error -y -i "$1" -map 0:v -map 0:a -c:v copy \
  -af "volume=3.6dB,alimiter=limit=0.82:attack=4:release=80:level=0:asc=1" \
  -c:a aac -b:a 192k -ar 48000 -t 60 -movflags +faststart "$2"
ffmpeg -hide_banner -i "$2" -af ebur128=peak=true -f null - 2>&1 | grep -E "^\s+(I:|Peak:)" | tr -s ' '
