---
name: genlayer-partner-card
description: Make the GenLayer | <Partner> card for any new partnership, collaboration, integration or ecosystem partner. GenLayer logo, a thin grey bar as tall as the logos, the partner's full official logo with its name, and a mono caption such as ECOSYSTEM PARTNER below, 1920×1080 on black, in Colour and White. Use whenever someone announces a partner or asks for a partner card, partnership image, collab banner or "GenLayer x <partner>" graphic.
---

# GenLayer partner card

Each partnership gets one image. Every new partner should look like the approved Arbitrum cards in `reference/`, with only the partner logo changed:

- `reference/arbitrum_color.png`
- `reference/arbitrum_white.png`

`card.py` builds the card. The layout is fixed in the script, and only the partner changes.

## Rules (approved, don't change them)

- **The GenLayer logo is the current master** (`assets/GenLayer_Logo_White.svg`), 566 px wide. The script finds it in the repo, or fetches it from GitHub if you only installed the skill.
- **The partner logo is the full lockup, symbol and name.** A symbol on its own is not enough.
- **Use a bar, not a ×.** It is 3 px wide, grey `#3D3D3D` on black, and only as tall as the taller of the two logos, never taller.
- **The logos sit close.** There are 80 px from each logo to the bar. The whole block (logo | bar | logo) is centred on the frame.
- **The caption is always there.** Use Suisse Intl Mono, uppercase, 24 px, +6 % tracking, grey `#8E8E8E`, centred under the block. The default is `ECOSYSTEM PARTNER`. Use another word only if the announcement says so (PARTNERSHIP, INTEGRATION, COLLABORATION).
- **Make two looks on black:** `Color` (the partner's full-colour logo for dark grounds, with white text) and `White` (the partner's one-colour white logo). Deliver both. A white-ground version (`--black`) is only made on request.
- **The two logos weigh the same.** The partner logo gets the same visual area as GenLayer × `--area` (1.1 by default). Heavy or tall logos need less (0.9–1.0), thin or long ones need more (1.2–1.3). Judge on the PNG, next to the Arbitrum reference.

## Steps

1. **Get the official logo, in vector.** Look in this order: the partner's brand kit or press kit, the SVG in their site header (`/logo.svg`, `/brand`), then their own GitHub repos. Never redraw or trace a logo. If a site blocks curl (Cloudflare), open it in headless Chrome and `fetch()` the file from inside the page. Before you use a file, check it against the logo on their live site, because old wordmarks float around GitHub.
2. **Save it** in `assets/partners/<partner>/` as `<Partner>_Logo_White.svg` (one colour, for dark grounds) and `<Partner>_Logo_Color.svg` (full colour, for dark grounds). If their kit has no colour-on-dark lockup, build one from their official pieces: the colour mark goes in the box of the white mark, and the wordmark stays white. `assets/partners/arbitrum/Arbitrum_Logo_Color.svg` was made that way.
3. **Build the card** from the repo root:

       python3 .claude/skills/genlayer-partner-card/card.py --partner "<Partner>" \
         --white assets/partners/<partner>/<Partner>_Logo_White.svg \
         --color assets/partners/<partner>/<Partner>_Logo_Color.svg \
         --version v1 --out out/<partner>

   Add `--caption "PARTNERSHIP"` or `--area 1.0` when needed. The files come out as `YYMMDD GL <Partner> Partner Card Color v1.png` and `.svg`, with the date set to today.
4. **Look at both PNGs before sharing them.** Check that the logos weigh the same, that the bar is no taller than the logos, and that the caption is set in Suisse Mono, not a fallback font. Post the PNG. The SVG names the font but does not embed it.

## Requirements

- Python 3 and Google Chrome (headless, used to measure the logos and render).
- **Suisse Intl Mono Regular.** The font is licensed to GenLayer and **not in this public repo**. The script looks for it in `--mono-font`, then `$GL_MONO_FONT`, then your installed fonts (`~/Library/Fonts`), and never uses a Trial cut. Ask the design team for the file if you don't have it.
- `card.py` inlines Illustrator `<style>` classes and prefixes ids, so any official SVG nests safely. A PNG logo also works, but it must be trimmed to its ink.
