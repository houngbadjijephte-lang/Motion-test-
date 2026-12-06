#!/usr/bin/env bash
# The versions of the validated film, cut frame-accurately from renders/zeroh-film.mp4 (30 fps), with the song
# (assets/music.wav) or the sounds alone (assets/sfx.wav). Run from the zeroh folder after the film's render:
#   npx --yes hyperframes@0.10.15 render --quality delivery --output renders/zeroh-film.mp4
#   bash tools/versions.sh
# 15 s (ads):  frames 457 -> 900 (15.233 -> 30 s): the last photos, the manifesto, the drop, the figures, the slogan,
#              the grid and zerohmova.com. It starts on beat 55 of the song, the last beat before the manifesto's bar.
# 6 s (hook):  frames 720 -> 900 (24.0 -> 30 s): the slogan in colour, the dive into the O, the grid and zerohmova.com. Beat 76.
# 30 s without the song: the same picture with the sounds alone (whooshes, riser, click), for adding the song in the app.
set -euo pipefail
FILM=renders/zeroh-film.mp4
V=(-c:v libx264 -preset slow -crf 14 -pix_fmt yuv420p -profile:v high -movflags +faststart)
A=(-c:a aac -b:a 192k -ar 48000)
cut() {  # out first_frame last_frame(exclusive)
  local s; s=$(python3 -c "print(f'{$2/30:.6f}')")
  ffmpeg -v error -y -i "$FILM" -i assets/music.wav -filter_complex \
    "[0:v]trim=start_frame=$2:end_frame=$3,setpts=PTS-STARTPTS[v];[1:a]atrim=start=$s:duration=$(python3 -c "print(f'{($3-$2)/30:.6f}')"),asetpts=PTS-STARTPTS,afade=t=in:d=0.008[a]" \
    -map "[v]" -map "[a]" "${V[@]}" "${A[@]}" "$1"
}
cp "$FILM" renders/zeroh-30s-9x16.mp4
cut renders/zeroh-15s-9x16.mp4 457 900
cut renders/zeroh-6s-9x16.mp4 720 900
ffmpeg -v error -y -i "$FILM" -i assets/sfx.wav -map 0:v -map 1:a -c:v copy "${A[@]}" -shortest -movflags +faststart \
  renders/zeroh-30s-9x16-sans-musique.mp4
for f in renders/zeroh-30s-9x16.mp4 renders/zeroh-15s-9x16.mp4 renders/zeroh-6s-9x16.mp4 renders/zeroh-30s-9x16-sans-musique.mp4; do
  d=$(ffprobe -v error -show_entries format=duration -of csv=p=0 "$f")
  n=$(ffprobe -v error -select_streams v -show_entries stream=nb_frames -of csv=p=0 "$f")
  l=$(ffmpeg -hide_banner -nostats -i "$f" -af ebur128=peak=true -f null - 2>&1 | awk '/I:/{i=$2} /Peak:/{p=$2} END{print i" LUFS, peak "p" dBFS"}')
  echo "$f  ${d}s  ${n} frames  $l"
done
