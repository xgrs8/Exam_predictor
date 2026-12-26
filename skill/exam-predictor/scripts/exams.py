"""Builds the practice exams: for every template the most likely exam and a random one.

The rules, with the reason for each, are in references/exam-rules.md. In short:
    places     the lectures decide how many places each main group gets
    subject    every place goes to the subject with the top chance (random exam: drawn by the chances)
    question   copy rate 50% or more = the exact lecture question with the top Exact chance, under 50% = the form with the top Overall chance and new numbers
    limits     a subject at most twice, a form never twice, and the size of the question fits its marks
"""
import difflib
import functools
import importlib.util
import json
import math
import os
import random
import re
from types import SimpleNamespace as Box

from course import core
from model import at_least_once, predict
from plain import equation

ALIKE = 0.9                    # a new question must look at least this much like a bank question of its form
MANY = 300                     # after this many tries the same bank question may be imitated again
DRY = 301                      # a recipe that gave nothing new for so long has no other questions
DRAWS, PATIENCE = 200, 40      # the random exams are drawn at most so often, and so often without getting better


class Recipes:
    """recipes.py of a course: one function for every form, which makes a new question from random numbers."""

    def __init__(self, course):
        self.course, self.make, self.module = course, {}, None
        path = os.path.join(course.folder, "recipes.py")
        if not os.path.exists(path):
            return
        spec = importlib.util.spec_from_file_location("course_recipes", path)
        self.module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(self.module)
        unknown = [f for f in self.module.RECIPES if f not in course.forms]
        if unknown:
            raise KeyError(f"recipes.py has recipes for forms that are not in course.json: {unknown}")
        self.make = {course.forms[f]: fn for f, fn in self.module.RECIPES.items()}
        self.old = {q.q.replace(" ", "") for q in course.Q}

    def new(self, form, r):
        """A new question of this form that is not in the bank."""
        for _ in range(5000):
            q, a, like, *more = self.make[form](r)
            if q.replace(" ", "") not in self.old:
                return Box(q=q, a=a, like=like, size=more[0] if more else None)
        raise ValueError(f"the recipe of '{self.course.form_name[form]}' only makes questions that are already in the bank")

    def missing(self):
        """Forms that still need a recipe. Proofs and other fixed questions never change, so they need none."""
        return [f for f in self.course.form_name if f not in self.make and f not in self.course.fixed_forms]

    def nice(self, q):
        fn = getattr(self.module, "nice", None)
        return fn(q) if fn else True

    def how(self, form):
        """The recipe in one sentence: the first line under the function's name."""
        fn = self.make.get(form)
        return self.course.form_how.get(form) or ((fn.__doc__ or "").strip().split("\n")[0] if fn else "Stays as it is.")


@functools.lru_cache(maxsize=200000)
def alike(a, b):
    """How much two questions look alike when all numbers and signs count as equal. The start values of a single equation don't count."""
    one = lambda z: z if ",  " in equation(z) else equation(z)
    shape = lambda z: re.sub(r"\d+", "0", one(z)).replace("−", "-").replace("+", "-")
    return difflib.SequenceMatcher(None, shape(a), shape(b)).ratio()


# ---------------------------------------------------------------- how many places each main group gets
def places(course, template, p=None):
    """[(name, groups that may take it, number of places)], the share of every group and its exact number of places.

    The lectures decide. If the last place is a close race, it stays open and the chances decide who gets it.
    """
    p = p or predict(course)
    groups, _ = course.blocks()
    share = {g.name: sum(p.subject[s.name].S for s in g.subjects) for g in groups}
    total = sum(share.values())
    part = {n: v / total for n, v in share.items()}
    if course.finals:                                    # old finals show the shape of the final better than anything else
        w = course.settings["lecture_weight"]
        shapes = [_shape(course, e, groups) for e in course.finals]
        part = {n: (sum(s[n] for s in shapes) + w * part[n]) / (len(shapes) + w) for n in part}
    want = {n: template.places * v for n, v in part.items()}
    got = {n: int(v + 1e-9) for n, v in want.items()}
    rest = sorted(want, key=lambda n: -(want[n] - got[n]))
    left, open_ = template.places - sum(got.values()), []
    while left:
        near = [n for n in rest if want[n] - got[n] > want[rest[0]] - got[rest[0]] - 0.25]
        if left == 1 and len(near) > 1:
            open_ = [g for g in groups if g.name in near]
            break
        got[rest.pop(0)] += 1
        left -= 1
    out = [(g.short, [g], got[g.name]) for g in groups if got[g.name]]
    return out + ([("Open place", open_, 1)] if open_ else []), part, want


def _shape(course, exam, groups):
    n = {g.name: sum(exam in q.came for q in course.Q if q.subject in {s.name for s in g.subjects}) for g in groups}
    total = sum(n.values()) or 1
    return {k: v / total for k, v in n.items()}


# ---------------------------------------------------------------- the exams
class Maker:
    """Makes a set of exams. The same seed always gives the same set."""

    def __init__(self, course, exams=None, seed=1, texts=True, p=None, recipes=None, shown=()):
        """exams: the old exams that may be used. texts=False: only forms, no new questions (much faster, for the tests)."""
        self.c, self.r, self.texts = course, random.Random(seed), texts
        self.p = p or predict(course, exams)
        self.recipes = recipes or Recipes(course)
        self.shown = set(shown)                          # questions of the recipe file, which should not come again
        self.used, self.used_text, self.imitated = set(), set(), set()
        self.changeable = set(self.recipes.make) or {f for f in course.form_name if f not in course.fixed_forms}
        self.unit_forms = {}
        for i in self.p.exact:
            q = course.Q[i]
            self.unit_forms.setdefault(q.unit, set()).add(q.form)
        self.size_of_form = {f: max(q.size for q in qs) for f, qs in course.of_form.items()}
        self.plan = {t.no: places(course, t)[0] for t in course.templates}

    # ------------------------------------------------ what a subject can still give
    def exact_ones(self, unit, need, ban, used_too=False):
        return [i for i in self.p.exact if (q := self.c.Q[i]).unit == unit and q.lecture and q.size >= need and q.form not in ban
                and (used_too or i not in self.used and core(q.q) not in self.used_text)]

    def new_ones(self, unit, need, ban):
        return [f for f in self.unit_forms.get(unit, ()) if f in self.changeable and self.size_of_form[f] >= need and f not in ban]

    def units_of(self, groups):
        return [u for g in groups for s in g.subjects for u in self.c.units if self.c.unit_subject[u] == s.name and u in self.p.unit]

    def strength(self, unit, times_used, chances):
        """The chance that decides a place. A second question of the same subject counts much less."""
        P, k = self.p.unit[unit].P, times_used + 1
        return at_least_once(P, chances) if k == 1 else min(chances * P ** k / math.factorial(k), at_least_once(P, chances))

    # ------------------------------------------------ one question
    def make(self, form, need):
        bank = [q for q in self.c.of_form[form] if q.size >= need]
        tries, seen, fresh = 0, set(), 0
        while True:
            tries += 1
            new = self.recipes.new(form, self.r)
            text = new.q.replace(" ", "")
            if text not in seen:
                seen.add(text)
                fresh = tries
            soft = 2 if tries >= 20 * MANY else (tries - fresh) // DRY     # 0: all rules count. A small recipe runs dry: 1: shown questions may come, 2: used ones too
            like = [q for q in bank if alike(new.q, q.q) >= ALIKE] or (bank if soft or tries > 10 * MANY else [])
            if not like or not soft and (new.size is not None and new.size < need or text in self.shown):
                continue
            if soft < 2 and core(new.q) in self.used_text:
                continue
            best = max(like, key=lambda q: alike(new.q, q.q))
            if best.i in self.imitated and not soft and tries % MANY:
                continue
            self.imitated.add(best.i)
            self.used_text.add(core(new.q))
            return new.q, new.a, best.no

    def pick(self, unit, need, ban, top):
        """One question of this subject. top: the most likely one, else drawn by the chances."""
        c, p = self.c, self.p
        exact, forms = self.exact_ones(unit, need, ban), self.new_ones(unit, need, ban)
        copy = p.unit[unit].C >= c.settings["exact_from"] if top else self.r.random() < p.unit[unit].C
        copy = bool(exact) and (copy or not forms)
        better = after = None                            # for the reader: a better question that another exam has already, and the next best form
        if copy:
            if top:
                key = lambda i: (round(p.exact[i], 6), round(p.overall[i], 6))
                best = max(map(key, exact))
                equal = [i for i in exact if key(i) == best]
                if len(equal) > 1:                       # equal chances: the size that fits the marks better, then a draw
                    size = (max if need > 1 else min)(c.Q[i].size for i in equal)
                    equal = [i for i in equal if c.Q[i].size == size]
                i, ties = self.r.choice(equal), len(equal)
                first = max(self.exact_ones(unit, need, ban, True), key=key)
                better = first + 1 if key(first) > best else None
            else:
                i, ties = self.r.choices(exact, [p.weight[i] for i in exact])[0], 0
            q = c.Q[i]
            self.used.add(i)
            self.imitated.add(i)
            self.used_text.add(core(q.q))
            return dict(unit=unit, form=q.form, kind="exact", no=q.no, q=q.q, a=q.a, source=q.source, ties=ties, better=better, after=after)
        if top:
            best = max(p.form[f] for f in forms)
            form = self.r.choice([f for f in forms if p.form[f] == best])
            after = max(((p.form[f], f) for f in forms if f != form), default=None)
        else:
            share = [next(part.F for part in p.parts[f] if part.unit == unit) for f in forms]
            form = self.r.choices(forms, share)[0]
        q, a, like = self.make(form, need) if self.texts else ("", "", 0)
        return dict(unit=unit, form=form, kind="new", no=like, q=q, a=a, source="", ties=0, better=better, after=after)

    # ------------------------------------------------ one exam
    def fill(self, groups, n, template, ban, top, have, log=None, limit=2):
        """n places for these groups, one after the other. limit: how often a subject may come in one exam."""
        out = []
        for _ in range(n):
            options = []
            for unit in self.units_of(groups):
                subject = self.c.unit_subject[unit]
                times = have.count(subject)
                if times < limit and (self.exact_ones(unit, template.need, ban) or self.new_ones(unit, template.need, ban)):
                    options.append((unit, self.strength(unit, times, template.chances) if top else self.p.unit[unit].P, times))
            if not options:
                break
            unit = max(options, key=lambda z: z[1])[0] if top else self.r.choices([z[0] for z in options], [z[1] for z in options])[0]
            item = self.pick(unit, template.need, ban, top)
            if log is not None:
                item["options"] = sorted(options, key=lambda z: -z[1])
            ban.add(item["form"])
            have.append(self.c.unit_subject[unit])
            out.append(item)
        return out

    def exam(self, template, top, ban=(), explain=False):
        ban, have, out, empty = set(ban), [], [], []
        order = {u: k for k, u in enumerate(self.c.units)}

        def named(part, names):
            for item, name in zip(part, names):
                item["place"], item["turn"] = name, 1 + sum("turn" in z for z in out + part)
            return part

        for name, groups, n in self.plan[template.no]:
            part = named(self.fill(groups, n, template, ban, top, have, [] if explain else None), [name] * n)
            empty += [name] * (n - len(part))
            out += sorted(part, key=lambda z: order[z["unit"]]) if template.parts == 1 else part
        # A group ran out of questions, or the course is small: the others take its places, then the rules get softer, one after the other.
        for forget, limit in (("nothing", 2), ("other exams", 2), ("other exams", 99), ("everything", 99)):
            if not empty:
                break
            if forget != "nothing":
                ban = {z["form"] for z in out} if forget == "other exams" else set()
            part = named(self.fill(self.c.blocks()[0], len(empty), template, ban, top, have, [] if explain else None, limit), empty)
            empty = empty[len(part):]
            out += part
        if template.parts > 1:                           # A and B can be any two parts together
            self.r.shuffle(out)
        return out

    def everything(self, explain=False):
        """[(template, 'likely' or 'random', questions)]. The random exams use other forms than the most likely ones."""
        likely = [self.exam(t, True, (), explain) for t in self.c.templates]
        forms = lambda exam: {z["form"] for z in exam}
        ban = set().union(*map(forms, likely))
        keep = set(self.used), set(self.used_text), set(self.imitated)
        there = {u.subject for u in self.p.unit.values()}
        wanted = {s for s, v in self.p.subject.items() if v.P > 0.2 and s in there and not self.c.by_name[s].step}
        twice = {q.i for q in self.c.Q if q.lecture and self.p.times[q.i] > 1 and q.size > 0}
        best = None
        for self.tries in range(1, DRAWS + 1):           # draw again until no subject with a chance over 20% is missing in the whole set
            self.used, self.used_text, self.imitated = map(set, keep)
            random_, seen = [], set(ban)
            for t in self.c.templates:
                random_.append(self.exam(t, False, seen, explain))
                seen |= forms(random_[-1])
            all_ = [z for exam in likely + random_ for z in exam]
            have = {self.c.unit_subject[z["unit"]] for z in all_}
            exact = {z["no"] - 1 for z in all_ if z["kind"] == "exact"}
            empty = sum(t.places - len(exam) for t, exam in zip(self.c.templates, random_))
            lost = len(wanted - have) + len(twice - exact) + 10 * empty
            if best is None or lost < best[0]:
                best = lost, random_, self.tries
            if not lost or self.tries - best[2] >= PATIENCE:
                break
        out = []
        for t, a, b in zip(self.c.templates, likely, best[1]):
            out += [(t, "likely", a), (t, "random", b)]
        return out


# ---------------------------------------------------------------- saving and showing
def save(course, exams):
    data = [dict(exam=k + 1, template=t.no, kind=kind, questions=[{**z, "name": course.part_name(t, i)} for i, z in enumerate(items)])
            for k, (t, kind, items) in enumerate(exams)]
    with open(course.path("exams.json"), "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=1)
    return data


def load(course):
    with open(course.path("exams.json"), encoding="utf-8") as f:
        return json.load(f)
