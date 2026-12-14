#!/bin/bash
# tools/render.sh <exchange-id> "<Exchange Name>" <version> [outdir]
# Renders one listing video and delivers it as "GL GEN Live <Exchange Name> v<version>.mp4" (1080p, audio at -14 LUFS).
#   bash tools/render.sh kucoin "KuCoin" 1
#   bash tools/render.sh okxboost "OKX Boost" 3 ~/Desktop
set -e
cd "$(dirname "$0")/.."
ID="$1"; NAME="$2"; V="${3:-1}"; OUT="${4:-renders}"
if [ -z "$ID" ] || [ -z "$NAME" ]; then
  echo "usage: bash tools/render.sh <exchange-id> \"<Exchange Name>\" <version> [outdir]"; exit 1
fi
if ! grep -q "{\"value\":\"$ID\"" index.html; then
  echo "Unknown exchange id '$ID'. Add it to the exchange enum and the EX table in index.html first."; exit 1
fi
# licensed media (music, sound effects, fonts) are not in the public repo: they come in the media pack
missing=0
for f in $(grep -o 'src="assets/[^"]*"' index.html | sed 's/src="//; s/"$//' | sort -u) assets/fonts/F37Lineca-VF.ttf assets/fonts/SuisseIntlMono-Regular.ttf; do
  [ -f "$f" ] || { echo "missing: $f"; missing=1; }
done
if [ "$missing" = 1 ]; then
  echo "The media pack is not installed. Ask the GenLayer design team for 'GL Exchange Listing Media Pack' and unzip it into this folder (it fills assets/music, assets/sfx and assets/fonts)."
  exit 1
fi
command -v ffmpeg >/dev/null || { echo "ffmpeg is missing (brew install ffmpeg)"; exit 1; }
mkdir -p renders "$OUT"
RAW="renders/genlayer-$ID-dark-v$V-raw.mp4"
npx -y hyperframes@0.8.181 render . -q high --crf 10 --variables "{\"exchange\":\"$ID\",\"theme\":\"dark\",\"tile\":\"app\"}" -o "$RAW"
FINAL="$OUT/GL GEN Live $NAME v$V.mp4"
ffmpeg -loglevel error -y -i "$RAW" -c:v copy -af loudnorm=I=-14:TP=-1:LRA=11 -c:a aac -b:a 320k -ar 48000 "$FINAL"
echo "done: $FINAL"
