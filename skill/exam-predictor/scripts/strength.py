"""How good is it? Every old exam is hidden once, the exams are predicted from everything else, and then compared with the hidden one.

This is the honest number for the user: the formula never saw the exam that it is tested on.
"""
import itertools
import json
import random

import numpy as np

from exams import Maker, Recipes
from model import predict

SETS = 60             # sets of practice exams for every hidden exam (300 give the same numbers within one point)
GUESSES = 20000       # random guessers


def in_reach(course, q):
    """Subjects that an old exam could ask as a question of their own."""
    return not course.by_name[q.subject].step and any(course.could[e, q.subject] for e in course.full)


def guesser(course, seed=20261226, n=GUESSES):
    """A student who picks lecture questions blindly for the same number of exams: [(questions, forms, subjects)]."""
    r, lecture = random.Random(seed), [q for q in course.Q if q.lecture]
    out = []
    for _ in range(n):
        got = []
        for t in [t for t in course.templates for _ in range(2)]:
            seen, exam = set(), []
            while len(exam) < min(t.places, len({q.form for q in lecture})):
                q = r.choice(lecture)
                if q.form not in seen:
                    seen.add(q.form)
                    exam.append(q)
            got += exam
        out.append(({q.i for q in got}, {q.form for q in got}, {q.subject for q in got}))
    return out


def hide_one(course, name, recipes, sets=SETS):
    """Average number of questions of the hidden exam that were in the predicted exams."""
    rest = [e for e in course.exam_names if e != name]
    p, here = predict(course, rest), [q for q in course.Q if name in q.came]
    known = {course.Q[i].form for i in p.exact if in_reach(course, course.Q[i])}
    total = np.zeros(4 + len(course.templates))
    for seed in range(sets):
        exams = Maker(course, rest, seed, texts=False, p=p, recipes=recipes).everything()
        got = [z for _, _, items in exams for z in items]
        forms, exact = {z["form"] for z in got}, {z["no"] - 1 for z in got if z["kind"] == "exact"}
        subjects = {course.unit_subject[z["unit"]] for z in got}
        fair = sum(q.form in known for q in here) * len(forms & known) / max(1, len(known))       # random exams with as many different forms
        likely = [sum(q.form in {z["form"] for z in items} for q in here) for _, kind, items in exams if kind == "likely"]
        total += [sum(q.i in exact for q in here), sum(q.form in forms for q in here), sum(q.subject in subjects or q.form in forms for q in here), fair, *likely]
    return len(here), total / sets


def study_order(course, most=42):
    """Which share of the hidden exams is covered after learning k forms: in our order, in the order of the lectures, and in any order."""
    ours, lecture, blind, asked = np.zeros(most + 1), np.zeros(most + 1), np.zeros(most + 1), 0
    first = {}
    for q in course.Q:
        if q.lecture:
            first.setdefault(q.form, q.i)

    def curve(groups, here):
        place, at = {}, 0
        for g in groups:
            for f in g:
                place[f] = at, len(g)
            at += len(g)
        return np.array([sum(min(max((k - place[f][0]) / place[f][1], 0), 1) for f in here if f in place) for k in range(most + 1)])

    for name in course.full:
        p = predict(course, [e for e in course.exam_names if e != name])
        here = [q.form for q in course.Q if name in q.came]
        chance = {course.Q[i].form: v for i, v in p.overall.items() if in_reach(course, course.Q[i])}
        levels = {}
        for f, v in chance.items():
            levels.setdefault(round(v, 10), []).append(f)
        ours += curve([levels[v] for v in sorted(levels, reverse=True)], here)
        known = sorted([f for f in chance if f in first], key=first.get)
        rest = [f for f in chance if f not in first]
        lecture += curve([[f] for f in known] + ([rest] if rest else []), here)
        blind += curve([list(chance)], here)
        asked += len(here)
    share = lambda v: [round(float(x), 4) for x in v / max(1, asked)]
    return dict(ours=share(ours), lecture=share(lecture), random=share(blind))


def measure(course, sets=SETS, guesses=GUESSES):
    """All numbers of the test, as shares of the questions of the hidden exams. Saved in strength.json."""
    full = course.full
    if len(full) < 2 or not any(q.came for q in course.Q):
        result = dict(enough=False, exams=len(full))
    else:
        recipes, rows = Recipes(course), {}
        for name in full:
            rows[name] = hide_one(course, name, recipes, sets)
        n = np.array([rows[e][0] for e in full], float)
        got = np.array([rows[e][1] for e in full])
        blind = np.zeros((len(full), 3))
        for questions, forms, subjects in guesser(course, n=guesses):
            for k, e in enumerate(full):
                here = [q for q in course.Q if e in q.came]
                blind[k] += [sum(q.i in questions for q in here), sum(q.i in questions or q.form in forms for q in here), sum(q.subject in subjects for q in here)]
        blind /= guesses
        total = n.sum()
        draw = np.random.default_rng(1).integers(0, len(full), (20000, len(full)))                 # other exams could have come: the likely range
        ranges = {k: [float(x) for x in np.percentile(got[draw, j].sum(1) / n[draw].sum(1), [5, 95])] for j, k in enumerate(("exact", "form", "subject"))}
        lead = got[:, 1] - got[:, 3]
        flips = [np.dot(x, lead) >= lead.sum() - 1e-9 for x in itertools.product((1, -1), repeat=len(full))] if len(full) <= 14 else [False]
        result = dict(enough=len(full) >= 3, exams=len(full), questions=int(total), names=full, asked=[int(x) for x in n],
                      ours={k: float(got[:, j].sum() / total) for j, k in enumerate(("exact", "form", "subject"))}, range=ranges,
                      random={k: float(blind[:, j].sum() / total) for j, k in enumerate(("exact", "form", "subject"))},
                      fair=float(got[:, 3].sum() / total), better_in=int((lead > 0).sum()), luck=float(np.mean(flips)),
                      one_exam={t.name: float(got[:, 4 + j].sum() / total) for j, t in enumerate(course.templates)},
                      each={e: dict(questions=int(n[k]), exact=float(got[k, 0]), form=float(got[k, 1]), subject=float(got[k, 2]), fair=float(got[k, 3]),
                                    random_exact=float(blind[k, 0]), random_form=float(blind[k, 1])) for k, e in enumerate(full)},
                      study=study_order(course, min(42, len(course.form_name))))
    with open(course.path("strength.json"), "w", encoding="utf-8") as f:
        json.dump(result, f, ensure_ascii=False, indent=1)
    return result


def report(r):
    """The result as a short table."""
    if not r.get("questions"):
        return f"Only {r['exams']} old exam{'s' if r['exams'] != 1 else ''}: nothing to hide and test on."
    pc = lambda x: f"{100 * x:.0f}%"
    lines = [f"{r['exams']} exams hidden one by one, {r['questions']} real questions", f"{'':28s}{'ours':>8s}{'likely range':>16s}{'random guesser':>18s}"]
    for k, name in (("exact", "exactly the same question"), ("form", "same form, any numbers"), ("subject", "same subject")):
        lines.append(f"{name:28s}{pc(r['ours'][k]):>8s}{pc(r['range'][k][0]) + ' to ' + pc(r['range'][k][1]):>16s}{pc(r['random'][k]):>18s}")
    lines.append(f"random exams with as many different forms: {pc(r['fair'])}; ours was better in {r['better_in']} of {r['exams']} exams; "
                 f"luck alone gives such a lead {pc(r['luck'])} of the time")
    lines.append("one most likely exam alone, same form: " + ", ".join(f"{k} {pc(v)}" for k, v in r["one_exam"].items()))
    k = min(15, len(r["study"]["ours"]) - 1)
    lines.append(f"the first {k} forms in our order cover {pc(r['study']['ours'][k])} of the real questions (lecture order {pc(r['study']['lecture'][k])}, "
                 f"any order {pc(r['study']['random'][k])})")
    if not r["enough"]:
        lines.append("With fewer than 3 full exams these numbers are only a first look.")
    return "\n".join(lines)
