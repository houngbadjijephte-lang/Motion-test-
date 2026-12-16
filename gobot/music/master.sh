#!/usr/bin/env bash
# Le master du film : l'image copiée telle quelle, le son mis à -14 LUFS sous un limiteur (-1,7 dBFS), à la longueur
# de l'image. Le gain se calcule sur le rendu : -14 - (son niveau mesuré).
# Mesuré le 16 déc. : film de 60 s, -15,9 LUFS au rendu -> +3,6 dB ; film court (voix d'une traite), -14,6 -> +0,6 dB.
# Usage : music/master.sh renders/film.mp4 renders/film-master.mp4
set -euo pipefail
I=$(ffmpeg -hide_banner -i "$1" -af ebur128 -f null - 2>&1 | awk '/^ +I:/ {v=$2} END {print v}')
G=$(awk -v i="$I" 'BEGIN {printf "%.1f", -14 - i}')
echo "rendu : $I LUFS -> gain $G dB"
ffmpeg -v error -y -i "$1" -map 0:v -map 0:a -c:v copy \
  -af "volume=${G}dB,alimiter=limit=0.82:attack=4:release=80:level=0:asc=1" \
  -c:a aac -b:a 192k -ar 48000 -shortest -movflags +faststart "$2"
ffmpeg -hide_banner -i "$2" -af ebur128=peak=true -f null - 2>&1 | grep -E "^\s+(I:|Peak:)" | tr -s ' '
