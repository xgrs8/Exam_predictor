"""Opens the 3D graph in a real browser and checks it: every point opens, every shown formula is true, nothing sticks out."""
import os
import re
from html.parser import HTMLParser


class Maths(HTMLParser):
    """MathML to something that Python can work out."""

    def __init__(self):
        super().__init__()
        self.stack = [["", []]]

    def handle_starttag(self, tag, attrs):
        self.stack.append([tag, []])

    def handle_data(self, data):
        self.stack[-1][1].append(data)

    def handle_endtag(self, tag):
        tag, k = self.stack.pop()
        text = "".join(k)
        if tag == "mfrac":
            text = f"(({k[0]})/({k[1]}))"
        if tag == "msup":
            text = f"(({k[0]})**({k[1]}))"
        if tag == "mn" and text.endswith("%"):
            text = f"({text[:-1]}/100)"
        if tag == "mo":
            text = {"×": "*", "−": "-"}.get(text, text)
        self.stack[-1][1].append(text)


def values(mathml):
    p = Maths()
    p.feed(mathml)
    sides = [s for s in "".join(p.stack[0][1]).split("=") if not re.search("[A-Za-z]", s)]
    return [eval(re.sub(r"\)\s*\(", ")*(", s)) for s in sides if s.strip()]


LOOK = """t => {T_.swap(t); const o = [], P = document.getElementById('panel'), I = document.getElementById('info');
 for (const n of T_.get().nodes) {T_.choose(n.i); const x = I.textContent;
  const wide = [...I.querySelectorAll('*')].filter(e => !e.closest('math') && e.getBoundingClientRect().right > P.getBoundingClientRect().left + P.clientWidth - 8).length;
  o.push({i: n.i, bad: /NaN|undefined|null|Infinity|\\[object/.test(x + I.innerHTML), empty: x.length < 30, wide, side: P.scrollWidth > P.clientWidth, eq: [...I.querySelectorAll('.eq math')].map(m => m.innerHTML)})}
 T_.choose(null); return o}"""


def check(course, picture=None):
    """Returns (number of formulas checked, problems). Needs playwright and a Chrome or Chromium."""
    from playwright.sync_api import sync_playwright
    bad, n = [], 0
    with sync_playwright() as p:
        browser = None
        for options in (dict(executable_path="/usr/bin/google-chrome"), dict(channel="chrome"), {}):
            try:
                browser = p.chromium.launch(args=["--no-sandbox"], **options)
                break
            except Exception:                                                # noqa: BLE001 - try the next browser
                continue
        if browser is None:
            raise RuntimeError("no browser found")
        for w, h in ((1440, 860), (390, 844)):
            page, errors = browser.new_page(viewport=dict(width=w, height=h)), []
            page.on("pageerror", lambda e: errors.append(str(e)[:300]))
            page.goto("file://" + os.path.abspath(course.path("out", ".graph", "test.html")))
            page.wait_for_timeout(1200)
            if errors:
                bad.append(f"the page has an error: {errors[0]}")
                break
            if picture and w == 1440:
                page.screenshot(path=picture)
            page.evaluate("T_.still()")
            for t in range(1, len(course.templates) + 1):
                for x in page.evaluate(LOOK, t):
                    if x["bad"] or x["empty"]:
                        bad.append(f"{w} px, template {t}, point {x['i']}: something is missing")
                    if x["wide"] or x["side"]:
                        bad.append(f"{w} px, template {t}, point {x['i']}: something sticks out of the panel")
                    if w == 1440:
                        for m in x["eq"]:
                            v = values(m)
                            if len(v) > 1:
                                n += 1
                                if abs(v[0] - v[-1]) > 0.0016:
                                    bad.append(f"template {t}, point {x['i']}: the shown formula is not true ({v[0]:.4f} and {v[-1]:.4f})")
            if errors:
                bad.append(f"{w} px: {errors[0]}")
        browser.close()
    return n, bad
