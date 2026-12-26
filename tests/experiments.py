"""What we tried before we fixed the formula. Every test hides one old exam, predicts from the rest, and looks at what really came.

    python tests/experiments.py             less than a second
    python tests/experiments.py slow        also experiment 6, about half a minute (needs numpy and sympy)

The numbers of learn/13-findings-and-limits.md come from here.
"""
import json
import math
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SKILL = os.path.join(HERE, "..", "skill", "exam-predictor")
sys.path.insert(0, os.path.join(SKILL, "scripts"))

from course import Course                                       # noqa: E402
from model import predict                                      # noqa: E402

DATA = os.path.join(SKILL, "examples", "math1", "course.json")


def course(**settings):
    """The course of Engineering Mathematics I, with other constants if you like."""
    with open(DATA, encoding="utf-8") as f:
        data = json.load(f)
    return Course({**data, "settings": settings})


def typical(chances):
    """The typical chance that we gave to the things that really came (geometric mean). Higher is better."""
    return math.exp(sum(map(math.log, chances)) / len(chances))


def hidden(c, exams=None):
    """(exam, the prediction without it, the questions that it really asked)"""
    for e in exams or c.exam_names:
        yield e, predict(c, [z for z in c.exam_names if z != e]), [q for q in c.Q if e in q.came]


def in_reach(c, q):
    """The old exams could ask it."""
    return any(c.could[e, q.subject] for e in c.full)


def homework():
    """How much more often does a homework question come than a solved one?"""
    c = course()
    out = {}
    for kind in ("homework", "solved"):
        qs = [q for q in c.Q if q.kind == kind and in_reach(c, q)]
        out[kind] = len(qs), sum(bool(q.came) for q in qs)
    weights = {}
    for w in (1, 1.5, 2, 3):
        c = course(homework_weight=w)
        weights[w] = typical([p.exact[q.i] for _, p, here in hidden(c) for q in here if q.lecture])
    return out, weights


def form_start():
    """How strong should the small start of a form be?"""
    out = {}
    for start in (1, 2, 5, 10, 20, 1000):
        c = course(form_start=start)
        got = []
        for _, p, here in hidden(c):
            for q in here:
                for part in p.parts.get(q.form, []):
                    if not q.lecture and part.unit == q.unit:            # changed numbers, and the form was known
                        got.append(part.F)
        out[start] = typical(got), len(got)
    return out


def repeats():
    """Does a question that came once come again more often?"""
    c = course()
    groups = {True: [0, 0, 0.0], False: [0, 0, 0.0]}
    for e, p, _ in hidden(c, c.full):
        for q in c.Q:
            if q.lecture and in_reach(c, q):
                g = groups[any(z != e for z in q.came)]
                g[0] += 1
                g[1] += e in q.came
                g[2] += p.exact[q.i]
    return groups


def repeat_bonus():
    """Give questions that came before a bonus inside their subject. Is the prediction of the 7 mids better?"""
    c = course()
    out = {}
    for bonus in (0.0, 0.25, 0.5, 1.0, 2.0):
        gain, better = 0.0, 0
        for e, p, _ in hidden(c, c.full):
            mine = 0.0
            for unit in p.unit:
                qs = [q for q in c.Q if q.unit == unit and q.lecture and in_reach(c, q)]
                old = {q.i: p.exact[q.i] for q in qs}
                new = {q.i: old[q.i] * (1 + bonus * p.times[q.i]) for q in qs}
                k = sum(old.values()) / (sum(new.values()) or 1)
                for q in qs:
                    a, b = old[q.i], min(max(new[q.i] * k, 1e-4), 0.999)
                    mine += math.log(b / a) if e in q.came else math.log((1 - b) / (1 - a))
            gain += mine
            better += mine > 1e-12
        out[bonus] = gain, better
    return out


def copy_rate():
    """Is the exam question a copy or not? Three ways to say it before the exam."""
    c = course()
    asked = lambda qs, p: sum(p.times[q.i] for q in qs)
    rate = lambda qs, p: (asked([q for q in qs if q.lecture], p) + 1) / (asked(qs, p) + 2)
    ways = {"one rate for every subject, all proofs together (ours)": lambda q, p: p.unit[q.unit].C if q.unit in p.unit else 0.0,
            "one rate for proofs, one for calculations": lambda q, p: rate([o for o in c.Q if o.fixed == q.fixed], p),
            "one rate for everything": lambda q, p: rate(c.Q, p)}
    out = {}
    for name, f in ways.items():
        error = [(f(q, p) - q.lecture) ** 2 for _, p, here in hidden(c) for q in here if c.by_name[q.subject].lecture_questions]
        out[name] = sum(error) / len(error), len(error)
    return out


def calibration():
    """Are the chances honest? Sum of all chances against what really came in the 7 mids."""
    c = course()
    rows = []
    for e, p, here in hidden(c, c.full):
        for s in c.subjects:
            if c.could[e, s.name] and not s.step:
                rows.append((p.subject[s.name].P, any(q.subject == s.name for q in here)))
    return rows


def other_constants():
    """Does the big test (hide a mid, build the 4 exams, compare) depend on the constants that we chose?"""
    import shutil
    import tempfile
    import strength
    out = {}
    for settings in ({}, {"homework_weight": 1}, {"homework_weight": 1, "form_start": 2}, {"homework_weight": 3}, {"form_start": 20}):
        with tempfile.TemporaryDirectory() as folder:
            shutil.copy(os.path.join(os.path.dirname(DATA), "recipes.py"), folder)
            c = course(**settings)
            c.folder = folder
            r = strength.measure(c, guesses=100)["ours"]
        out[", ".join(f"{k} = {v}" for k, v in settings.items()) or "our constants"] = r["exact"], r["form"]
    return out


if __name__ == "__main__":
    pc = lambda x: f"{100 * x:.1f}%"
    print("1. Homework or solved?")
    rates, weights = homework()
    for k, (n, came) in rates.items():
        print(f"   {k:9s} {came} of {n} came = {pc(came / n)}")
    print("   typical chance that we gave to the exact questions that came:")
    print("      " + "   ".join(f"weight {w}: {pc(v)}" for w, v in weights.items()))
    print("2. The small start of a form")
    starts = form_start()
    print(f"   typical share that we gave to the form that came ({starts[10][1]} questions):")
    print("      " + "   ".join(f"start {k}: {pc(v)}" for k, (v, _) in starts.items()))
    print("3. Do questions come again?")
    for again, (n, came, said) in repeats().items():
        print(f"   {'came before      ' if again else 'never came before'} {n} chances, {came} came = {pc(came / n)}, the formula said {pc(said / n)}")
    print("   a bonus for questions that came before (change of the score, below 0 is worse):")
    for bonus, (gain, better) in repeat_bonus().items():
        if bonus:
            print(f"      bonus {bonus}: {gain:+.2f}, better in {better} of 7 mids")
    print("4. The copy rate (average squared error, lower is better)")
    for name, (v, n) in copy_rate().items():
        print(f"   {name:58s} {v:.3f}  ({n} questions)")
    print("5. Are the subject chances honest?")
    rows = calibration()
    for low, high in ((0, .1), (.1, .3), (.3, .5), (.5, .7), (.7, 1)):
        part = [r for r in rows if low <= r[0] < high]
        if part:
            print(f"   chances from {pc(low)} to {pc(high)}: said {pc(sum(p for p, _ in part) / len(part))} on average, came {sum(y for _, y in part)} of {len(part)} = {pc(sum(y for _, y in part) / len(part))}")
    print(f"   all: said {sum(p for p, _ in rows):.1f} subjects, came {sum(y for _, y in rows)}")
    if "slow" in sys.argv:
        print("6. The big test with other constants")
        for name, (exact, form) in other_constants().items():
            print(f"   {name:40s} exactly the same {pc(exact)}, same form {pc(form)}")
