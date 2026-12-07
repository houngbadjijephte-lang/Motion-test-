#!/usr/bin/env bash
# Prépare une petite image à regarder, pour ne pas charger une image en pleine résolution.
# Usage : image.sh photo.png [largeur]
#         image.sh film.mp4 "1,5.5,12" [largeur]   -> une planche des images à ces instants
# Écrit un JPEG dans ${APERCU_DIR:-/tmp/apercus} et affiche son chemin. Largeur par défaut : 360 px par image.
set -euo pipefail
src="${1:?fichier}"; out="${APERCU_DIR:-/tmp/apercus}"; mkdir -p "$out"
base="$(basename "${src%.*}")"
case "$src" in
  *.mp4|*.mov|*.webm|*.mkv)
    times="${2:?instants, ex. 1,5.5,12}"; w="${3:-360}"
    IFS=',' read -ra T <<< "$times"; ins=(); i=0
    for t in "${T[@]}"; do
      ffmpeg -v error -y -ss "$t" -i "$src" -frames:v 1 -vf "scale=$w:-2" "$out/.f$i.png"
      ins+=(-i "$out/.f$i.png"); i=$((i+1))
    done
    dst="$out/$base-${times//,/_}.jpg"
    if [ "$i" -gt 1 ]; then ffmpeg -v error -y "${ins[@]}" -filter_complex "hstack=inputs=$i" -q:v 4 "$dst"
    else ffmpeg -v error -y -i "$out/.f0.png" -q:v 4 "$dst"; fi
    rm -f "$out"/.f*.png ;;
  *)
    w="${2:-720}"; dst="$out/$base-$w.jpg"
    ffmpeg -v error -y -i "$src" -vf "scale='min($w,iw)':-2" -q:v 4 "$dst" ;;
esac
echo "$dst"
