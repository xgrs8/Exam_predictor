"""The practice exams and their answers as PDF, and the check of every answer.

answers.json holds the worked answers. The format is explained in references/answers.md.
"""
import json
import os
import re
import shutil
import subprocess
import unicodedata

import checks
import exams as ex
import plain
from model import at_least_once, predict

HEAD = r"""\documentclass[%(size)s,a4paper]{article}
\usepackage[T1]{fontenc}\usepackage[utf8]{inputenc}\usepackage{textcomp}\usepackage{mathptmx}\usepackage{amsmath,amssymb,mathrsfs}
\usepackage[a4paper,left=1.9cm,right=1.9cm,top=1.7cm,bottom=1.9cm,footskip=0.9cm]{geometry}
\usepackage{fancyhdr,booktabs,array,xcolor,colortbl,microtype}
\setlength{\parindent}{0pt}\setlength{\parskip}{0pt}\pagestyle{fancy}\fancyhf{}\renewcommand{\headrulewidth}{0pt}
\fancyfoot[L]{\small\color{black!60}%(foot)s}\fancyfoot[R]{\small\color{black!60}Page \thepage}
\allowdisplaybreaks\DeclareMathSizes{12}{12}{9}{7}
\newcolumntype{L}[1]{>{\raggedright\arraybackslash}p{#1}}
\newcolumntype{R}[1]{>{\raggedleft\arraybackslash}p{#1}}
\begin{document}
"""
SIGNS = {"−": "$-$", "·": r"$\cdot$", "×": r"$\times$", "→": r"$\to$", "∞": r"$\infty$", "≤": r"$\le$", "≥": r"$\ge$", "≠": r"$\ne$", "≈": r"$\approx$",
         "±": r"$\pm$", "√": r"$\surd$", "∫": r"$\int$", "ℒ": r"$\mathscr{L}$", "°": r"$^\circ$", "Ω": r"$\Omega$", "μ": r"$\mu$", "′": "$'$", "″": "$''$",
         "“": "``", "”": "''", "‘": "`", "’": "'", "–": "--", "—": "---", "…": r"\ldots{}"}
SIGNS.update({c: f"${n}$" for c, n in {
    "∠": r"\angle", "∆": r"\Delta", "⇒": r"\Rightarrow", "⇔": r"\Leftrightarrow", "↔": r"\leftrightarrow", "←": r"\leftarrow", "⟂": r"\perp", "∛": r"\sqrt[3]{\,}", "ᵗ": "^{t}", "ˣ": "^{x}", "∑": r"\sum",
    "∏": r"\prod", "∂": r"\partial", "∇": r"\nabla", "∈": r"\in", "∉": r"\notin", "∪": r"\cup", "∩": r"\cap", "⊂": r"\subset", "⊆": r"\subseteq", "∅": r"\varnothing",
    "⊕": r"\oplus", "⊙": r"\odot", "∧": r"\wedge", "∨": r"\vee", "∥": r"\parallel", "⊥": r"\perp", "∝": r"\propto", "≡": r"\equiv", "■": r"\blacksquare", "□": r"\square",
    "✓": r"\checkmark", "‴": "'" * 3, "⅓": r"\tfrac13", "⅔": r"\tfrac23", "⅕": r"\tfrac15", "⅙": r"\tfrac16", "⅛": r"\tfrac18", "⁺": "^{+}", "₊": "_{+}", "₋": "_{-}"}.items()})
SIGNS.update({"^": r"\textasciicircum{}", "~": r"\textasciitilde{}", "\u00a0": "~", "\u2009": r"\,", "\u202f": r"\,"})
SIGNS.update({c: rf"$\{n}$" for c, n in plain.GREEK.items() if c not in SIGNS})
SIGNS.update({c: f"$^{{{n}}}$" for c, n in zip("⁰¹²³⁴⁵⁶⁷⁸⁹⁻ⁿ", "0123456789-n")} | {c: f"$_{{{n}}}$" for c, n in zip("₀₁₂₃₄₅₆₇₈₉", "0123456789")})


MARKS = {"\u0304": "bar", "\u0305": "overline", "\u0302": "hat", "\u0307": "dot", "\u0308": "ddot"}            # x̄, A̅, ŷ, ẋ typed as a letter and a mark


def words(text):
    """Ordinary text for LaTeX. Maths between $ signs stays as it is."""
    out = []
    for k, part in enumerate(re.split(r"\$", text)):
        if k % 2:
            out.append(f"${part}$")
            continue
        part = re.sub(r"([&%#_{}])", r"\\\1", part.replace("\\", r"\textbackslash "))
        for piece in re.findall(rf"[A-Za-z][{''.join(MARKS)}]|.", unicodedata.normalize("NFC", part), re.S):
            letter = unicodedata.normalize("NFD", piece)
            if piece in SIGNS or len(piece) == 1 and (ord(piece) < 0x180 or piece in "•€™†‡‰"):
                out.append(SIGNS.get(piece, piece))
            elif len(letter) == 2 and letter[1] in MARKS:
                out.append(rf"$\{MARKS[letter[1]]}{{{letter[0]}}}$")
            else:
                raise ValueError(f"the PDFs can't print the sign '{piece}' (in: {text[:60]}). Write it with other signs, or as LaTeX between $ signs")
    return "".join(out)


def run_latex(course, title, body):
    """Makes one PDF and tells about lines that are too wide."""
    folder, name = course.path("out", ".tex", ""), re.sub(r"\W+", "_", title)
    with open(os.path.join(folder, f"{name}.tex"), "w", encoding="utf-8") as f:
        f.write(body.replace(r"\mathcal{L}", r"\mathscr{L}"))
    if not shutil.which("pdflatex"):
        raise RuntimeError("pdflatex is not installed. The LaTeX file is ready in out/.tex")
    for _ in range(2):
        done = subprocess.run(["pdflatex", "-interaction=nonstopmode", "-halt-on-error", f"{name}.tex"], cwd=folder, capture_output=True, text=True,
                              errors="replace")
    if done.returncode:
        raise RuntimeError("LaTeX stopped: " + done.stdout[-1500:])
    path = course.file(f"{title}.pdf")
    shutil.copy(os.path.join(folder, f"{name}.pdf"), path)
    wide = re.findall(r"Overfull \\hbox \(([\d.]+)pt too wide\)", done.stdout)
    pages = re.search(r"\((\d+) pages?", done.stdout)
    return path, int(pages[1]), [float(w) for w in wide if float(w) > 3]


# ---------------------------------------------------------------- the questions
def what_to_do(course, item):
    """The line above the question, like 'Find the inverse Laplace transform:'"""
    q = course.Q[item["no"] - 1] if item["no"] else None
    return (q.say if q and q.say else "") or course.form_say.get(item["form"]) or course.by_name[course.unit_subject[item["unit"]]].say or "Answer the question:"


def body(course, item, wide=True):
    """The question itself. Returns (LaTeX, is it maths?)."""
    old = course.Q[item["no"] - 1] if item["kind"] == "exact" else None
    text = item.get("tex") or (old.tex if old else None)
    if text:
        return (words(text), False) if "$" in text or plain.is_sentence(text) and "\\" not in text else (text, True)
    q = item["q"]
    if plain.is_sentence(q):
        return words(q), False
    dydx = course.by_name[course.unit_subject[item["unit"]]].dydx
    q = re.sub(r" by (?:the )?[a-z ]+$", "", q)                          # the line above names the method
    try:
        return plain.question(q, dydx, *((r"\qquad", r"\quad") if wide else (r"\;", r"\;"))), True
    except plain.CannotRead:
        return words(item["q"]), False


def show(course, item):
    text, maths = body(course, item)
    return rf"$\displaystyle {text}$" if maths else text


BADGE = {"likely": r"{\setlength{\fboxsep}{4pt}\colorbox{black}{\color{white}\bfseries\small MOST LIKELY}}",
         "random": r"{\setlength{\fboxsep}{4pt}\fbox{\bfseries\small RANDOM DRAW}}"}


def exam_pdf(course):
    out = [HEAD % dict(size="12pt", foot="Practice paper, not an official exam")]
    for e in ex.load(course):
        t = course.templates[e["template"] - 1]
        if e["exam"] > 1:
            out.append(r"\newpage")
        out.append(rf"{{\Large\bfseries {words(course.name)}\hfill Practice Exam {e['exam']}}}\\[5pt]{words(t.name)}\hfill {BADGE[e['kind']]}\hfill "
                   rf"Total: {course.marks:g} marks\\[-3pt]\rule{{\textwidth}}{{0.8pt}}\\[6pt]")
        each = t.marks * t.parts
        first = f"Answer {t.answer} of the {t.questions} questions." if t.answer < t.questions else f"Answer all {t.questions} questions."
        split = "" if t.parts == 1 else ": " + " and ".join(f"{'ABCDEFGH'[k]} is {t.marks:g}" for k in range(t.parts))
        out.append(rf"\textbf{{{first} Each question is {each:g} marks{split}.}}\par")
        mark = rf"\hfill\mbox{{({t.marks:g} marks)}}"
        for k, z in enumerate(e["questions"]):
            say = words(what_to_do(course, z))
            if t.parts == 1:
                out.append(rf"\vspace{{31pt}}\textbf{{Q{k + 1})}}~~{say}{mark}\par\vspace{{8pt}}\hspace*{{1.1cm}}\parbox[t]{{15.4cm}}{{{show(course, z)}}}" + "\n")
            else:
                part = k % t.parts
                if part == 0:
                    out.append(rf"\vspace{{{14 if k else 12}pt}}\textbf{{Q{k // t.parts + 1})}}")
                out.append((r"\hspace*{0.35cm}" if part == 0 else r"\hspace*{1.17cm}") + rf"\textbf{{{'ABCDEFGH'[part]})}}~~{say}{mark}\par\vspace{{5pt}}"
                           rf"\hspace*{{1.95cm}}\parbox[t]{{14.6cm}}{{{show(course, z)}}}" + (r"\par" if part == t.parts - 1 else r"\par\vspace{8pt}") + "\n")
    out.append(r"\end{document}")
    return run_latex(course, "practice exams", "\n".join(out))


# ---------------------------------------------------------------- the answers
def load_answers(course):
    with open(course.path("answers.json"), encoding="utf-8") as f:
        return json.load(f)


def _tall(m):
    small = re.sub(r"tfrac|\^\{[^{}]*(\{[^{}]*\}[^{}]*)*\}", "", m)
    return "begin{array}" in m or "frac" in small or "int" in m or "lim" in m or "sum" in m


def typeset(text, dydx):
    """A line of an answer: LaTeX if it has a backslash, else plain maths, else words."""
    if "\\" in text:
        return text
    try:
        return plain.latex(text, dydx)
    except plain.CannotRead:
        return rf"\text{{{words(text)}}}"


def _step(step, item, dydx):
    """(words on the left, maths on the right, is it the final answer?)"""
    if isinstance(step, list):
        step = {"say": step[0], "plain": step[1]}
    say = words(step.get("say", ""))
    if "cases" in step:
        rows = []
        for where, line, result in step["cases"]:
            rows.append(typeset(where, dydx) + ":&" + typeset(line, dydx).replace(r"\frac", r"\tfrac")
                        + (r" \;\Rightarrow\; " + typeset(result, dydx).replace(r"\frac", r"\tfrac") if result else ""))
        return say or "Find the constants:", r"\begin{array}{@{}l@{\quad}l@{}}" + r"\\[1pt] ".join(rows) + r"\end{array}", False
    if "final" in step:
        name = step.get("name") or (item["a"].split(" = ")[0] if " = " in item["a"] and ",  " not in item["a"] else "")
        line = typeset(step["final"], dydx)
        return say, rf"\boxed{{\,{(typeset(name, False) if name.isalpha() or '²' in name else name) + ' = ' if name else ''}{line}\,}}", True
    if "text" in step:
        return say, r"\parbox[t]{11cm}{\raggedright " + words(step["text"]) + "}", False
    return say, step["tex"] if "tex" in step else typeset(step["plain"], dydx), False


def answer_pdf(course):
    p, answers = predict(course), load_answers(course)
    strip = lambda u: course.unit_subject[u]
    out = [HEAD % dict(size="11pt", foot="Answers to the practice exams")]
    for e in ex.load(course):
        t = course.templates[e["template"] - 1]
        if e["exam"] > 1:
            out.append(r"\newpage")
        out.append(rf"{{\Large\bfseries Answers: Practice Exam {e['exam']}}}\hfill {BADGE[e['kind']]}\hfill {words(t.name)}\\[-3pt]\rule{{\textwidth}}{{0.8pt}}\\[8pt]")
        out.append(r"{\renewcommand{\arraystretch}{1.18}\small\begin{tabular}{@{}L{1.45cm}L{4.5cm}L{1.45cm}L{4.6cm}R{1.35cm}R{1.35cm}@{}}\toprule"
                   r"\textbf{Question}&\textbf{Subject}&\textbf{Form no.}&\textbf{From the bank}&\textbf{Overall chance}&\textbf{Exact as it is}\\\midrule")
        for z in e["questions"]:
            overall = at_least_once(p.form[z["form"]], t.chances)
            exact = f"{100 * at_least_once(p.exact[z['no'] - 1], t.chances):.1f}\\%" if z["kind"] == "exact" else "--"
            bank = f"Exact, no. {z['no']}" if z["kind"] == "exact" else f"New numbers, like no. {z['no']}"
            name = z["name"] if t.parts == 1 else f"{z['name'][:-1]} {z['name'][-1]}"
            out.append(f"{name}&{words(strip(z['unit']))}&{z['form']}&{bank}&{100 * overall:.1f}\\%&{exact}\\\\")
        out.append(r"\bottomrule\end{tabular}}\vspace{3pt}")
        for z in e["questions"]:
            entry = answers[str(e["exam"])][z["name"]]
            dydx = course.by_name[strip(z["unit"])].dydx
            name = f"{z['name']})" if t.parts == 1 else f"{z['name'][:-1]}) {z['name'][-1]}"
            box = [rf"\par\vspace{{11pt}}\begin{{minipage}}{{\textwidth}}\textbf{{{name}~~{words(strip(z['unit']))}}}\\[5pt]",
                   r"\colorbox{black!7}{\parbox{\dimexpr\textwidth-2\fboxsep}{\rule{0pt}{14pt}" + show(course, z) + r"\rule[-9pt]{0pt}{9pt}}}\\[5pt]",
                   r"\setlength{\extrarowheight}{0pt}\begin{tabular}{@{}L{5.05cm}@{\hspace{0.25cm}}l@{}}"]
            for step in entry["steps"]:
                say, m, final = _step(step, z, dydx)
                tall, table = _tall(m), "begin{array}" in m
                up = "21pt" if tall and final else "17.5pt" if tall or final else "13pt"
                low = "14pt" if table else "10.5pt" if tall else "6pt"
                if m.startswith(r"\parbox"):
                    right = m
                elif table:
                    n = m.count("&")
                    right = rf"\raisebox{{-{0 if n < 2 else 7 * (n - 1) - 1}pt}}{{$\displaystyle {m}$}}"
                else:
                    right = rf"$\displaystyle {m}$"
                box.append(rf"\rule{{0pt}}{{{up}}}{{\color{{black!75}}{say}}}&{right}\rule[-{low}]{{0pt}}{{{low}}}\\")
            box.append(r"\end{tabular}\end{minipage}")
            out.append("\n".join(box))
    out.append(r"\end{document}")
    return run_latex(course, "practice exam answers", "\n".join(out))


# ---------------------------------------------------------------- checking the answers
def check_answers(course):
    """Every answer is there, every readable line is true, and the last line is the answer of the question. Returns (counts, problems)."""
    sp, bad, n = checks.sp, [], dict(questions=0, lines=0, own=0, by_hand=0)
    answers = load_answers(course)
    for e in ex.load(course):
        for z in e["questions"]:
            where = f"exam {e['exam']} {z['name']}"
            n["questions"] += 1
            entry = answers.get(str(e["exam"]), {}).get(z["name"])
            if not entry:
                bad.append(f"{where}: no answer yet")
                continue
            put = {}
            for name, text in entry.get("put", {}).items():
                f = plain.value(text)
                put[sp.Symbol(name)] = f
                if name == "y":
                    v = checks.t if checks.t in f.free_symbols else checks.x
                    put[checks.y1], put[checks.y2] = f.diff(v), f.diff(v, 2)
            read = lambda text: _twice(plain.value(text), put)
            finals = []
            for step in entry["steps"]:
                step = {"say": step[0], "plain": step[1]} if isinstance(step, list) else step
                lines = [step["plain"]] if "plain" in step else [x for case in step.get("cases", []) for x in case[1:] if x]
                for line in lines:
                    if "\\" in line or " = " not in line:
                        n["by_hand"] += 1
                        continue
                    try:
                        sides = [read(s) for s in line.split(" = ")]
                    except plain.CannotRead:
                        n["by_hand"] += 1
                        continue
                    n["lines"] += 1
                    if not all(checks.zero(a - b) for a, b in zip(sides, sides[1:])):
                        bad.append(f"{where}: this line is not true: {line}")
                own = step.get("check", [])
                for line in [own] if isinstance(own, str) else own:
                    n["own"] += 1
                    try:
                        ok = checks.run(line)
                    except Exception as error:                            # noqa: BLE001 - a check that can't run is a problem too
                        ok, line = False, f"{line}   ({type(error).__name__}: {error})"
                    if not ok:
                        bad.append(f"{where}: this check is not true: {line}")
                if "tex" in step and not own:
                    n["by_hand"] += 1
                if "final" in step:
                    finals.append(step)
            if not finals:
                if z["form"] not in course.fixed_forms:
                    bad.append(f"{where}: no 'final' line")
                continue
            for part in z["a"].split(",  "):
                left, right = part.split(" = ") if " = " in part else ("", part)
                match = next((s for s in finals if s.get("name") == left), finals[-1])
                if "\\" in match["final"]:
                    continue
                try:
                    if not checks.zero(plain.value(right) - plain.value(match["final"])):
                        bad.append(f"{where}: the final line is not the answer of the question: {match['final']}")
                except plain.CannotRead:
                    if match["final"].strip() != right.strip():
                        n["by_hand"] += 1
            verdict = checks.auto(z["q"], z["a"])
            old = course.Q[z["no"] - 1] if z["kind"] == "exact" else None
            if verdict is False and not (old and old.check):
                bad.append(f"{where}: the answer does not solve the question")
    return n, bad


def _twice(expression, put):
    for _ in range(2):
        expression = expression.subs(put, simultaneous=True)
    return expression
