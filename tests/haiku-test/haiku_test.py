# This work was done by Ridha. It is under the MIT License, for all use cases.
"""Marks the test with the 20 Haikus again, from their own answers, and prints every result.

    python tests/haiku-test/haiku_test.py

It needs nothing but Python and takes about one minute. The 20 answers are in answers/, the 42 secret exams in secret-exams.json.
"""
import csv
import hashlib
import json
import os
import random
import re
import sys
from collections import Counter
from math import comb

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [HERE, os.path.dirname(HERE)]
from course import Course  # noqa: E402
from forms import SUBJECT, clean, form_of, parts  # noqa: E402

PAPERS = ["t1_likely", "t1_random", "t2_likely", "t2_random"]
TEAM = {n: "lectures only" if n <= 10 else "with our method" for n in range(1, 21)}
EXACT, FORM, SUBJ = 0, 1, 2  # the three ways to count: exactly the same, same form, same subject
here = lambda *p: os.path.join(HERE, *p)


# ---------------------------------------------------------------- one question
def maths(q):
    """Only the maths of a question, without words like 'Find' or 'by convolution'."""
    return re.sub(r"by(convolution|theintegralrule).*|,solve.*", "", clean(q)).replace("FindL{", "L{")


def item(q, form, subject):
    """'text' decides about exactly the same: the same maths with the same method."""
    subject = "Properties" if subject.startswith("Prop") else subject
    subjects = {"Properties", "Inverse Laplace"} if form == 33 else {subject}
    return dict(q=q, form=form, text=(maths(q), form if form < 50 else "second order"), subjects=subjects)


def same(level, a, b):
    if a["text"] == b["text"]:
        return True
    if level == FORM:
        return a["form"] == b["form"] != 0
    return level == SUBJ and bool(a["subjects"] & b["subjects"])


def pairs(level, written, secret):
    """The most pairs that are possible, when every question is used only once. A written question can have two parts."""
    partner = {}

    def find(i, seen):
        for j, b in enumerate(secret):
            if j not in seen and any(same(level, a, b) for a in written[i]):
                seen.add(j)
                if j not in partner or find(partner[j], seen):
                    partner[j] = i
                    return True
        return False

    return sum(find(i, set()) for i in range(len(written)))


def score(written, secret):
    return [pairs(level, written, secret) for level in (EXACT, FORM, SUBJ)]


def somewhere(written, exam):
    """How many questions of a real mid are somewhere in all the written questions."""
    a = [x for w in written for x in w]
    return [sum(any(same(level, x, b) for x in a) for b in exam) for level in (EXACT, FORM, SUBJ)]


# ---------------------------------------------------------------- the data
course = Course.load(os.path.join(os.path.dirname(HERE), "math1.json"))
bank = [item(q.q, q.form, q.subject) for q in course.Q]
lectures = [i for i, q in enumerate(course.Q) if q.lecture]
with open(here("secret-exams.json"), "rb") as f:
    raw = f.read()
secrets = [dict(id=s["id"], kind=s["kind"], t=s["t"], items=[item(q["q"], q["f"], q["u"]) for q in s["q"]]) for s in json.loads(raw)]
mids = [dict(id=e, items=[bank[q.i] for q in course.Q if e in q.came]) for e in course.full]
haikus, answers = {}, {}
for n in TEAM:
    with open(here("answers", f"haiku-{n:02d}.json"), encoding="utf-8") as f:
        answers[n] = json.load(f)
    haikus[n] = {p: [[item(z, form, s) for z in parts(x["q"]) for s, form in [form_of(z, x["method"])]] for x in answers[n][p]] for p in PAPERS}
ours = {p: [] for p in PAPERS}
with open(os.path.join(HERE, "..", "..", "data", "practice-exams.csv"), encoding="utf-8") as f:
    for r in csv.DictReader(f):
        ours[PAPERS[int(r["exam"]) - 1]].append([item(r["question"], int(r["form_no"]), r["subject"])])
all_four = lambda papers: [w for p in PAPERS for w in papers[p]]


# ---------------------------------------------------------------- the random guesser
def draw(r, n):
    """n lecture questions, all with the same chance, and no form twice."""
    out, used = [], set()
    while len(out) < n:
        i = r.choice(lectures)
        if bank[i]["form"] not in used:
            used.add(bank[i]["form"])
            out.append(i)
    return out


def quick(numbers, exam):
    """Exactly the same and same form, for an exam without two questions of one form."""
    text, form = {bank[i]["text"] for i in numbers}, {bank[i]["form"] for i in numbers}
    return [sum(b["text"] in text for b in exam), sum(b["text"] in text or b["form"] in form for b in exam)]


def mean(x):
    x = list(x)
    return sum(x) / len(x)


def luck(a, b):
    """Of all 184,756 ways to split the 20 Haikus into two teams: how many have a gap at least as big as the real one?"""
    a, b = [round(x) for x in a], [round(x) for x in b]
    ways = {(0, 0): 1}
    for x in a + b:
        new = Counter(ways)
        for (n, s), k in ways.items():
            if n < len(a):
                new[n + 1, s + x] += k
        ways = new
    total, gap = sum(a + b), abs(sum(a) - sum(b))
    return sum(k for (n, s), k in ways.items() if n == len(a) and abs(2 * s - total) >= gap) / comb(len(a + b), len(a))


def table(rows, head):
    rows = [head] + [[str(x) for x in r] for r in rows]
    wide = [max(len(r[i]) for r in rows) for i in range(len(head))]
    for r in rows:
        print("   " + "  ".join(x.ljust(w) if i == 0 else x.rjust(w) for i, (x, w) in enumerate(zip(r, wide))))


def main():
    print("fingerprint of the secret exams:", hashlib.sha256(raw).hexdigest())
    print(f"{len(secrets)} secret exams, {len(haikus)} Haikus, {sum(len(all_four(h)) for h in haikus.values())} questions\n")

    # every Haiku
    ids = lambda kind, t: [s for s in secrets if s["kind"] == kind and s["t"] == t]
    one = lambda kind, t: ids(kind, t)[0]["items"]
    copied = {maths(course.Q[i].q) for i in lectures}
    rows = []
    for n, h in haikus.items():
        a, b = score(h["t1_likely"], one("likely", 1)), score(h["t2_likely"], one("likely", 2))
        w, m = all_four(h), [somewhere(all_four(h), e["items"]) for e in mids]
        rows.append([f"Haiku {n}", TEAM[n], a[FORM], a[EXACT], b[FORM], b[EXACT], sum(x[FORM] for x in m), sum(any(maths(z["q"]) in copied for z in x) for x in w),
                     len({z["form"] for x in w for z in x} - {0}), sum(all(z["form"] == 0 for z in x) for x in w)])
    print("1. Every Haiku. Its most likely exams against our most likely secret exams, and all its 36 questions")
    table(rows, ["", "team", "T1 right of 6", "exact", "T2 right of 12", "exact", "real mids of 31", "copied of 36", "different forms", "unknown form"])

    # the two teams, the random guesser and our own exams
    r = random.Random(20261226)
    guesses = [[draw(r, n) for n in (6, 6, 12, 12)] for _ in range(20000)]
    tests = []
    for name, kind, which in (("Most likely exam against the most likely secret", "likely", "likely"), ("Random exam against 10 random secrets", "chance", "random"),
                              ("Most likely exam against 10 random secrets", "chance", "likely"), ("4 exams together against 10 random secrets", "chance", "all"),
                              ("4 exams together against 10 pure random secrets", "neutral", "all")):
        for t in (1, 2):
            tests.append((f"{name}, Template {t}", ids(kind, t), None if which == "all" else f"t{t}_{which}", t))
    with open(os.path.join(HERE, "..", "..", "data", "haiku-results.csv"), encoding="utf-8") as f:
        saved = {(x["test"], x["counts_as_right"]): x for x in csv.DictReader(f)}
    rows, different = {FORM: [], EXACT: []}, 0
    for name, exams, paper, t in tests:
        take = (lambda h: h[paper]) if paper else all_four
        got = {n: [score(take(h), s["items"]) for s in exams] for n, h in haikus.items()}
        us = [score(take(ours), s["items"]) for s in exams]
        if paper:
            chance = [[quick(g[0 if t == 1 else 2], s["items"]) for g in guesses] for s in exams]
        else:
            chance = [[score([[bank[i]] for w in g for i in w], s["items"]) for g in guesses[:4000]] for s in exams]
        for level, word in ((FORM, "same form or exactly the same"), (EXACT, "exactly the same")):
            total = {n: sum(x[level] for x in got[n]) for n in got}
            a, b = [total[n] for n in range(1, 11)], [total[n] for n in range(11, 21)]
            k = len(exams)
            v = [mean(a) / k, min(a) / k, max(a) / k, mean(b) / k, min(b) / k, max(b) / k, mean(mean(x[level] for x in c) for c in chance)]
            v += [None if exams[0]["kind"] == "likely" else mean(x[level] for x in us), luck(a, b)]
            x = saved[name, word]
            for new, old in zip(v, list(x.values())[3:]):
                different += old != ("" if new is None else old) or (new is not None and abs(new - float(old)) > 0.0000051)
            rows[level].append([name, 6 * t, f"{v[0]:.1f}", f"{v[1]:.1f}-{v[2]:.1f}", f"{v[3]:.1f}", f"{v[4]:.1f}-{v[5]:.1f}", f"{v[6]:.1f}", "-" if v[7] is None else f"{v[7]:.1f}",
                                "under 0.1%" if v[8] < 0.001 else f"{100 * v[8]:.1f}%"])
    head = ["", "of", "lectures only", "lowest-highest", "with our method", "lowest-highest", "random guesser", "our 4 exams", "luck alone"]
    print("\n2. Right: the same form, or exactly the same (average number of questions)")
    table(rows[FORM], head)
    print("\n3. Exactly the same question")
    table(rows[EXACT], head)
    print("   the same numbers as in data/haiku-results.csv:", "yes" if not different else f"no, {different} are different")

    # the real mids
    print("\n4. The 7 real mids, 31 questions, with the 4 exams of one Haiku together")
    real = {n: [somewhere(all_four(h), m["items"]) for m in mids] for n, h in haikus.items()}
    guess = [mean(quick([i for w in g for i in w], [b for m in mids for b in m["items"]])[level] for g in guesses) for level in (EXACT, FORM)]
    table([[word, *(f"{mean(sum(x[level] for x in real[n]) for n in team):.1f}" for team in (range(1, 11), range(11, 21))), f"{guess[level]:.1f}"]
           for level, word in ((FORM, "right"), (EXACT, "exactly the same"))], ["", "lectures only", "with our method (not fair)", "random guesser"])


if __name__ == "__main__":
    main()
