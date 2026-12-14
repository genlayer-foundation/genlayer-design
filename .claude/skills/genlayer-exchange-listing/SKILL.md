---
name: genlayer-exchange-listing
description: Make the GenLayer "$GEN is live on <Exchange>" exchange launch / listing video, the approved "out of the box" sting (one black box opens, the exchange's real app icon rises out, facts pop in, GenLayer | exchange lockup). 10 s, 1920×1080, HyperFrames. Use when someone asks for an exchange launch video, a listing video, an exchange announcement, "GEN live in exchanges", or a new exchange or DEX (Gate, KuCoin, Bitget, Aero…). Also for «vídeo de listing», «vídeo de lanzamiento en exchange», «el de los exchanges», «haz el de <exchange>».
---

# GenLayer exchange listing video

The approved template ("GEN live in exchanges") announces $GEN on a new exchange. It lasts 10 s at 1920×1080 and 30 fps, and is cut to the music (128 BPM, the drop at 2 s).

1. A black box with the GenLayer mark on its lid takes a quarter turn.
2. On the drop it unfolds on its hinges, and the exchange's REAL APP ICON rises out (the first logo people recognise).
3. Notes pop in on the beat, all mono caps: MARKET / SPOT, TRADING / LIVE NOW, DEPOSITS / OPEN NOW.
4. The icon flies at the camera and cuts to the GenLayer | exchange lockup, with "$GEN is live on <Exchange>" and "SPOT · LIVE NOW" below.

The project is the `template/` folder next to this file (in the team repo: `genlayer-foundation/genlayer-design`, `.claude/skills/genlayer-exchange-listing/template`). Copy it to the project folder you're working in and work on that copy, never on the installed skill. In Pablo's studio the live copy is `03 Campaigns/260624 TGE/01 Token Launch/04 Exchanges/01 Listing Videos/00 Pr/exchange-listing`.

## Install (once)

1. Install the skill, template included, from the team repo:

       mkdir -p ~/.claude/skills && curl -fsSL https://codeload.github.com/genlayer-foundation/genlayer-design/tar.gz/main | tar -xz --strip-components=3 -C ~/.claude/skills genlayer-design-main/.claude/skills/genlayer-exchange-listing

2. **Media pack.** The music (Epidemic Sound), the sound effects and the fonts (F37 Lineca, Suisse Intl Mono) are licensed, so they are not in the public repo. Ask the GenLayer design team for `GL Exchange Listing Media Pack.zip` (team Drive) and unzip it inside your copy of `template/`. It fills `assets/music`, `assets/sfx` and `assets/fonts`. `tools/render.sh` stops and says so if anything is missing. Never commit these files to a public repo.
3. Have Node 22+, Google Chrome and ffmpeg (`brew install node ffmpeg`).
4. Ask Claude something like "make the exchange launch video for KuCoin". The first render downloads HyperFrames by itself through `npx`.

## Rules (all approved by Pablo, don't change them)

- **One box only.** Never use the field of 15×15 cubes; that is a different, rejected piece.
- **Dark theme** (everything black) for every listing.
- **No date and no pair** on screen, only LIVE NOW. Exchanges get `pair: ""`. The end line reads `SPOT · LIVE NOW`.
- **DEX or aggregator** (KyberSwap, PancakeSwap, Aero): headline "$GEN is tradable on X", with no market, no pair and no deposits note.
- **Official logos only.** Take them from the exchange's media kit or press page, or the SVG in their site header. Never draw them by hand. If a site blocks curl (Cloudflare), open it in headless Chrome and `fetch()` the SVG from inside the page.
- **The lockup logo is one colour (white).** Use the brand's own single-colour version if its kit has one (Aero does).
- **GenLayer logo = the 2 Dec 2026 masters** (already in `template/assets/logos/genlayer-logo.svg` and `genlayer-mark.svg`): centred kite, mark 1.55× the capitals. If the brand changes them, copy the new white SVGs over those two files and run `node tools/build-logos.mjs`.
- **Lockup balance is automatic.** The GenLayer logo is 116 px tall, and the separator rule matches it. The exchange logo gets the same optical weight as GenLayer, measured on its visible ink (square root of the ink area × 0.8) and capped at 0.8 × the rule height. Both logos are centred vertically on their ink, and the WHOLE block (logo | rule | logo) is centred on the frame.
- **Tuning by eye:** compare the new exchange next to "GenLayer" on a snapshot and nudge it with `fit` in its `EX` entry: 1 = automatic, 1.2 = 20 % bigger. Bold logos need less (Gate 0.95, OKX Wallet 0.88, Kraken 0.85); thin or compact ones need more (Bitget 1.3, Aero 1.25, KuCoin 1.2, Bithumb 1.2). `logoH` is no longer used.
- **Padded SVG viewBoxes** (Gate, Aero) should be cropped to the ink in `tools/build-logos.mjs`.
- **App icon out of the box** (variable `tile`, default `app`). Rebuild the exchange's real App Store icon in vector in its `EX` entry: `app: { bg, fg, mark, size, edge }`. `bg` is the icon's background (a colour or a CSS gradient), `fg` the mark colour (leave it out to keep a multi-colour mark's own colours, as with Gate and Aero), `mark` another logo id if the icon uses a different symbol (OKX uses `okxx`, the five squares), `size` the mark's share of the tile (about 0.6 to 0.7), and `edge: true` adds a hairline to a black icon. Take the colours from the real icon: App Store artwork via `itunes.apple.com/search?entity=software&term=<name>&country=<market>` (Bithumb is only in `kr`, Bitvavo in `nl`, KuCoin in `sg`). Never paste the raster: it blurs when the icon flies at the camera, and stores sometimes carry promo stickers (Bithumb had an "AI" peel). If there is no app (a web DEX like Aero), use a white tile with the brand's icon. Watch out for impostor apps.
- **Labels:** mono caps only, never F37 Lineca.
- No fades. The motion is already approved, so don't retime anything.

## Add a new exchange

1. Put the official SVGs in `template/assets/logos/<id>-logo.svg` (full logo) and `<id>-mark.svg` (symbol only).
2. Add a line to `tools/build-logos.mjs`, for example:
   `kucoin: { logo: clean(read('kucoin-logo.svg')), mark: clean(read('kucoin-mark.svg')) },`
   Pass a second argument to `clean()` to crop the viewBox: `clean(svg, 'x y w h')`.
3. Run `node tools/build-logos.mjs` to regenerate `logos.js`.
4. In `index.html`, add the id to the `exchange` enum at the top, then add an entry to `EX`:
   `kucoin: { name: "KuCoin", pair: "", mark: { dark: "#00B47D", light: "#00B47D" }, markSize: 250, fit: 1.2, app: { bg: "#00B47D", fg: "#ffffff", size: 0.62 } },`
5. Check the end frame and a box frame before rendering:
   `bash tools/snap.sh dark kucoin /tmp/snap "3.6,9.6"`
   Compare the lockup with an approved one (bitget, mexc) and adjust `fit`.

## Render

Run this inside your copy of `template/`:

    bash tools/render.sh kucoin "KuCoin" 1

It checks the media pack, renders 1080p at high quality, normalises the audio to −14 LUFS (video stream copied) and delivers `renders/GL GEN Live KuCoin v1.mp4`. Pass a folder as the fourth argument to deliver somewhere else. Bump the version on every new round.

Exchanges already in the template: binance, coinbase, okx, okxboost (OKX Wallet), bitvavo, mexc, bitget, bithumb, kraken, kyberswap, pancakeswap, gate, kucoin, aero.

## Licences

The music (Epidemic Sound, "SUPERBOWL – Blue Steel"), the sound effects and the fonts (F37 Lineca, Suisse Intl Mono) are licensed to GenLayer work only. They travel only in the private media pack, never in a repo. The exchange logos belong to their owners and are used only to announce the listing.
