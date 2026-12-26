"""The 3D graph: every number, formula and question on the way from the lectures to the most likely exam, in one HTML file.

The page itself is assets/graph.html. This script only works out the points, the lines and the texts of the course.
"""
import html
import json
import math
import os
import re
import xml.etree.ElementTree as ET

import exams as ex
import plain
from model import predict

HERE = os.path.dirname(os.path.abspath(__file__))
STEP = 7                                             # color number of subjects that are only steps
MOST_GROUPS = 6


# ================================================================ maths for the page
def mathml(latex):
    """LaTeX to MathML, cleaned so that brackets are as tall as what is inside and long lines may break after a comma."""
    from latex2mathml.converter import convert
    s = convert(latex)
    s = re.sub(r' xmlns="[^"]*"| display="inline"| stretchy="(true|false)"', "", s)
    s = re.sub(r'<mi mathvariant="(script|normal)">L</mi>|<mi>\\mathcal\{L\}</mi>|<mi>ℒ</mi>', "<mi>ℒ</mi>", s)
    s = re.sub(r"&(#x[0-9A-F]+);", lambda m: c if (c := html.unescape(m[0])) not in "<>&" else m[0], s)
    s = re.sub(r' fence="true" form="(prefix|postfix)"', "", s)
    while True:
        shorter = re.sub(r"<mrow>(<(m[ino]|mtext)>[^<]*</\2>)</mrow>", r"\1", s)
        if shorter == s:
            break
        s = shorter
    return _fit(s.replace('<mspace width="0.278em" />', '<mspace width=".28em"/>'))


OPEN = {"(": ")", "{": "}", "[": "]"}


def _group(e):
    """Every pair of brackets gets its own group."""
    for c in e:
        _group(c)
    if e.tag not in ("mrow", "math"):
        return
    k, i = list(e), 0
    while i < len(k):
        if k[i].tag == "mo" and k[i].text in OPEN:
            a, b, n = k[i].text, OPEN[k[i].text], 0
            for j in range(i, len(k)):
                t = k[j] if k[j].tag == "mo" else k[j][0] if k[j].tag in ("msup", "msub", "msubsup") and k[j][0].tag == "mo" else None
                if t is not None and t.text == a:
                    n += 1
                if t is not None and t.text == b:
                    n -= 1
                    if n == 0:
                        r = ET.Element("mrow")
                        r.extend(k[i:j] if t is not k[j] else k[i:j + 1])
                        if t is not k[j]:
                            x = k[j]
                            r.append(t)
                            x.remove(t)
                            x.insert(0, r)
                            k[i:j + 1] = [x]
                        elif len(r) < len(k):
                            k[i:j + 1] = [r]
                        break
        i += 1
    for c in list(e):
        e.remove(c)
    e.extend(k)


def _fit(s):
    r = ET.fromstring(s)
    _group(r)
    t = ET.tostring(r, encoding="unicode").replace(" />", "/>")
    top = t[len("<math><mrow>"):-len("</mrow></math>")] if t.startswith("<math><mrow>") else ""
    cut, parts, begin = re.compile(r"<mo>,</mo><mspace [^>]*/>$"), [], 0
    if "<mo>,</mo><mspace " in top:                  # a long line may break after a comma
        level = 0
        for z in re.finditer(r"<(/?)(\w+)[^>]*?(/?)>", top):
            level += -1 if z[1] else 0 if z[3] else 1
            if level == 0 and z[0].startswith("<mspace") and cut.search(top[:z.end()]):
                parts.append(top[begin:z.start()])
                begin = z.end()
    if parts:
        t = " ".join(f"<math><mrow>{x}</mrow></math>" for x in parts + [top[begin:]])
    if t.startswith("<math><mrow><mi>ℒ</mi>") and "<mo>=</mo>" in t:         # a proof may break before the =
        i = t.index("<mo>=</mo>")
        if t[:i].count("<mrow>") - t[:i].count("</mrow>") == 1:
            t = t[:i] + '</mrow></math> <math><mrow><mo form="infix">=</mo>' + t[i + 10:]
    names = r"(<mi>(?:sin|cos|tan|sec|sinh|cosh|ln|log)</mi>|<msup><mi>(?:sin|cos)</mi><mn>2</mn></msup>)(?=<m(?:i|n|sqrt|frac)>)"
    return re.sub(names, r'\1<mspace width=".17em"/>', t)


def show(course, q, tex=None):
    """A question for the page: MathML, or words with maths between $ signs."""
    try:
        if tex is None:
            if plain.is_sentence(q):
                return html.escape(q)
            tex = plain.question(q)
        elif "$" in tex:
            return "".join(mathml(p) if k % 2 else html.escape(p) for k, p in enumerate(tex.split("$")))
        return mathml(tex.replace(r"\mathscr", r"\mathcal"))
    except Exception:                                                        # noqa: BLE001 - whatever it can't typeset stays as typed text
        return html.escape(q)


# ================================================================ texts
def many(n, one, more=None):
    return f"{n} {one if n == 1 else more or one + 's'}"


def old_exams(course):
    """'7 mids', '2 finals and 3 mids'"""
    n = {k: sum(e.kind == k for e in course.exams) for k in ("final", "mid", "quiz")}
    return n, " and ".join(many(n[k], k) for k in ("final", "mid") if n[k]) or "no old exams"


def template_text(course, t):
    leave = f"{t.questions} questions, leave {t.questions - t.answer}, answer {t.answer}" if t.answer < t.questions else f"{t.questions} questions, answer all"
    parts = {1: "", 2: " with A and B", 3: " with A, B and C"}.get(t.parts, f" with {t.parts} parts")
    each = f"Each {'question' if t.parts == 1 else 'part'} is {many(t.marks, 'mark')}"
    where = f", so there are {t.places} parts" if t.parts > 1 else ""
    return f"{t.name + ': ' if len(course.templates) > 1 else ''}{leave.replace(' questions', ' questions' + parts, 1)}. {each}{where}. {course.marks:g} marks in total."


def texts(course, p, strength, checked):
    n, full = old_exams(course)
    asked = sum(sum(e in course.full for e in q.came) for q in course.Q)
    quiz = sum(len(q.came) for q in course.Q) - asked
    solved, homework = (sum(q.kind == k for q in course.Q) for k in ("solved", "homework"))
    own = p.known + p.repeated + p.new
    groups, steps = course.blocks()
    share = ex.places(course, course.templates[0], p)[1]
    split = next((course.unit_subject[u] for u in p.unit if course.unit_subject[u] != u), None)
    w = course.words
    plan = []
    for t in course.templates:
        rows = ex.places(course, t, p)[0]
        numbers = [str(k) for name, _, k in rows if name != "Open place"]
        text = ", ".join(numbers[:-1]) + " and " + numbers[-1] if len(numbers) > 1 else numbers[0]
        plan.append(f"In {t.places} {'questions' if t.parts == 1 else 'parts'} that is {text}" + (", and 1 place stays open." if any(r[0] == "Open place" for r in rows) else "."))
    lw, hw, start = course.settings["lecture_weight"], course.settings["homework_weight"], course.settings["form_start"]
    say = {
        "pages": f"{course.pages} pages of the lectures teach one of these subjects. Title pages and general introductions are not counted.",
        "lecq": f"The lectures have {many(course.lecture_total, 'question')}: {solved} solved and {homework} homework.",
        "mids": f"The {full} asked {many(asked, 'question')} directly. " + ("They show what the exams like to ask, but they don’t decide the shape of the final."
                                                                          if not n["final"] else "The finals also show the shape of the exam."),
        "quiz": f"The {many(n['quiz'], 'quiz', 'quizzes')} asked {quiz} more question{'s' if quiz != 1 else ''}.",
        "home": f"One homework question counts like {hw} solved examples, because exams copy homework more often.",
        "S": "How much of the lectures belongs to this subject: its part of the pages and its part of the questions, averaged.",
        "L": f"The chance that at least one of {course.base} exam questions is from this subject, if only the lectures decide.",
        "k": f"In how many of the {full} the subject was its own question. A subject that was only a step inside another question doesn’t count.",
        "P": f"The chance that the subject comes in the final. The lectures count like {lw} more exams. If no old exam could ask the subject yet, P = L.",
        "C": "How often a question of this subject was exactly a lecture question. The +1 and +2 keep it away from 0% and 100% while there is little data."
             + (f" All {w['fixed']} share one copy rate." if course.fixed_units else ""),
        "split": f"{split} has {w['numbers']} and {w['fixed']}. This number gives the {w['fixed']} their part of its chance.",
        "w": f"The part of the subject’s chance that one question gets. Homework has w = {hw}, a solved example has w = 1.",
        "E": "The chance that a lecture question comes word for word.",
        "Z": "A question that was only in an exam can come again too. " + (f"None of these {own} did so far" if not p.repeated else f"{p.repeated} of these {own} did so far")
             + f", so Z is {p.repeated + 1}/{own + 3}. n is how many of them the subject has.",
        "K": f"{own} exam questions were not copies. {p.known} of them had a form we already knew. So a changed question usually has a known form.",
        "F": f"The part of the subject that one form gets. k = how often the form came, T = how often the subject came, n = its number of forms. The {start} gives every form a small start.",
        "D": "The chance that a form comes with new numbers.",
        "O": "The chance that a form comes in any way: exactly like one of its questions, or with new numbers.",
        "T2": "",
        "R1": "The lectures decide the places: " + ", ".join(f"{g.short} {100 * share[g.name]:.0f}%" for g in groups) + ". " + " ".join(plan),
        "R2": "A question with full marks has to be a full question. A small part can be short. One-line questions are never used.",
        "R3": "The same form never comes twice in one exam. A subject can come twice, but it counts much less the second time."
              + (" The most likely exams don’t share an exact question." if len(course.templates) > 1 else ""),
        "R4": "Copy rate 50% or more: the exam takes the exact question with the top Exact chance. Under 50%: it keeps the form with the top Overall chance and changes the numbers.",
        "R5": " and ".join(s.name for g in steps for s in g.subjects) + (" are steps" if sum(len(g.subjects) for g in steps) > 1 else " is a step")
              + " inside other questions. Alone they get no place in the final.",
        "R6": "The new numbers are made backwards from a clean answer." + (f" {checked:,} made questions were checked by computer, and none was wrong." if checked else "")}
    label = {"S": f"S = ½ (pages/{course.pages} + questions/{course.lecture_total})", "L": f"L = 1 − (1 − S)^({course.base})", "k": f"k of {full}" if " and " not in full else "k of the old exams",
             "P": f"P = (k + {lw}L) / (exams + {lw})", "C": "C = (copied + 1) / (asked + 2)", "split": f"part of the {w['fixed']}", "w": "s = w / all w",
             "E": "Exact = P × C × s", "Z": "Exact = P (1 − C) Z / n", "K": f"K = {p.known + 1}/{own + 3}", "F": f"F = (k + {start}/n) / (T + {start})",
             "D": "Changed = P (1 − C) K F", "O": "Overall = Exact + Changed"}
    label["L"] = label["L"].replace(f"^({course.base})", "".join("⁰¹²³⁴⁵⁶⁷⁸⁹"[int(d)] for d in str(course.base)))
    if len(course.full) == n["mid"]:                                        # all old exams are of one kind: the formula can show their number
        label["P"] = f"P = (k + {lw}L) / ({len(course.full)} + {lw})" if course.full else "P = L"
    stages = [["Data", f"{course.pages} lecture pages, {course.lecture_total} lecture questions, {full}" + (f", {many(n['quiz'], 'quiz', 'quizzes')}" if n["quiz"] else "") + " and the exam template."],
              ["Subject chance", "What the lectures teach and what the old exams asked become one chance, P."],
              ["Subjects", f"{many(len(course.subjects), 'subject')}. A bigger ball has a bigger chance."],
              ["Questions", f"{many(len(course.Q), 'question')}. Each one gets its chance to come word for word."],
              ["Forms", f"{many(len(course.form_name), 'form')}. Each one adds the chance of new numbers."],
              ["Places and rules", "Every place in the exam takes the subject with the top chance."]]
    trust = "It is the most likely exam, not a promise."
    if strength and strength.get("questions"):
        k = 2 * len(course.templates)
        trust += (f" In a test with each old exam hidden once, {k} predicted exams together had the right form for {100 * strength['ours']['form']:.0f}% of its questions "
                  f"and the exact question for {100 * strength['ours']['exact']:.0f}%. One exam alone had less.")
    return say, label, stages, trust, full


# ================================================================ points and lines
def r3(v):
    return round(v, 3)


def r6(v):
    return round(v, 6)


def network(course, strength=None, checked=0):
    p, Q, saved = predict(course), course.Q, ex.load(course)
    groups, steps = course.blocks()
    if len(groups) > MOST_GROUPS:
        raise ValueError(f"the graph has colors for {MOST_GROUPS} main groups. Join small groups in course.json")
    number = {g.name: k + 1 for k, g in enumerate(groups)} | {g.name: STEP for g in steps}
    block = {s.name: number[s.group.name] for s in course.subjects}
    n, full = old_exams(course)
    say, label, stages, trust, full = texts(course, p, strength, checked)
    nodes, links = [], []

    def node(i, t, b, name, x, r, a, **more):
        nodes.append(dict(i=i, t=t, b=b, n=name, x=round(x, 2), y=r3(r * math.cos(a)), z=r3(r * math.sin(a)), **more))

    def link(a, b, lost=0):
        links.append([a, b, lost] if lost else [a, b])

    # the ring: one slice for each subject
    pad, step = 1.7, 2 * math.pi / (len(Q) + 1.7 * len(course.subjects))
    at, middle, now = {}, {}, math.radians(183)
    for s in course.subjects:
        now -= pad / 2 * step
        begin = now
        for q in sorted((q for q in Q if q.subject == s.name), key=lambda q: (q.form, q.i)):
            at[q.i] = now - step / 2
            now -= step
        middle[s.name] = (begin + now) / 2
        now -= pad / 2 * step
    # 1. data and formulas
    split = next((course.unit_subject[u] for u in p.unit if course.unit_subject[u] != u), None)
    only_exam = any(not q.lecture for q in Q)
    data = [("pages", f"{course.pages} lecture pages"), ("lecq", f"{course.lecture_total} lecture questions"), ("mids", full), ("quiz", many(n["quiz"], "quiz", "quizzes")),
            ("home", f"Homework counts {course.settings['homework_weight']}"), ("tmpl", "The exam template")]
    for k, (i, name) in enumerate(data):
        if (i != "quiz" or n["quiz"]) and (i != "mids" or course.full):
            node(i, "data", 0, name, -16, 3.4, math.radians(60 * k + 10))
    formulas = [("S", "Lecture share", -13.2, 2.5, 0), ("k", "Asked directly", -12.6, -2.2, 0.6), ("L", "Lecture estimate", -11.0, 4.1, 0.4), ("P", "Subject chance", -9.0, 1.2, 1),
                ("C", "Copy rate", -9.6, -4.3, 0), ("split", f"Split of {split}", -10.4, -0.9, -1.5), ("w", "Share in the subject", -3.6, 3.0, 0), ("E", "Exact", -0.9, 0.9, 0.6),
                ("Z", "Same exam question again", -0.6, -4.6, 0), ("K", "Known form", 2.2, 4.4, -0.5), ("F", "Form share", 2.4, -2.2, 0.5), ("D", "Changed", 4.3, 2.2, 0.4),
                ("O", "Overall", 6.0, -0.7, 0.8)]
    for i, name, x, y, z in formulas:
        if (i != "split" or split) and (i != "Z" or only_exam):
            node(i, "f", 0, name, x, math.hypot(y, z), math.atan2(z, y))
    here = {z["i"] for z in nodes}
    sid = {s.name: f"s{k}" for k, s in enumerate(course.subjects)}
    for a, b in (("pages", "S"), ("lecq", "S"), ("S", "L"), ("tmpl", "L"), ("mids", "k"), ("k", "P"), ("L", "P"), ("mids", "C"), ("quiz", "C"), ("mids", "split"), ("home", "w"),
                 ("lecq", "w"), ("w", "E"), ("mids", "Z"), ("quiz", "Z"), ("mids", "K"), ("quiz", "K"), ("mids", "F"), ("quiz", "F"), ("K", "D"), ("F", "D"), ("D", "O"), ("E", "O")):
        if a in here and b in here:
            link(a, b)
    if split:
        link("split", sid[split])
    # 2. subjects
    for s in course.subjects:
        v, units = p.subject[s.name], [u for u in p.unit.values() if u.subject == s.name]
        both = len(units) > 1
        listed = []
        for u in units:
            d = dict(n=u.name, P=r6(u.P), C=r6(u.C), as_=u.asked, co=u.copied, W=u.W, F=len(u.forms), T=u.T)
            if both:
                total = sum(p.times[q.i] for q in p.rows if q.subject == s.name) + 2
                proofs = sum(p.times[q.i] for q in p.rows if q.subject == s.name and q.unit in course.fixed_units) + 1
                d.update(sp=[proofs if u.name in course.fixed_units else total - proofs, total], **({"fixed": 1} if u.name in course.fixed_units else {}))
            listed.append(d)
        node(sid[s.name], "s", block[s.name], s.name, -5.5, 6.2, middle[s.name], v=r6(v.P), pg=s.pages, lq=s.lecture_questions, S=r6(v.S), L=r6(v.L), k=v.k, nx=v.n,
             un=int(v.n == 0), u=listed)
        link("P", sid[s.name])
        link("C", sid[s.name])
    # 3. questions
    name_of = {e.name: e.label for e in course.exams}
    for q in Q:
        w = p.weight.get(q.i, 0)
        node(f"q{q.no}", "q", block[q.subject], q.q, 1.2 if q.homework else 0.4 if q.lecture else 2.1, 10.2, at[q.i], v=r6(p.exact[q.i]), w=w, un=q.unit,
             src=q.source if q.lecture else "", came=[name_of[e] for e in q.came], m=show(course, q.q, q.tex), no=q.no, **({"hw": 1} if q.homework else {}),
             **({} if q.lecture else {"nx": p.unit[q.unit].only_exam}))
        link(sid[q.subject], f"q{q.no}")
        link("E" if q.lecture else "Z", f"q{q.no}")
        link(f"q{q.no}", f"m{q.form}")
    # 4. forms
    angle = {f: sum(at[q.i] for q in qs) / len(qs) for f, qs in course.of_form.items()}
    for k, f in enumerate(sorted(course.of_form, key=angle.get)):
        qs, parts = course.of_form[f], []
        for d in p.parts[f]:
            u = p.unit[d.unit]
            parts.append(dict(un=d.unit, P=r6(u.P), C=r6(u.C), kf=d.came, T=u.T, nf=len(u.forms), F=r6(d.F), D=r6(d.D)))
        best = max(qs, key=lambda q: (q.lecture, p.exact[q.i], len(q.came)))
        node(f"m{f}", "m", block[qs[0].subject], course.form_name[f], 6.6 + (0.62 if k % 2 else -0.3), 7.9, angle[f], v=r6(p.form[f]), X=r6(p.form_exact[f]), parts=parts, ex=best.no)
        link("O", f"m{f}")
    # 5. rules
    step_subjects = [s.name for g in steps for s in g.subjects]
    rules = [("R1", "Places from the lectures", 8.6, 2.6, 350), ("R2", "Size fits the marks", 9.0, 2.3, 150), ("R3", "No repeats", 9.6, 0.9, 250), ("R4", "Exact or new numbers", 12.4, 1.8, 20),
             ("R5", "Never alone", 9.0, 6.4, math.degrees(middle[step_subjects[0]]) - 12 if step_subjects else 0), ("R6", "Recipes for new numbers", 12.6, 2.0, 195)]
    for i, name, x, r, a in rules:
        if i != "R5" or step_subjects:
            node(i, "r", 0, name, x, r, math.radians(a))
    for a, b in [("S", "R1"), ("tmpl", "R1"), ("tmpl", "R2"), ("C", "R4")] + [(sid[s], "R5") for s in step_subjects]:
        link(a, b)
    nodes.append(dict(i="final", t="z", b=0, n="Most likely final exam", x=20, y=0, z=0))
    # 6. the most likely exam of every template
    own, tpl = [], []
    for t in course.templates:
        exam = next(e for e in saved if e["template"] == t.no and e["kind"] == "likely")
        keep = len(nodes), len(links)
        ring = 4.9 + 0.25 * max(0, t.places - 6)
        _exam_part(course, p, t, exam, node, link, sid, block, middle, angle, at, ring)
        own.append(dict(nodes=nodes[keep[0]:], links=links[keep[1]:]))
        del nodes[keep[0]:], links[keep[1]:]
        what = many(t.places, "question" if t.parts == 1 else "part")
        tpl.append(dict(name=t.name, text=template_text(course, t), places=t.places, parts=t.parts, marks=many(t.marks, "mark"), chances=t.chances, ring=round(min(ring, 8.5), 2),
                        size=0.86 if t.places <= 7 else 0.74 if t.places <= 13 else 0.6, what=what, won=f"The {what} that won."))
        if t.chances != 1:
            twice = ("twice", "twice") if t.chances == 2 else (f"{t.chances:g} times", f"{t.chances:g} times")
            say["T2"] = f"This template has {twice[0]} as many places. So every chance is taken {twice[1]}."
    label["T2"] = "x₂ = 1 − (1 − x)²" if any(t.chances == 2 for t in course.templates) else "x₂ = 1 − (1 − x)ᵐ"
    # 7. the points that explain the formulas with real numbers
    likely = [z for e in saved if e["kind"] == "likely" for z in e["questions"]]
    top = max((s for s in course.subjects if not s.step and s.lecture_questions), key=lambda s: p.subject[s.name].P)
    first = [z for z in saved[0]["questions"]]
    form = max([z["form"] for z in first if z["kind"] == "new"] or [z["form"] for z in likely], key=lambda f: p.form[f])
    exact = [Q[z["no"] - 1] for z in first if z["kind"] == "exact"] or [q for q in Q if q.lecture]
    asked = max(exact, key=lambda q: (q.homework, p.exact[q.i]))
    again = [q for q in Q if not q.lecture]
    example = dict(s=sid[top.name], m=f"m{form}", q=f"q{asked.no}")
    if again:
        example["z"] = f"q{max(again, key=lambda q: (q.form == form, q.subject == top.name, -q.i)).no}"
    if split:
        example["split"] = sid[split]
    own_total = p.known + p.repeated + p.new + 3
    info = dict(course=course.name, pages=course.pages, lecq=course.lecture_total, base=course.base, w=course.settings["lecture_weight"], hw=course.settings["homework_weight"],
                start=course.settings["form_start"], groups=[g.name for g in groups], steps_=int(bool(steps)), full="old exams" if n["final"] and n["mid"] else full.split(" ", 1)[-1],
                known=[p.known + 1, own_total], label=label, say=say, steps=stages, tpl=tpl, trust=trust, ex=example)
    return dict(info=info, f=_formulas(course, p, own_total, split), nodes=nodes, links=links, t=own, K=p.K, Z=p.Z)


def _formulas(course, p, own_total, split):
    lw, start, base = course.settings["lecture_weight"], course.settings["form_start"], course.base
    n = str(len(course.full)) if len(set(p.subject[s].n for s in p.subject) - {0}) == 1 else r"\text{exams}"
    chances = next((t.chances for t in course.templates if t.chances != 1), 2)
    word = course.words["fixed"]
    f = dict(S=rf"S = \frac{{1}}{{2}}\left(\frac{{\text{{pages}}}}{{{course.pages}}} + \frac{{\text{{questions}}}}{{{course.lecture_total}}}\right)", L=rf"L = 1 - (1 - S)^{{{base}}}",
             k=r"k = \text{old exams that asked it}", P=rf"P = \frac{{k + {lw}L}}{{{n} + {lw}}}" if course.full else "P = L", C=r"C = \frac{\text{copied} + 1}{\text{asked} + 2}",
             w=r"s = \frac{w}{\text{all } w \text{ of the subject}}", E=r"\text{Exact} = P \times C \times s", Z=r"\text{Exact} = P \times (1 - C) \times \frac{Z}{n}",
             K=rf"K = \frac{{{p.known} + 1}}{{{own_total - 3} + 3}}", F=rf"F = \frac{{k + {start}/n}}{{T + {start}}}", D=r"\text{Changed} = P \times (1 - C) \times K \times F",
             O=r"\text{Overall} = \text{Exact} + \text{Changed}", T2=rf"x_2 = 1 - (1 - x)^{{{chances:g}}}")
    if split:
        rows = [q for q in p.rows if q.subject == split]
        total, proofs = sum(p.times[q.i] for q in rows), sum(p.times[q.i] for q in rows if q.unit in course.fixed_units)
        f["split"] = rf"\text{{{word}}} = \frac{{\text{{{word} asked}} + 1}}{{\text{{asked}} + 2}} = \frac{{{proofs} + 1}}{{{total} + 2}}"
    return {k: mathml(v) for k, v in f.items()}


def _exam_part(course, p, t, exam, node, link, sid, block, middle, angle, at, ring):
    """The places and the questions of one exam, with the subjects that wanted each place."""
    trace = _picks(course, exam)
    plan = ex.places(course, t, p)[0]
    ids = {}
    for k, (name, groups, n) in enumerate(plan):
        mine = [o for o in trace if o["place"] == name]
        if name == "Open place":
            a, b = (_middle_of(g, middle) for g in (groups + groups)[:2])
            turn = math.atan2(math.sin(a) + math.sin(b), math.cos(a) + math.cos(b))
        else:
            turn = _middle_of(groups[0], middle)
        ids[name] = f"p{k}"
        title = f"{name} place{'s' if n > 1 else ''}" if name != "Open place" else name
        node(f"p{k}", "p", 0 if name == "Open place" else block[groups[0].subjects[0].name], title, 11, 4.6, turn, c=n,
             picks=[dict(no=o["no"], s=sid[o["subject"]], un=o["unit"], cand=o["cand"]) for o in mine])
        won = {o["subject"] for o in mine}
        for s in dict.fromkeys([s.name for g in groups for s in g.subjects] + [o["subject"] for o in mine]):
            link(sid[s], f"p{k}", 0 if s in won else 1)
        for r in ("R1", "R2", "R3"):
            link(r, f"p{k}")
    turns = _apart([at[o["exact"]] if o["exact"] is not None else angle[o["form"]] for o in trace], 2 * math.pi / len(trace))
    for o, a in zip(trace, turns):
        z = o["item"]
        old = course.Q[z["no"] - 1] if z["kind"] == "exact" else None
        more = dict(q=f"q{old.no}", tie=max(1, z.get("ties", 1)), **({"taken": o["taken"]} if o["taken"] else {}), f=f"m{z['form']}") if old else dict(
            f=f"m{z['form']}", like=z["no"], **({"next": o["next"]} if o["next"] else {}))
        node(f"e{o['no']}", "e", block[o["subject"]], z["q"], 15.4, min(ring, 8.5), a, no=o["no"], un=o["unit"], sb=sid[o["subject"]], p=ids[o["place"]], kind=z["kind"],
             m=show(course, z["q"], old.tex if old else z.get("tex")), c=r6(p.unit[o["unit"]].C), cand=o["cand"][:4], **more)
        link(ids[o["place"]], f"e{o['no']}")
        link("R4", f"e{o['no']}")
        link(f"q{old.no}" if old else f"m{z['form']}", f"e{o['no']}")
        link(f"e{o['no']}", "final")
        if not old:
            link("R6", f"e{o['no']}")
    if t.chances != 1:
        node("T2", "f", 0, "A and B: two chances" if t.chances == t.parts == 2 else f"{t.chances:g} chances", 8.0, 0.9, math.radians(330))
        for a, b in [("O", "T2"), ("P", "T2"), ("tmpl", "T2")] + [("T2", i) for i in ids.values()]:
            link(a, b)


def _middle_of(group, middle):
    a = [middle[s.name] for s in group.subjects]
    return sum(a) / len(a)


def _picks(course, exam):
    """The questions of an exam in the order in which they were chosen, with everybody who wanted the place."""
    where = {s.name: f"s{k}" for k, s in enumerate(course.subjects)}
    out = []
    for no, z in sorted(enumerate(exam["questions"], 1), key=lambda v: v[1]["turn"]):
        after = [f"m{z['after'][1]}", r6(z["after"][0])] if z["after"] else None
        out.append(dict(no=no, place=z["place"], unit=z["unit"], subject=course.unit_subject[z["unit"]], form=z["form"], item=z, exact=z["no"] - 1 if z["kind"] == "exact" else None,
                        taken=z["better"], next=after, cand=[[where[course.unit_subject[u]], u, r6(v), times] for u, v, times in z["options"]]))
    return out


def _apart(angles, gap):
    """Keeps the points of the small ring apart."""
    order = sorted(range(len(angles)), key=lambda i: angles[i])
    v = [angles[i] for i in order]
    for _ in range(4000):
        for k in range(len(v)):
            n = (k + 1) % len(v)
            d = v[n] + (2 * math.pi if n == 0 else 0) - v[k]
            if d < gap:
                v[k] -= (gap - d) / 2
                v[n] += (gap - d) / 2
    out = [0] * len(angles)
    for k, i in enumerate(order):
        out[i] = v[k]
    return out


# ================================================================ the file
HOOK = """window.T_={get:()=>({nodes,links,N,W,H,T,cam,goal,spin,roll,sel,mode,touched,tall,long,base}),D,draw,load,aim,fit,choose,stage,swap,qa,qm,unit,labels,panel,setSpin,used,show,
 still:()=>{frozen=true},pose:(r,z=1)=>{roll=r;cam.q=goal.q=unit(qm(home,qa(1,0,0,r)));cam.z=goal.z=z;cam.x=cam.y=goal.x=goal.y=0;fresh=true},settle:(t=0,n=70)=>{for(const o of[nodes,links])for(const m of o)m.h=m.h1;for(let i=0;i<n;i++)draw(clock+33)},set:(k,v)=>{if(k==='sel')sel=v;if(k==='mode')mode=v;if(k==='hov')hov=v;if(k==='roll')roll=v;if(k==='fresh')fresh=v},view:q=>{cam.q=goal.q=q},home:()=>home};"""


def build(course, strength=None, checked=0, image=None):
    """Writes '<course> 3D graph.html' and a second copy with a door for the tests (in out/.graph)."""
    data = network(course, strength, checked)
    text = json.dumps(data, ensure_ascii=False, separators=(",", ":"))
    if "</script" in text.lower() or "<!--" in text:
        raise ValueError("a question holds text that would break the page")
    with open(os.path.join(HERE, "..", "assets", "graph.html"), encoding="utf-8") as f:
        page = f.read()
    page = page.replace("%COURSE%", html.escape(course.name)).replace("<!--IMAGE-->", f'<meta property="og:image" content="{html.escape(image)}" />' if image else "")
    page = page.replace("/*DATA*/", text)
    path = course.file("3D graph.html")
    with open(path, "w", encoding="utf-8") as f:
        f.write(re.sub(r"\n *(/\*TEST\*/|/\* *TEST *\*/)", "", page))
    test = re.sub(r"/\* *TEST *\*/", lambda m: HOOK, page)
    test = test.replace("if (document.hidden) return;", "if (frozen || document.hidden) return;")
    test = re.sub(r"\n( *)const D =", r"\n\1let frozen = false;\n\1const D =", test, count=1)
    with open(course.path("out", ".graph", "test.html"), "w", encoding="utf-8") as f:
        f.write(test)
    with open(course.path("out", ".graph", "data.json"), "w", encoding="utf-8") as f:
        f.write(text)
    return path, len(data["nodes"]), len(data["links"])
