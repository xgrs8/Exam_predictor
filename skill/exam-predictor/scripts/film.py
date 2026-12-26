"""A moving preview of the 3D graph for a README: it turns once while the path lights up.   python film.py <work folder> <file.webp>

Needs playwright with Chrome, and Pillow. GitHub plays animated WebP pictures in a README.
"""
import base64
import io
import os
import re
import sys

from PIL import Image
from playwright.sync_api import sync_playwright

WIDTH, HEIGHT, FPS, LOOP = 900, 540, 12, 13.0
STEPS = [(0, -1), (.5, 0), (1.4, 1), (2.4, 2), (3.5, 3), (4.7, 4), (5.9, 5), (7.0, 6), (7.7, "path"), (12.5, -1)]       # second, stage that lights up
BEST = 9.2                                                                                                                 # the film starts here, with the whole path lit

CAMERA = """([W, H, L, S]) => {T_.still(); T_.fit(); const c = document.createElement('canvas'); c.width = W; c.height = H; const x = c.getContext('2d'), cv = document.getElementById('web'); let i = 0;
 window.film = {step() {const t = (i / 60) % L; let m = S[0][1]; for (const [a, b] of S) if (t >= a) m = b; if (T_.get().mode !== m) {T_.set('mode', m); T_.aim(); T_.set('fresh', false)}
   const w = 2 * Math.PI * i / 60 / L; T_.view(T_.unit(T_.qm(T_.qa(0, 1, 0, .13 * Math.cos(w)), T_.qm(T_.home(), T_.qa(1, 0, 0, .44 * Math.sin(w))))));
   for (const o of [T_.get().nodes, T_.get().links]) for (const n of o) n.h += (n.h1 - n.h) * .12; T_.draw(1e5 + i * 1000 / 60); i++},
  shot() {x.fillStyle = getComputedStyle(document.documentElement).getPropertyValue('--back'); x.fillRect(0, 0, W, H); x.drawImage(cv, 0, 0, W, H); return c.toDataURL('image/jpeg', .96)}}}"""


def stage_only(page):
    """The page without its panel and buttons, so that the graph fills the picture."""
    def put(pattern, new):
        nonlocal page
        page, n = re.subn(pattern, new, page)
        if n != 1:
            raise ValueError(f"the page has changed, this part is not there once: {pattern}")
    put(r"top = W < 980 \? 66 : 84", "top = 26")
    put(r"bot = W < 561 \? 72 : 104", "bot = 58")
    put(r"left = tall \? 14 : W < 980 \? 70 : 66", "left = 60")
    put(r"right = tall \? 66 : W < 980 \? 84 : 78", "right = 60")
    put(r"used = \[\s*\[0, 0, W < 980[^;]*?\];", "used = [];")
    put(r"if \(!\$\('hint'\)\.className\) used\.push\([^;]*;", "")
    put(r"H - \(W < 561 \? 86 : 92\)", "H - 36")
    put(r"if \(spin && typeof mode !== 'number' && 'prmq'\.includes\(n\.t\)\)", "if ('prmq'.includes(n.t))")
    put(r"box\(n\.side, -7\)", "box(n.side, -2)")
    put(r"\(n\.bad \+= dt\) < 700", "(n.bad += dt) < 200")
    return page


def film(folder, target):
    source = os.path.join(folder, "out", ".graph", "test.html")
    with open(source, encoding="utf-8") as f:
        page_text = stage_only(f.read())
    page_file = os.path.join(folder, "out", ".graph", "film.html")
    with open(page_file, "w", encoding="utf-8") as f:
        f.write(page_text)
    pictures = []
    with sync_playwright() as p:
        browser = p.chromium.launch(executable_path="/usr/bin/google-chrome", args=["--no-sandbox"])
        page = browser.new_page(viewport=dict(width=WIDTH, height=HEIGHT))
        page.goto("file://" + os.path.abspath(page_file))
        page.add_style_tag(content="#app{display:block!important}#stage{width:100vw;height:100vh}#panel,#top,#bottom,.seg,#hint{display:none!important}")
        page.wait_for_timeout(1800)
        page.evaluate(CAMERA, [WIDTH, HEIGHT, LOOP, STEPS])
        page.evaluate("n => {for (let k = 0; k < n; k++) film.step()}", int(LOOP * 60))        # one round to warm up
        for _ in range(int(LOOP * FPS)):
            page.evaluate("n => {for (let k = 0; k < n; k++) film.step()}", 60 // FPS)
            pictures.append(Image.open(io.BytesIO(base64.b64decode(page.evaluate("film.shot()").split(",")[1]))).convert("RGB"))
        browser.close()
    k = round(BEST * FPS)
    pictures = pictures[k:] + pictures[:k]
    pictures[0].save(target, save_all=True, append_images=pictures[1:], duration=round(1000 / FPS), loop=0, quality=50, method=6, kmin=0, kmax=1, minimize_size=False, allow_mixed=False)
    return len(pictures), os.path.getsize(target)


if __name__ == "__main__":
    n, size = film(sys.argv[1], sys.argv[2])
    print(f"made {sys.argv[2]}: {n} pictures, {size / 1e6:.1f} MB")
