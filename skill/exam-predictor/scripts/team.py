"""The team test: small, independent agents write their own final exams, and we count how often they meet secret exams.

    prepare   makes the secret exams, fixes them with a fingerprint, and one folder for every agent
    collect   reads what the agents wrote and makes a blind list of everything that has to be marked
    mark      compares every written exam with every secret exam and with the real old exams

Team A gets only the lectures. Team B gets the lectures and our method. If the method is worth something, team B must be clearly better.
The plan, the prompts and how to read the result are in references/team-test.md.
"""
import collections
import glob
import hashlib
import itertools
import json
import math
import os
import random
import re
import secrets
import tempfile
import unicodedata

import numpy as np

import exams as ex
from course import core
from model import at_least_once, predict
from plain import SUPER

LEVELS = ("exact", "form", "subject")
RANDOM_EACH = 10                       # random secret exams of each kind and template
WORDS = r"\b(mids?|quiz|quizzes|came|old exams?|past exams?)\b"


def paper_names(course):
    return [f"t{t.no}_{kind}" for t in course.templates for kind in ("likely", "random")]


# ================================================================ 1. prepare
def secret_exams(course, seed):
    """Our most likely exams, random ones by our chances, and random ones where every lecture question is equal."""
    recipes, r = ex.Recipes(course), random.Random(seed + 334242)
    out = [dict(id=f"L{e['template']}", kind="likely", template=e["template"], questions=e["questions"]) for e in ex.load(course) if e["kind"] == "likely"]
    p = predict(course)
    for t in course.templates:
        for i in range(RANDOM_EACH):
            m = ex.Maker(course, seed=seed + 100 * t.no + i, p=p, recipes=recipes)
            out.append(dict(id=f"C{t.no}-{i + 1}", kind="chance", template=t.no, questions=m.exam(t, False)))
    lecture = [q for q in course.Q if q.lecture]
    for t in course.templates:
        for i in range(RANDOM_EACH):
            items, seen = [], set()
            while len(items) < t.places:
                q = r.choice(lecture)
                if q.form not in seen:
                    seen.add(q.form)
                    items.append(dict(unit=q.unit, form=q.form, kind="exact", no=q.no, q=q.q, a=q.a))
            out.append(dict(id=f"N{t.no}-{i + 1}", kind="neutral", template=t.no, questions=items))
    return out


def lectures_text(course):
    """Everything that an agent may know: the text of the lectures and their questions, typed clearly. Nothing about old exams."""
    out = [f"# {course.name}: the lectures\n"]
    for path in sorted(glob.glob(course.path("pages", "*.txt"))):
        name = os.path.splitext(os.path.basename(path))[0]
        with open(path, encoding="utf-8") as f:
            text = unicodedata.normalize("NFKC", f.read())
        out.append(f"\n\n######## {name}\n")
        for k, page in enumerate(text.split("\f"), 1):
            lines = [re.sub(r" {3,}", "   ", z).rstrip() for z in page.split("\n") if z.strip()]
            if lines:
                out.append(f"[{name}, page {k}]\n" + "\n".join(lines))
    out.append("\n\n######## All questions of the lectures, typed clearly (some pages are pictures)\n")
    for s in course.subjects:
        mine = [q for q in course.Q if q.subject == s.name and q.lecture]
        if mine:
            out.append(f"\n{s.name}:")
            out += [f"- {q.q}   [{'homework' if q.homework else 'example'}; {q.source}; answer: {q.a}]" for q in mine]
    return "\n".join(out)


def places_text(course):
    out = []
    for t in course.templates:
        plan = ex.places(course, t)[0]
        what = "questions" if t.parts == 1 else "parts"
        text = ", ".join(f"{n} {name}" if name != "Open place" else f"{n} open ({' or '.join(g.name for g in groups)})" for name, groups, n in plan)
        out.append(f"{t.name}: {text} ({t.places} {what})" + (", mixed in any way into the parts of the questions" if t.parts > 1 else "") + ".")
    return " ".join(out)


def method_text(course):
    """Our chances and rules for team B, without a word about where they come from."""
    p = predict(course)
    T, pc = course.templates, lambda x: f"{100 * x:.1f}%"
    out = ["# Our method\n\n## Step 1. The chance of each subject, and how often its question is exactly the same as in the lectures\n",
           "| Subject | " + " | ".join(f"Chance, {t.name}" for t in T) + " | Exactly the same |", "|---" * (len(T) + 2) + "|"]
    for u in p.unit.values():
        out.append(f"| {u.name} | " + " | ".join(pc(at_least_once(u.P, t.chances)) for t in T) + f" | {100 * u.C:.0f}% |")
    steps = [s.name for s in course.subjects if s.step]
    out.append(f"""
## Step 2. The rules
1. For each place, choose the subject by its chance.
2. If "Exactly the same" is 50% or more, use the exact question. If it is lower, keep the form of the question and change the numbers. {course.words['fixed'].capitalize()} never change.
3. Choose the form with the highest Overall chance. For an exact question, choose the one with the highest Exact chance.
4. The places. {places_text(course)}
5. The same subject can come at most twice in one paper, but never the same form twice.
6. The size matches the marks: a question with full marks is a full question. Short ones fit only a small part. One-line questions are too small.
7. {(' and '.join(steps) + ' do not come alone.') if steps else 'Every subject can come alone.'}
8. For a most likely paper, always take the top choice. For a random paper, draw by the chances, and use other forms than in the most likely papers.

## Step 3. The chances of every question
Overall = the chance that a question with this form comes, with any numbers. Exact = the chance that it comes exactly like this. Changed = with other numbers.

| Subject | Question | Form | """ + " | ".join(f"Overall, {t.name} | Exact, {t.name} | Changed, {t.name}" for t in T) + " |")
    out.append("|---" * (3 + 3 * len(T)) + "|")
    for q in course.Q:
        if q.i in p.exact:
            n = []
            for t in T:
                o, e = at_least_once(p.overall[q.i], t.chances), at_least_once(p.exact[q.i], t.chances)
                n += [pc(o), pc(e), pc(o - e)]
            out.append(f"| {q.subject} | {q.q} | {q.form_name} | " + " | ".join(n) + " |")
    return "\n".join(out)


def task_text(course, folder, with_method):
    """The same task for everybody. Only the file list and one line are different."""
    files = "lectures.md and method.md" if with_method else "lectures.md"
    lines = [f"# Your task\nYou are predicting a university final exam. The course is {course.name}. The exam covers everything in lectures.md.",
             f"Read every file of this folder completely: {files}. Do not open, list or search any other folder or file, and do not use the web.\n",
             f"## The final ({course.marks:g} marks)"]
    for t in course.templates:
        leave = f"the student answers {t.answer} of them" if t.answer < t.questions else "the student answers all"
        parts = "" if t.parts == 1 else f" Each question has {t.parts} parts ({', '.join('ABCDEFGH'[:t.parts])}), so there are {t.places} parts. The parts of a question can be about different subjects."
        lines.append(f"- {t.name}: {t.questions} questions, {leave}. {t.marks:g} marks for each {'question' if t.parts == 1 else 'part'}.{parts}")
    lines.append(f"\n## Write {2 * len(course.templates)} exam papers")
    k = 0
    for t in course.templates:
        what = f"{t.places} questions" if t.parts == 1 else f"{t.places} parts, in the order {', '.join(course.part_name(t, i) for i in range(3))}, ..."
        lines.append(f'{k + 1}. "t{t.no}_likely": your best guess of the real exam in {t.name} ({what})')
        lines.append(f'{k + 2}. "t{t.no}_random": another realistic paper in {t.name} ({what})')
        k += 2
    lines.append("Try to match the real exam as closely as you can: the same questions, or the same type with other numbers. A question may be exactly one from the "
                 "lectures or have new numbers. Never put the same question twice in one paper.")
    if with_method:
        lines.append("Follow the method in method.md, with its percentages and rules, to choose every question.")
    sample = [q.q for q in course.Q if q.lecture][:: max(1, course.lecture_total // 3)][:3]
    shape = ", ".join(f'"{n}": [{{"method": "...", "q": "..."}}, ...{course.templates[int(n[1]) - 1].places}]' for n in paper_names(course))
    lines.append(f"""
## How to write them
Save one JSON file: {folder}/out.json
{{{shape}, "why": "2 or 3 sentences: how you chose"}}
- "method": the method or topic to use, in a few words.
- "q": only the question itself, in the same typed style as the typed questions in lectures.md, for example: {'   or   '.join(sample)}
Do not solve the questions. After saving, check with python that the file loads and has the right number of questions in every paper. Then answer only: done.
""")
    return "\n".join(lines)


def prepare(course, agents=20, seed=None):
    """Makes everything before the first agent starts, so that nobody can change the secret exams afterwards."""
    seed = seed if seed is not None else secrets.randbelow(10 ** 6)
    hidden = secret_exams(course, seed)
    raw = json.dumps(hidden, ensure_ascii=False, sort_keys=True).encode()
    mark = hashlib.sha256(raw).hexdigest()[:16]
    with open(course.path("team", "secret.json"), "wb") as f:
        f.write(raw)
    root = tempfile.mkdtemp(prefix="papers_")                           # far away from our own files
    lectures, method = lectures_text(course), method_text(course)
    leaks = [m[0] for m in re.finditer(WORDS, method, re.I)]
    r = random.Random(seed + 1)
    codes, key = r.sample(range(100, 1000), agents), {}
    for k, code in enumerate(codes):
        team, name = ("A" if k < agents / 2 else "B"), f"k{code}"
        folder = os.path.join(root, name)
        os.makedirs(folder)
        key[name] = team
        for file, text in (("lectures.md", lectures), ("task.md", task_text(course, folder, team == "B")), *([("method.md", method)] if team == "B" else [])):
            with open(os.path.join(folder, file), "w", encoding="utf-8") as f:
                f.write(text)
    with open(course.path("team", "key.json"), "w", encoding="utf-8") as f:
        json.dump(dict(folder=root, seed=seed, teams=key), f, indent=1)
    kinds = collections.Counter(s["kind"] for s in hidden)
    plan = f"""PLAN, written before any agent runs
Teams: A = {sum(v == 'A' for v in key.values())} agents with the lectures only, B = {sum(v == 'B' for v in key.values())} agents with the lectures and our method. Each one writes {2 * len(course.templates)} papers.
Secret: {kinds['likely']} most likely papers (ours), {kinds['chance']} random ones by our chances, {kinds['neutral']} neutral random ones (every lecture question equal). Fingerprint {mark}.
Marking is blind: all written questions in one pool, shuffled, without the team. Levels: exact question, same form, same subject (one to one).
Main 1: most likely papers against the secret most likely papers. Main 2: random papers against each secret random paper of the same template (average).
Also the whole set of one agent against each secret paper and against the real old exams.
Baseline: a random guesser = lecture questions drawn equally, no form twice in a paper.
Team B is no evidence against the real old exams, because its chances were made from them. There our formula is tested with the exam hidden (strength.json).
"""
    with open(course.path("team", "plan.txt"), "w", encoding="utf-8") as f:
        f.write(plan)
    prompts = [f"Read {root}/{name}/task.md and do exactly what it says. Work alone, and only in the folder {root}/{name}." for name in key]
    r.shuffle(prompts)
    with open(course.path("team", "prompts.txt"), "w", encoding="utf-8") as f:
        f.write("\n".join(prompts) + "\n")
    return dict(plan=plan, prompts=prompts, fingerprint=mark, size=len(lectures), leaks=leaks)


# ================================================================ 2. collect
def normal(q):
    """One way of writing for the same maths: powers with ^, no spaces."""
    q = q.replace("eᵗ", "e^(t)").replace("eˣ", "e^(x)")
    q = re.sub(r"e\^([tx])(?![\w(])", r"e^(\1)", q)
    q = re.sub(r"[⁰¹²³⁴⁵⁶⁷⁸⁹⁻ⁿ]+", lambda m: "^" + m[0].translate(SUPER), q)
    return re.sub(r"\s+", "", q).rstrip(".").replace("*", "").replace("·", "").replace("-", "−")


def maths(q):
    """The question without its method and without words around it."""
    q = re.sub(r",?\s*(?:by|solved?|using)\s+(?:the\s+)?[a-zA-Z .-]+$", "", q)
    return re.sub(r"^(?:Find|Evaluate|Solve|Calculate)", "", normal(q))


def parts_of(q):
    """(a) ... (b) ... are two questions in one."""
    if q.startswith("(a)"):
        return [z.strip() for z in re.split(r"\s+\(b\) ", q[4:], maxsplit=1)]
    return [z.strip() for z in q.split("  and  ")]


def shape(q):
    return re.sub(r"\d+", "0", maths(q))


def collect(course):
    """Reads out.json of every agent. Returns the agents that have to write again and the number of shapes to mark by hand."""
    with open(course.path("team", "key.json"), encoding="utf-8") as f:
        key = json.load(f)
    names, wrong, pool = paper_names(course), {}, []
    need = {n: course.templates[int(n[1]) - 1].places for n in names}
    for code in key["teams"]:
        path = os.path.join(key["folder"], code, "out.json")
        try:
            with open(path, encoding="utf-8") as f:
                data = json.load(f)
            short = [n for n in names if len(data.get(n, [])) != need[n]]
            if short:
                raise ValueError(f"wrong number of questions in {short}")
            for n in names:
                pool += [dict(code=code, paper=n, place=k, method=str(z.get("method", "")), q=str(z["q"])) for k, z in enumerate(data[n])]
        except (OSError, ValueError, KeyError, TypeError, AttributeError) as error:
            wrong[code] = str(error)[:120]
    with open(course.path("team", "pool.json"), "w", encoding="utf-8") as f:
        json.dump(pool, f, ensure_ascii=False)
    known = {}
    for q in course.Q:
        known.setdefault(maths(q.q), set()).add(q.form)
    todo = {}
    for z in pool:
        for part in parts_of(z["q"]):
            m = maths(part)
            if len(known.get(m, ())) == 1:                              # word for word a bank question: nothing to decide
                continue
            todo.setdefault((shape(part), z["method"].strip().lower() if len(known.get(m, ())) > 1 else ""), dict(q=part, methods=set()))["methods"].add(z["method"].strip())
    items = sorted(todo.items(), key=lambda kv: hashlib.sha256(repr(kv[0]).encode()).hexdigest())       # mixed, and without the team
    marks = course.path("team", "marks.json")
    old = json.load(open(marks, encoding="utf-8")) if os.path.exists(marks) else {}
    lines = [f"{k}\t{v['q']}\t{' / '.join(sorted(v['methods']))[:90]}" for k, (_, v) in enumerate(items, 1)]
    with open(course.path("team", "to_mark.tsv"), "w", encoding="utf-8") as f:
        f.write("\n".join(lines) + "\n")
    with open(course.path("team", "to_mark.json"), "w", encoding="utf-8") as f:
        json.dump([[list(k), v["q"]] for k, v in items], f, ensure_ascii=False)
    with open(course.path("team", "forms.tsv"), "w", encoding="utf-8") as f:                 # what the numbers in marks.json mean
        f.write("".join(f"{k}\t{qs[0].subject}\t{course.form_name[k]}\tfor example {qs[0].q}\n" for k, qs in course.of_form.items()))
    return dict(wrong={c: dict(problem=p, prompt=f"Read {key['folder']}/{c}/task.md and do exactly what it says.") for c, p in wrong.items()},
                questions=len(pool), to_mark=len(items), marked=len(old))


# ================================================================ 3. mark
class Marker:
    def __init__(self, course):
        self.c = course
        read = lambda n: json.load(open(course.path("team", n), encoding="utf-8"))
        self.key, self.secret, self.pool = read("key.json")["teams"], read("secret.json"), read("pool.json")
        wrote = {z["code"] for z in self.pool}
        self.left_out = [c for c in self.key if c not in wrote]          # they never handed in complete papers, so they don't count as zero
        self.key = {c: v for c, v in self.key.items() if c in wrote}
        self.papers = paper_names(course)
        marks = read("marks.json") if os.path.exists(course.path("team", "marks.json")) else {}
        self.marks = {tuple(k): marks.get(str(i)) for i, (k, _) in enumerate(read("to_mark.json"), 1)} if os.path.exists(course.path("team", "to_mark.json")) else {}
        self.known, self.named = {}, set()
        for q in course.Q:
            self.known.setdefault(maths(q.q), set()).add(q.form)
        for text in [q.q for q in course.Q] + [q["q"] for s in self.secret for q in s["questions"]]:
            if core(text) != text.replace(" ", ""):
                self.named.add(maths(text))                             # the text names its method, so the method belongs to the question
        self.subjects = {f: {q.subject for q in qs} for f, qs in course.of_form.items()}
        self.lecture = {maths(q.q) for q in course.Q if q.lecture}
        self.missing = []

    def one(self, text, form=None, subject=None):
        """A question ready to compare: k = its maths, f = its form, u = its subjects."""
        m = maths(text)
        return dict(q=text, f=form or 0, k=(m, form if m in self.named else 0), u=self.subjects[form] if form else {subject} if subject else set())

    def read(self, z):
        """The marked parts of a written question."""
        out = []
        for part in z.get("parts") or parts_of(z["q"]):
            if isinstance(part, (list, tuple)):                         # already marked: (text, subject, form)
                out.append(self.one(part[0], part[2] if part[2] > 0 else None, self.c.unit_subject.get(part[1], part[1])))
                continue
            m = maths(part)
            forms = self.known.get(m, set())
            if len(forms) == 1:
                out.append(self.one(part, next(iter(forms))))
                continue
            mark = self.marks.get((shape(part), z["method"].strip().lower() if len(forms) > 1 else ""))
            if mark is None:
                self.missing.append(part)
                mark = 0
            form, subject = (mark, None) if isinstance(mark, int) else (0, mark)
            if form and form not in self.c.form_name:
                raise ValueError(f"marks.json: there is no form {form}")
            if subject and subject not in self.c.by_name:
                raise ValueError(f"marks.json: there is no subject '{subject}'")
            out.append(self.one(part, form or None, subject))
        return out

    def load(self):
        self.written = {c: {n: [] for n in self.papers} for c in self.key}
        for z in self.pool:
            self.written[z["code"]][z["paper"]].append(self.read(z))
        self.hidden = [dict(s, items=[self.one(q["q"], q["form"]) for q in s["questions"]]) for s in self.secret]
        self.real = [dict(id=e, items=[self.one(q.q, q.form) for q in self.c.Q if e in q.came]) for e in self.c.full]
        return self


SAME = dict(exact=lambda a, b: a["k"] == b["k"], form=lambda a, b: a["k"] == b["k"] or a["f"] == b["f"] != 0, subject=lambda a, b: bool(a["u"] & b["u"]) or a["k"] == b["k"])


def pairs(A, B, same):
    """How many questions of B can be paired with different questions of A."""
    take = {}

    def free(i, seen):
        for j, b in enumerate(B):
            if j not in seen and any(same(a, b) for a in A[i]):
                seen.add(j)
                if j not in take or free(take[j], seen):
                    take[j] = i
                    return True
        return False

    for i in range(len(A)):
        free(i, set())
    return len(take)


def score(A, B):
    return [pairs(A, B, SAME[k]) for k in LEVELS]


def covered(items, B):
    """How many questions of a real exam are somewhere in the whole set."""
    flat = [a for i in items for a in i]
    k, f, u = {a["k"] for a in flat}, {a["f"] for a in flat} - {0}, set().union(*[a["u"] for a in flat])
    return [sum(b["k"] in k for b in B), sum(b["k"] in k or b["f"] in f for b in B), sum(bool(b["u"] & u) for b in B)]


def gap(a, b, limit=200000):
    """How often luck alone splits the agents into two teams with a difference this big."""
    z, n, m = np.array(list(a) + list(b), float), len(a), len(a) + len(b)
    if not a or not b:
        return None
    seen = abs(np.mean(a) - np.mean(b))
    if math.comb(m, n) <= limit:
        pick = np.array(list(itertools.combinations(range(m), n)))
    else:
        r = np.random.default_rng(1)
        pick = np.argsort(r.random((limit, m)), 1)[:, :n]
    one = z[pick].sum(1) / n
    other = (z.sum() - one * n) / (m - n)
    return float((abs(one - other) >= seen - 1e-9).mean())


def guess_scores(course, marker, n=20000, seed=20261226):
    """The random guesser: average score of one paper, and of a whole set, against every secret exam and every real one."""
    r, lecture = random.Random(seed), sorted([q for q in course.Q if q.lecture], key=lambda q: q.i)
    item = {q.i: marker.one(q.q, q.form) for q in lecture}
    sizes = [t.places for t in course.templates for _ in range(2)]
    sets = []
    for _ in range(n):
        papers = []
        for size in sizes:
            got, forms = [], set()
            while len(got) < size:
                q = r.choice(lecture)
                if q.form not in forms:
                    forms.add(q.form)
                    got.append(item[q.i])
            papers.append(got)
        sets.append(papers)

    def quick(A, B):                                                    # the same as score(), because no form comes twice in B
        k, f = {a["k"] for a in A}, {a["f"] for a in A}
        a, b = collections.Counter(min(x["u"]) for x in A), collections.Counter(min(x["u"]) for x in B)
        return [sum(x["k"] in k for x in B), sum(x["k"] in k or x["f"] in f for x in B), sum(min(a[u], b[u]) for u in b)]

    one, whole = {}, {}
    for s in marker.hidden:
        at = 2 * (s["template"] - 1)
        one[s["id"]] = np.mean([quick(p[at], s["items"]) for p in sets], 0)
        whole[s["id"]] = np.mean([quick([a for q in p for a in q], s["items"]) for p in sets[:4000]], 0)
    for s in marker.real:
        whole[s["id"]] = np.mean([covered([q for q in p], s["items"]) for p in sets[:4000]], 0)
    return one, whole


def mark(course):
    """All comparisons. The result goes to team/result.json, and team_sheet.py makes the Excel file from it."""
    m = Marker(course).load()
    if m.missing:
        return dict(missing=sorted(set(m.missing)))
    out = {}
    for c, papers in m.written.items():
        everything = [i for n in m.papers for i in papers[n]]
        for s in m.hidden:
            for n in m.papers:
                if int(n[1]) == s["template"]:
                    out[c, n, s["id"]] = score(papers[n], s["items"])
            out[c, "all", s["id"]] = score(everything, s["items"])
        for s in m.real:
            out[c, "all", s["id"]] = covered(everything, s["items"])
    ours = {f"t{e['template']}_{e['kind']}": [[m.one(z["q"], z["form"])] for z in e["questions"]] for e in ex.load(course)}
    for s in m.hidden:
        for n, items in ours.items():
            if int(n[1]) == s["template"]:
                out["ours", n, s["id"]] = score(items, s["items"])
        out["ours", "all", s["id"]] = score([i for items in ours.values() for i in items], s["items"])
    one, whole = guess_scores(course, m)
    teams = {k: [c for c, v in m.key.items() if v == k] for k in "AB"}
    ids = lambda kind, t: [s["id"] for s in m.hidden if s["kind"] == kind and s["template"] == t]
    rows = []

    def row(name, size, paper, against, guess, own=True):
        for level, k in (("form", 1), ("exact", 0)):
            a, b = ([float(np.mean([out[c, paper, i][k] for i in against])) for c in teams[x]] for x in "AB")
            rows.append(dict(test=name, size=size, level=level, paper=paper, against=against, A=float(np.mean(a)) if a else None, A_range=[min(a), max(a)] if a else None,
                             B=float(np.mean(b)) if b else None, B_range=[min(b), max(b)] if b else None, random=float(np.mean([guess[i][k] for i in against])),
                             ours=float(np.mean([out["ours", paper, i][k] for i in against])) if own else None, luck=gap(a, b)))

    T = course.templates
    for t in T:
        row(f"Most likely exam against the most likely secret, {t.name}", t.places, f"t{t.no}_likely", ids("likely", t.no), one, False)
    for t in T:
        row(f"Random exam against {RANDOM_EACH} random secrets, {t.name}", t.places, f"t{t.no}_random", ids("chance", t.no), one)
    for t in T:
        row(f"Most likely exam against {RANDOM_EACH} random secrets, {t.name}", t.places, f"t{t.no}_likely", ids("chance", t.no), one)
    many = 2 * len(T)
    for kind, text in (("chance", "random"), ("neutral", "pure random")):
        for t in T:
            row(f"{many} exams together against {RANDOM_EACH} {text} secrets, {t.name}", t.places, "all", ids(kind, t.no), whole)
    result = dict(rows=rows, scores={"|".join(k): v for k, v in out.items()}, random_one={k: list(map(float, v)) for k, v in one.items()},
                  random_all={k: list(map(float, v)) for k, v in whole.items()}, teams=teams, left_out=m.left_out)
    with open(course.path("team", "result.json"), "w", encoding="utf-8") as f:
        json.dump(result, f, ensure_ascii=False, indent=1)
    return result
