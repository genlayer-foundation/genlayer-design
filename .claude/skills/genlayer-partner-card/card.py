#!/usr/bin/env python3
"""GenLayer | <Partner> card: the approved partner and collaboration card (Arbitrum v2, 14 Dec 2026).

GenLayer logo | grey bar as tall as the taller logo | partner logo, with a mono caption below.
1920x1080, SVG + PNG, one file per look.

    python3 card.py --partner Arbitrum \
        --white assets/partners/arbitrum/Arbitrum_Logo_White.svg \
        --color assets/partners/arbitrum/Arbitrum_Logo_Color.svg \
        --version v1 --out out/arbitrum

Looks (one per logo file given):
    --white  partner logo for dark grounds, one colour  -> "White" on black
    --color  partner full-colour logo for dark grounds  -> "Color" on black
    --black  partner logo for light grounds             -> "Black" on white
Relative paths are read from the current folder. SVG is best; a PNG must be trimmed to its ink.

Works from the genlayer-design repo (.claude/skills/genlayer-partner-card), from a user-level
install (~/.claude/skills, the GenLayer logo is then fetched from the repo) and from Pablo's studio.
The caption font, Suisse Intl Mono, is licensed and not in the public repo: pass --mono-font,
set GL_MONO_FONT, or have it installed in ~/Library/Fonts. Never use a Trial cut.
"""
import argparse, base64, datetime, json, re, struct, subprocess, tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]   # repo root or studio root, depending on where the skill lives
RAW = "https://raw.githubusercontent.com/genlayer-foundation/genlayer-design/main/assets"
# The 2 Dec 2026 GenLayer logo: studio master, else the design repo's copy, else fetched from it
GL = {
    "dark": [ROOT / "01 Brand/01 Logos/01 Logo/GL Logo White.svg", ROOT / "assets/GenLayer_Logo_White.svg",
             f"{RAW}/GenLayer_Logo_White.svg"],
    "light": [ROOT / "01 Brand/01 Logos/01 Logo/GL Logo Black.svg", ROOT / "assets/GenLayer_Logo_Black.svg",
              f"{RAW}/GenLayer_Logo_Black.svg"],
}
FONT_DIRS = [ROOT / "01 Brand/02 Fonts", Path.home() / "Library/Fonts", Path("/Library/Fonts"),
             Path.home() / ".fonts", Path.home() / ".local/share/fonts"]
CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"

# The approved layout (Arbitrum v2). Don't change these per partner; use --area instead.
W, H = 1920, 1080
GL_W = 566          # GenLayer logo width (the 2 Dec logo sized to the old logo's width)
GAP = 80            # logo to bar, each side
BAR_W = 3           # bar height = the taller of the two logos
CAP_SIZE, CAP_TRACK = 24, 0.06   # Suisse Intl Mono, uppercase, +6 %
CAP_GAP = 84        # bar foot to caption baseline; the block moves up by half of it
GROUNDS = {
    "dark": dict(bg="#000000", ink="#FFFFFF", bar="#3D3D3D", cap="#8E8E8E"),
    "light": dict(bg="#FFFFFF", ink="#000000", bar="#C4C4C4", cap="#8E8E8E"),
}
LOOKS = {"white": ("White", "dark"), "color": ("Color", "dark"), "black": ("Black", "light")}


def gl_logo(ground):
    for src in GL[ground]:
        if isinstance(src, Path):
            if src.exists():
                return src.read_text()
        else:
            import urllib.request
            return urllib.request.urlopen(src, timeout=20).read().decode()


def mono_font(given):
    """Suisse Intl Mono Regular: --mono-font, $GL_MONO_FONT, or the first non-Trial file in the font folders."""
    import os
    for f in (given, os.environ.get("GL_MONO_FONT")):
        if f:
            return Path(f).expanduser().resolve()
    for d in FONT_DIRS:
        if d.exists():
            for f in sorted(d.rglob("*")):
                n = f.name.lower().replace(" ", "").replace("-", "").replace("_", "")
                if ("suisseintlmono" in n and "regular" in n and "trial" not in n
                        and f.suffix.lower() in (".woff2", ".woff", ".otf", ".ttf")):
                    return f
    raise SystemExit("Suisse Intl Mono Regular not found. Pass --mono-font <file> or set GL_MONO_FONT. "
                     "It is licensed to GenLayer and kept out of the public repo; ask the design team for it.")


def read_logo(path, prefix, text=None):
    """Body + viewBox of a logo, ready to nest: classes inlined, ids prefixed, no XML junk."""
    path = Path(path)
    if text is None and path.suffix.lower() == ".png":
        data = path.read_bytes()
        w, h = struct.unpack(">II", data[16:24])
        b64 = base64.b64encode(data).decode()
        return f'<image width="{w}" height="{h}" href="data:image/png;base64,{b64}"/>', [0, 0, w, h]
    svg = text if text is not None else path.read_text()
    vb = re.search(r'viewBox="([^"]+)"', svg)
    if vb:
        vb = [float(v) for v in vb.group(1).replace(",", " ").split()]
    else:
        w = float(re.search(r'<svg[^>]*\bwidth="([\d.]+)', svg).group(1))
        h = float(re.search(r'<svg[^>]*\bheight="([\d.]+)', svg).group(1))
        vb = [0, 0, w, h]
    body = re.sub(r"<\?xml[^>]*\?>|<!--.*?-->|<!DOCTYPE[^>]*>", "", svg, flags=re.S)
    root = re.search(r"<svg[^>]*>", body, flags=re.S).group()
    body = re.sub(r"^.*?<svg[^>]*>", "", body, flags=re.S)
    body = re.sub(r"</svg>\s*$", "", body.strip())
    root_fill = re.search(r'\bfill="([^"]+)"', root)   # a colour set on the root <svg> must survive nesting
    if root_fill:
        body = f'<g fill="{root_fill.group(1)}">{body}</g>'
    # Illustrator-style <style> classes -> inline style, so two logos never share class names
    css = {}
    for block in re.findall(r"<style[^>]*>(.*?)</style>", body, flags=re.S):
        for sels, decl in re.findall(r"([^{}]+)\{([^}]*)\}", block):
            for sel in sels.split(","):
                sel = sel.strip()
                if sel.startswith("."):
                    css[sel[1:]] = css.get(sel[1:], "") + decl.strip().rstrip(";") + ";"
    body = re.sub(r"<style[^>]*>.*?</style>", "", body, flags=re.S)
    body = re.sub(r'class="([^"]+)"',
                  lambda m: f'style="{"".join(css.get(c, "") for c in m.group(1).split())}"', body)
    body = re.sub(r'\bid="([^"]+)"', rf'id="{prefix}-\1"', body)
    body = re.sub(r"url\(#([^)]+)\)", rf"url(#{prefix}-\1)", body)
    body = re.sub(r'href="#([^"]+)"', rf'href="#{prefix}-\1"', body)
    return body, vb


def bboxes(items):
    """Ink boxes of SVG bodies, measured in Chrome."""
    html = "<html><body>" + "".join(
        f'<svg viewBox="{" ".join(map(str, vb))}" width="400"><g id="g{i}">{b}</g></svg>'
        for i, (b, vb) in enumerate(items)
    ) + """<script>const out=[];document.querySelectorAll('g[id^=g]').forEach(g=>{const b=g.getBBox();out.push([b.x,b.y,b.width,b.height])});
    document.body.setAttribute('data-bb',JSON.stringify(out));</script></body></html>"""
    with tempfile.NamedTemporaryFile("w", suffix=".html", delete=False) as f:
        f.write(html)
    dom = subprocess.run([CHROME, "--headless=new", "--disable-gpu", "--dump-dom", f"file://{f.name}"],
                         capture_output=True, text=True).stdout
    Path(f.name).unlink()
    return json.loads(re.search(r'data-bb="([^"]+)"', dom).group(1).replace("&quot;", '"'))


def card(gl, gl_bb, partner, p_bb, ground, caption, area):
    g = GROUNDS[ground]
    gx, gy, gw, gh = gl_bb
    gl_s = GL_W / gw
    glw, glh = GL_W, gh * gl_s
    px, py, pw, ph = p_bb
    p_s = ((area * glw * glh) / (pw * ph)) ** 0.5   # same visual area as GenLayer, times --area
    pw_, ph_ = pw * p_s, ph * p_s
    bar_h = max(glh, ph_)
    x0 = (W - (glw + GAP + BAR_W + GAP + pw_)) / 2
    cy = H / 2 - (CAP_GAP / 2 if caption else 0)
    bx = x0 + glw + GAP
    px0 = bx + BAR_W + GAP
    cap = ""
    if caption:
        cap = (f'<text x="{W / 2}" y="{cy + bar_h / 2 + CAP_GAP:.1f}" text-anchor="middle" '
               f'font-family="Suisse Intl Mono" font-size="{CAP_SIZE}" letter-spacing="{CAP_TRACK}em" '
               f'fill="{g["cap"]}">{caption.upper()}</text>')
    return f'''<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" width="{W}" height="{H}" viewBox="0 0 {W} {H}">
<rect width="{W}" height="{H}" fill="{g["bg"]}"/>
<g transform="translate({x0:.2f} {cy - glh / 2:.2f}) scale({gl_s:.5f}) translate({-gx:.3f} {-gy:.3f})">{gl}</g>
<rect x="{bx:.2f}" y="{cy - bar_h / 2:.2f}" width="{BAR_W}" height="{bar_h:.2f}" rx="{BAR_W / 2}" fill="{g["bar"]}"/>
<g transform="translate({px0:.2f} {cy - ph_ / 2:.2f}) scale({p_s:.5f}) translate({-px:.3f} {-py:.3f})">{partner}</g>
{cap}
</svg>'''


def render_png(svg_path, png_path, font):
    html = svg_path.resolve().with_suffix(".html")
    html.write_text(
        f'<html><head><style>@font-face{{font-family:"Suisse Intl Mono";src:url("file://{font}")}}'
        f'body{{margin:0}}</style></head><body>{svg_path.read_text()}</body></html>')
    png_path = Path(png_path).resolve()
    for _ in range(3):  # Chrome sometimes exits non-zero on teardown after writing the file: trust the file
        png_path.unlink(missing_ok=True)
        subprocess.run([CHROME, "--headless=new", "--disable-gpu", "--hide-scrollbars", "--force-device-scale-factor=1",
                        "--virtual-time-budget=2000", f"--window-size={W},{H}", f"--screenshot={png_path}",
                        f"file://{html}"], capture_output=True)
        if png_path.exists() and png_path.stat().st_size > 0:
            break
    else:
        raise RuntimeError(f"Chrome did not write {png_path}")
    html.unlink()


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--partner", required=True, help="name as it goes in the file name, e.g. Arbitrum")
    ap.add_argument("--white", help="partner logo for dark grounds, one colour")
    ap.add_argument("--color", help="partner full-colour logo for dark grounds")
    ap.add_argument("--black", help="partner logo for light grounds")
    ap.add_argument("--caption", default="ECOSYSTEM PARTNER", help='always on; e.g. "PARTNERSHIP", "INTEGRATION"')
    ap.add_argument("--area", type=float, default=1.1,
                    help="partner area vs GenLayer, by eye: 1.1 default, heavy logos less, thin ones more")
    ap.add_argument("--version", default="v1")
    ap.add_argument("--date", default=datetime.date.today().strftime("%y%m%d"), help="YYMMDD")
    ap.add_argument("--mono-font", help="Suisse Intl Mono Regular file (woff2/otf/ttf)")
    ap.add_argument("--out", required=True, help="output folder (the workspace .context while Pablo picks)")
    a = ap.parse_args()

    files = {k: getattr(a, k) for k in LOOKS if getattr(a, k)}
    if not files:
        ap.error("give at least one of --white, --color, --black")
    font = mono_font(a.mono_font)
    out = Path(a.out)
    out.mkdir(parents=True, exist_ok=True)

    gls = {gr: read_logo(Path("gl.svg"), "gl", gl_logo(gr)) for gr in {LOOKS[k][1] for k in files}}
    partners = {k: read_logo(Path(f).expanduser(), "p") for k, f in files.items()}
    order = list(gls) + list(partners)
    boxes = dict(zip(order, bboxes([gls[k] for k in gls] + [partners[k] for k in partners])))

    for key, (body, _) in partners.items():
        look, ground = LOOKS[key]
        stem = f"{a.date} GL {a.partner} Partner Card {look} {a.version}"
        svg = out / f"{stem}.svg"
        svg.write_text(card(gls[ground][0], boxes[ground], body, boxes[key], ground, a.caption, a.area))
        render_png(svg, out / f"{stem}.png", font)
        print(out / f"{stem}.png")


if __name__ == "__main__":
    main()
