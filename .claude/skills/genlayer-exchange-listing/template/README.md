# GEN live in exchanges — "out of the box" listing video

10 s, 1920×1080, 30 fps, cut to ES "SUPERBOWL – Blue Steel" (128 BPM, drop at 2 s). A black box with the GenLayer mark on its lid takes a quarter turn, unfolds on the drop, and the exchange's real app icon (vector rebuild) rises out. Mono labels land on the beat (MARKET / SPOT, TRADING / LIVE NOW, DEPOSITS / OPEN NOW), the icon flies at camera and the GenLayer | exchange lockup slams in with "$GEN is live on <Exchange>" and SPOT · LIVE NOW.

Render one exchange (ids: see the `exchange` enum at the top of index.html):

    npx -y hyperframes@0.8.181 render . -q high --crf 10 --variables '{"exchange":"kucoin","theme":"dark"}' -o renders/genlayer-kucoin-dark-v1-raw.mp4
    ffmpeg -i renders/genlayer-kucoin-dark-v1-raw.mp4 -c:v copy -af loudnorm=I=-14:TP=-1:LRA=11 -c:a aac -b:a 320k -ar 48000 "GL GEN Live KuCoin v1.mp4"

Logos: official SVGs in assets/logos, then `node tools/build-logos.mjs`. Per-exchange settings (headline, fit, app icon) live in the `EX` table in index.html. Stills: `tools/snap.sh dark <exchange> <outdir> "3.9,9.6"`. Full rules: the genlayer-exchange-listing skill (SKILL.md).
