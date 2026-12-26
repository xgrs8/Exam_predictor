# This work was done by Ridha. It is under the MIT License, for all use cases.
"""The formulas. predict() turns the counts of a course into the chance of every subject, question and form.

Every formula has a worked example in mathematical-foundation-and-steps/formulas-on-one-page.md. In short:
    S = half of (pages of the subject / all pages) + half of (its lecture questions / all lecture questions)
    L = 1 - (1 - S)^questions in the final          the lectures alone
    P = (k + 2L) / (n + 2)                          k of the n old exams that could ask the subject did ask it
    C = (copied + 1) / (asked + 2)                  how often its exam questions were exactly lecture questions
    Exact   = P * C * its share of the subject      one lecture question comes word for word
    Changed = P * (1 - C) * K * F                   one form comes with new numbers
    Overall = Exact + Changed                       one form comes in any way
"""
from types import SimpleNamespace as Box


def at_least_once(x, chances):
    """The chance that something comes at least once in several tries."""
    return 1 - (1 - x) ** chances


def not_copied(course, seen):
    """The exam questions that are not lecture questions: known form, repeated exam question, new form."""
    known = repeated = new = 0
    for q in course.Q:
        if q.lecture:
            continue
        times = [e for e in q.came if e in seen]
        for e in times:
            if len(times) > 1:
                repeated += 1
            elif any(o is not q and (o.lecture or any(z in seen and z != e for z in o.came)) for o in course.of_form[q.form]):
                known += 1
            else:
                new += 1
    return known, repeated, new


def subject_chances(course, seen):
    """S, L, k, n and P of every subject."""
    set_, out = course.settings, {}
    full = [e for e in course.full if e in seen]
    asked_in = {}
    for q in course.Q:
        for e in q.came:
            asked_in.setdefault(q.subject, set()).add(e)
    for s in course.subjects:
        share = (s.pages / course.pages + s.lecture_questions / course.lecture_total) / 2
        estimate = at_least_once(share, course.base) if share else set_["outside_lectures"]
        n = sum(course.could[e, s.name] for e in full)
        k = sum(e in asked_in.get(s.name, ()) for e in full)
        w = set_["lecture_weight"]
        out[s.name] = Box(name=s.name, S=share, L=estimate, k=k, n=n, P=(k + w * estimate) / (n + w))
    return out


def predict(course, exams=None):
    """All chances for one chance per place (Template 1). Use at_least_once() for a template with more places.

    exams: the old exams that may be used. Leave one out to test how well it would have been predicted.
    """
    set_, Q = course.settings, course.Q
    seen = set(course.exam_names if exams is None else exams)
    times = {q.i: sum(e in seen for e in q.came) for q in Q}
    rows = [q for q in Q if q.lecture or times[q.i]]
    known, repeated, new = not_copied(course, seen)
    total = known + repeated + new + 3
    p = Box(K=(known + 1) / total, Z=(repeated + 1) / total, known=known, repeated=repeated, new=new, times=times, rows=rows,
            subject=subject_chances(course, seen), unit={}, exact={}, changed={}, overall={}, parts={}, weight={})
    count = lambda qs: sum(times[q.i] for q in qs)
    fixed = [q for q in rows if q.unit in course.fixed_units]                     # all proofs share one copy rate
    fixed_asked, fixed_copied = count(fixed), count([q for q in fixed if q.lecture])
    for unit in course.units:
        mine = [q for q in rows if q.unit == unit]
        if not mine:
            continue
        subject, split = course.unit_subject[unit], None
        P = p.subject[subject].P
        if unit != subject:                                                       # a subject with proofs and calculations
            everything = [q for q in rows if q.subject == subject]
            proofs = count([q for q in everything if q.unit in course.fixed_units])
            rate = (proofs + 1) / (count(everything) + 2)
            split = rate if unit in course.fixed_units else 1 - rate
            P *= split
        lecture = [q for q in mine if q.lecture]
        only_exam = [q for q in mine if not q.lecture]
        asked, copied = (fixed_asked, fixed_copied) if unit in course.fixed_units else (count(mine), count(lecture))
        C = (copied + 1) / (asked + 2) if lecture else 0.0
        weight = {q.i: float(set_["homework_weight"]) if q.homework else 1.0 for q in lecture}
        W = sum(weight.values()) or 1
        forms = list(dict.fromkeys(q.form for q in mine))
        T = count(mine)
        p.unit[unit] = Box(name=unit, subject=subject, P=P, C=C, asked=asked, copied=copied, W=W, forms=forms, T=T, split=split, only_exam=len(only_exam),
                           lecture=len(lecture))
        p.weight.update(weight)
        for q in mine:
            p.exact[q.i] = P * C * weight[q.i] / W if q.lecture else P * (1 - C) * p.Z / len(only_exam)
        for f in forms:
            qs = [q for q in mine if q.form == f]
            came = count(qs)
            F = (came + set_["form_start"] / len(forms)) / (T + set_["form_start"])
            D = P * (1 - C) * p.K * F
            p.parts.setdefault(f, []).append(Box(unit=unit, came=came, F=F, D=D))
            for q in qs:
                p.changed[q.i] = D / len(qs)
    by_form = {}
    for i in p.exact:
        by_form.setdefault(Q[i].form, []).append(i)
    p.form = {f: sum(p.exact[i] + p.changed[i] for i in qs) for f, qs in by_form.items()}
    p.form_exact = {f: sum(p.exact[i] for i in qs) for f, qs in by_form.items()}
    p.overall = {i: p.form[Q[i].form] for i in p.exact}
    return p
