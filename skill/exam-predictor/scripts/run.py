#!/usr/bin/env python3
"""One door to all scripts.   python run.py <step> <work folder> [files or options]

    pages     makes the lectures and old exams easy to read             python run.py pages work lecture1.pdf exam.jpg
    check     tests course.json: counts, names, answers                 python run.py check work
    predict   prints the chances of all subjects, forms and questions
    tables    three Excel files: questions by subject, priority, question bank
    recipes   tests recipes.py with thousands of new questions and makes the recipe file
    exams     builds the most likely and the random exam for every template
    answers   tests answers.json and makes the two PDFs
    strength  hides every old exam once and measures how good the prediction is
    team-prepare, team-collect, team-mark     the test with independent agents
    graph     the 3D graph
    status    what is done and what comes next
    selftest  runs the example course and compares it with the saved numbers
"""
import json
import os
import random
import re
import shutil
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

import checks                                                            # noqa: E402
import exams as ex                                                       # noqa: E402
import plain                                                             # noqa: E402
from course import Course, CourseError, counts                           # noqa: E402
from model import at_least_once, predict                                 # noqa: E402

pc = lambda x: f"{100 * x:.1f}%"


def saved(course, name, default=None):
    path = os.path.join(course.folder, name)
    if not os.path.exists(path):
        return default
    with open(path, encoding="utf-8") as f:
        return json.load(f)


def save(course, name, data):
    with open(course.path(*name.split("/")), "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=1)


# ---------------------------------------------------------------- steps
def step_pages(folder, *files):
    import pages
    print(pages.report(pages.read(folder, files)))


def step_check(folder):
    c = Course.load(folder)
    problems, notes, n = [], [], counts(c)
    total = {k: sum(v[k] for v in n.values()) for k in ("solved", "homework", "exam", "copied")}
    print(f"{c.name}: {len(c.Q)} different questions, {sum(total[k] for k in ('solved', 'homework', 'exam'))} counted "
          f"({total['solved']} solved + {total['homework']} homework + {total['exam']} in exams, {total['copied']} of those copied from the lectures)")
    pages_ = sum(x.get("pages", 0) for x in c.data.get("lectures", []))
    print(f"{pages_} lecture pages, {c.pages} belong to a subject, {pages_ - c.pages} are titles and introductions")
    if pages_ and c.pages > pages_:
        problems.append("the subjects have more pages than the lectures")
    if not c.lecture_total:
        problems.append("no lecture questions: the lectures decide a big part of every chance")
    print(f"exams: {', '.join(f'{e.name} ({e.kind}, {sum(e.name in q.came for q in c.Q)} questions)' for e in c.exams) or 'none'}\n")
    print(f"{'subject':34s}{'pages':>6s}{'solved':>8s}{'homework':>10s}{'exam':>6s}{'forms':>7s}   old exams could ask it")
    for s in c.subjects:
        k = n[s.name]
        could = sum(c.could[e, s.name] for e in c.full)
        print(f"{s.name:34s}{s.pages:6d}{k['solved']:8d}{k['homework']:10d}{k['exam']:6d}{len({q.form for q in c.Q if q.subject == s.name}):7d}   {could} of {len(c.full)}"
              + ("   (only a step)" if s.step else ""))
        if not s.pages and s.lecture_questions:
            problems.append(f"{s.name}: has lecture questions but no pages")
        if not s.step and not s.say and not all(c.form_say.get(q.form) or q.say for q in c.Q if q.subject == s.name):
            notes.append(f"{s.name}: 'say' is missing, so the exam paper can't tell what to do")
    if c.exams and not total["exam"]:
        problems.append("there are exams, but no question has 'came'")
    seen = {}
    for q in c.Q:
        same = seen.setdefault((q.q.replace(" ", ""), q.form), q)
        if same is not q:
            problems.append(f"questions {same.no} and {q.no} are the same: keep one and put all exams in 'came'")
    empty = [e.name for e in c.exams if not any(e.name in q.came for q in c.Q)]
    if empty:
        problems.append(f"no question came in: {empty}")
    if len([g for g in c.groups if not g.step]) > 6:
        problems.append("more than 6 main groups: join small ones")
    unread, wrong, by_hand = [], [], []
    for q in c.Q:
        if q.check:
            try:
                ok = checks.run(q.check)
            except Exception as error:                                       # noqa: BLE001 - show it to the writer
                ok, q.check = False, f"{q.check}   ({type(error).__name__}: {error})"
            if not ok:
                wrong.append(f"{q.no}  {q.q}  =>  {q.a}   check: {q.check}")
        elif not q.fixed:
            verdict = checks.auto(q.q, q.a)
            if verdict is False:
                wrong.append(f"{q.no}  {q.q}  =>  {q.a}")
            elif verdict is None:
                by_hand.append(q.no)
        if not q.tex and not plain.is_sentence(q.q):
            try:
                plain.question(q.q)
            except plain.CannotRead:
                unread.append(f"{q.no}  {q.q}")
    print(f"\nanswers: {len(c.Q) - len(wrong) - len(by_hand) - sum(q.fixed and not q.check for q in c.Q)} are right by machine, {len(wrong)} wrong, "
          f"{len(by_hand)} can't be read by machine{': ' + str(by_hand) if by_hand else ''}, {sum(q.fixed for q in c.Q)} are {c.words['fixed']}")
    problems += [f"wrong answer or wrong 'check': {w}" for w in wrong]
    notes += [f"write 'tex' (LaTeX) for question {u}" for u in unread]
    if by_hand:
        notes.append(f"add a 'check' line to these questions, or solve them again by hand: {by_hand}")
    return finish(problems, notes)


def step_predict(folder):
    c = Course.load(folder)
    p, T = predict(c), c.templates
    if not c.given:
        print("NOTE: no exam format given, so the usual one is used: " + " / ".join(f"{t.name}: {t.questions} questions, {t.parts} part(s), {t.marks} marks" for t in T))
    print(f"known form K = {pc(p.K)} ({p.known} of {p.known + p.repeated + p.new} exam questions that were no copies), repeated exam question Z = {pc(p.Z)}\n")
    print(f"{'subject':34s}{'share S':>9s}{'lectures L':>12s}{'asked':>9s}" + "".join(f"{t.name:>13s}" for t in T) + f"{'copy rate':>11s}")
    for s in c.subjects:
        v = p.subject[s.name]
        rate = " / ".join(pc(u.C) for u in p.unit.values() if u.subject == s.name)
        print(f"{s.name:34s}{pc(v.S):>9s}{pc(v.L):>12s}{f'{v.k} of {v.n}':>9s}" + "".join(f"{pc(at_least_once(v.P, t.chances)):>13s}" for t in T) + f"   {rate}")
    print("\nplaces: " + "; ".join(f"{t.name}: " + ", ".join(f"{name} {n}" for name, _, n in ex.places(c, t, p)[0]) for t in T))
    print("\ntop 15 forms (Overall, one chance per place):")
    for f, v in sorted(p.form.items(), key=lambda z: -z[1])[:15]:
        print(f"  {pc(v):>6s}  form {f:3d}  {c.of_form[f][0].subject}: {c.form_name[f]}")
    print("\ntop 10 exact questions:")
    for i, v in sorted(p.exact.items(), key=lambda z: -z[1])[:10]:
        print(f"  {pc(v):>6s}  no. {i + 1:3d}  {c.Q[i].subject}: {c.Q[i].q}")
    save(c, "predictions.json", dict(K=p.K, Z=p.Z, subjects={k: dict(S=v.S, L=v.L, k=v.k, n=v.n, P=v.P) for k, v in p.subject.items()},
                                     units={k: dict(P=v.P, C=v.C, asked=v.asked, copied=v.copied) for k, v in p.unit.items()},
                                     forms={c.form_name[f]: v for f, v in p.form.items()}, exact={str(i + 1): v for i, v in p.exact.items()}))
    return 0


def step_tables(folder):
    import sheets
    c = Course.load(folder)
    for make in (sheets.questions_by_subject, sheets.priority, sheets.bank):
        print("made", make(c))
    return 0


def step_recipes(folder, each="500"):
    import sheets
    c = Course.load(folder)
    recipes = ex.Recipes(c)
    problems, notes, made, unread, missed, caught = [], [], 0, 0, 0, 0
    own = getattr(recipes.module, "check", None)
    test = (lambda f, q, a: own(c.form_name[f], q, a)) if own else (lambda f, q, a: checks.auto(q, a))
    if recipes.missing():
        notes.append("no recipe yet for: " + "; ".join(f"{f} {c.form_name[f]}" for f in recipes.missing()))
    for f in recipes.make:
        r, seen, bad = random.Random(1000 + f), set(), []
        for _ in range(int(each)):
            new = recipes.new(f, r)
            if new.q in seen:
                continue
            seen.add(new.q)
            made += 1
            verdict = test(f, new.q, new.a)
            if verdict is None:
                unread += 1
            elif not verdict:
                bad.append(f"{new.q}  =>  {new.a}")
            if not 1 <= new.like <= len(c.Q) or c.Q[new.like - 1].form != f:
                bad.append(f"it says that it imitates question {new.like}, but that one has another form")
        if bad:
            problems.append(f"form {f} ({c.form_name[f]}): {len(bad)} of {len(seen)} are wrong, for example {bad[0]}")
        if len(seen) < 5:
            notes.append(f"form {f} ({c.form_name[f]}): only {len(seen)} different questions")
        r = random.Random(77 + f)                                            # the other way round: a changed answer must be found out
        for _ in range(6):
            new = recipes.new(f, r)
            numbers = list(re.finditer(r"\d+", new.a))
            if numbers and test(f, new.q, new.a):
                z = r.choice(numbers)
                if test(f, new.q, f"{new.a[:z.start()]}{int(z[0]) + 1}{new.a[z.end():]}"):
                    missed += 1
                else:
                    caught += 1
    print(f"{len(recipes.make)} recipes made {made} different questions: {made - unread} tested by machine, {unread} could not be read by machine")
    print(f"answers with one wrong number: {caught} found, {missed} not found")
    if unread:
        notes.append("write a check(form, q, a) function in recipes.py for the questions that the machine can't read, or solve some of each form by hand")
    code = finish(problems, notes)
    if not problems:
        path, shown = sheets.recipe_sheet(c)
        save(c, "recipes_check.json", dict(made=made, tested=made - unread, shown=sorted(shown)))
        print("made", path)
    return code


def step_exams(folder, seed="1"):
    c = Course.load(folder)
    recipes, info = ex.Recipes(c), saved(c, "recipes_check.json", {})
    if recipes.missing():
        print("NOTE: forms without a recipe can only come as exact questions:", ", ".join(c.form_name[f] for f in recipes.missing()))
    m = ex.Maker(c, seed=int(seed), recipes=recipes, shown=info.get("shown", ()))
    data = ex.save(c, m.everything(explain=True))
    for e in data:
        print(f"\nEXAM {e['exam']}, {c.templates[e['template'] - 1].name}, {e['kind']}")
        for z in e["questions"]:
            print(f"  {z['name']:4s} {z['unit']:30s} form {z['form']:3d}  {'exact no. ' + str(z['no']) if z['kind'] == 'exact' else 'new, like no. ' + str(z['no'])}"
                  f"\n         {z['q']}\n         answer: {z['a']}")
    problems, notes = [], []
    for e in data:
        t, forms = c.templates[e["template"] - 1], [z["form"] for z in e["questions"]]
        if len(forms) < t.places:
            problems.append(f"exam {e['exam']} has only {len(forms)} of {t.places} places filled: write a recipe for every form that is not fixed. If all of them have one, "
                            f"look for forms that are too wide, or for sizes that are too small")
        twice = sorted({f for f in forms if forms.count(f) > 1})
        if twice:
            notes.append(f"exam {e['exam']}: the course has too few forms for {t.places} places, so these come twice: {', '.join(c.form_name[f] for f in twice)}")
    print()
    if not problems:
        print("Now write answers.json: every question of every exam, solved the way the lectures do it.")
    return finish(problems, notes)


def step_answers(folder):
    import papers
    c = Course.load(folder)
    n, problems = papers.check_answers(c)
    print(f"{n['questions']} questions, {n['lines']} lines are true by machine, {n['own']} own checks, {n['by_hand']} lines can't be read by machine")
    code = finish(problems, [])
    if not any("no answer yet" in p for p in problems):
        for make in (papers.exam_pdf, papers.answer_pdf):
            path, pages_, wide = make(c)
            print(f"made {path} ({pages_} pages{', too wide lines: ' + str(wide) if wide else ''})")
    return code


def step_strength(folder):
    import strength
    c = Course.load(folder)
    print(strength.report(strength.measure(c)))
    return 0


def step_team_prepare(folder, agents="20"):
    import team
    c = Course.load(folder)
    r = team.prepare(c, int(agents))
    print(r["plan"])
    print(f"the lectures file has {r['size']} characters" + (f"\nCAREFUL, words about exams in method.md: {r['leaks']}" if r["leaks"] else ""))
    print("\nstart one agent for each of these prompts, all at once:")
    print("\n".join(r["prompts"]))
    return 0


def step_team_collect(folder):
    import team
    r = team.collect(Course.load(folder))
    for code, w in r["wrong"].items():
        print(f"{code} must write again ({w['problem']}): {w['prompt']}")
    print(f"{r['questions']} written questions. {r['to_mark']} shapes are not word for word in the bank: read team/to_mark.tsv and team/forms.tsv, and write team/marks.json")
    return 1 if r["wrong"] else 0


def step_team_mark(folder):
    import team
    import team_sheet
    c = Course.load(folder)
    r = team.mark(c)
    if "missing" in r:
        return finish([f"not marked yet: {q}" for q in r["missing"][:40]], [])
    f1 = lambda v: "–" if v is None else f"{v:.1f}"
    print(f"{'':64s}{'of':>4s}{'lectures only':>15s}{'our method':>12s}{'random':>8s}{'ours':>7s}{'luck alone':>12s}")
    for z in r["rows"]:
        print(f"{z['test'][:62]:62s}{'=' if z['level'] == 'exact' else '~':>2s}{z['size']:4d}{f1(z['A']):>15s}{f1(z['B']):>12s}{f1(z['random']):>8s}{f1(z['ours']):>7s}"
              f"{'–' if z['luck'] is None else pc(z['luck']):>12s}")
    print("(~ same form or exactly the same, = exactly the same)")
    if r["left_out"]:
        print(f"note: left out, because they never handed in complete papers: {', '.join(r['left_out'])}")
    print("made", team_sheet.team_sheet(c, saved(c, "strength.json")))
    return 0


def step_graph(folder, image=None):
    import graph
    c = Course.load(folder)
    path, points, lines = graph.build(c, saved(c, "strength.json"), saved(c, "recipes_check.json", {}).get("tested", 0), image)
    print(f"made {path}: {points} points, {lines} lines")
    try:
        import check_graph
        picture = c.path("out", ".graph", "look.png")
        n, problems = check_graph.check(c, picture)
        print(f"checked in a browser: {n} shown formulas worked out again. Look at {picture}")
        return finish(problems[:20], [])
    except (ImportError, RuntimeError) as error:
        print(f"note: not checked in a browser ({error})")
        return 0


def step_status(folder):
    has = lambda *names: all(os.path.exists(os.path.join(folder, n)) for n in names)
    newer = lambda a, b: has(a, b) and os.path.getmtime(os.path.join(folder, a)) >= os.path.getmtime(os.path.join(folder, b))
    out = [f for f in (os.listdir(os.path.join(folder, "out")) if has("out") else []) if not f.startswith(".")]
    made = lambda end: any(f.endswith(end) for f in out)
    fresh = lambda end, *sources: any(f.endswith(end) and all(newer(os.path.join("out", f), s) for s in sources if has(s)) for f in out)
    steps = [("the files are ready to read", has("pages/list.json"), "run.py pages"), ("course.json is written", has("course.json"), "read every sheet and write course.json"),
             ("three Excel files", fresh("question bank.xlsx", "course.json"), "run.py check, predict, tables"), ("recipes", fresh("recipes.xlsx", "recipes.py", "course.json"), "write recipes.py, run.py recipes"),
             ("the exams are built", newer("exams.json", "recipes_check.json"), "run.py exams"), ("exam and answer PDFs", fresh("practice exam answers.pdf", "exams.json", "answers.json"), "write answers.json, run.py answers"),
             ("strength", newer("strength.json", "course.json"), "run.py strength"), ("team test", has("team/result.json") and made("team test.xlsx"), "run.py team-prepare, agents, team-collect, marks.json, team-mark"),
             ("3D graph", fresh("3D graph.html", "exams.json"), "run.py graph")]
    first = True
    for name, done, how in steps:
        print(f"[{'x' if done else ' '}] {name}" + (f"   <- next: {how}" if not done and first else ""))
        first = first and done
    print("finished files:", ", ".join(sorted(out)) or "none yet")
    return 0


def step_selftest(folder=None):
    """The example course must give the saved numbers again. This shows that the scripts work on this computer."""
    example = os.path.join(HERE, "..", "examples", "math1")
    with tempfile.TemporaryDirectory() as tmp:
        for name in ("course.json", "recipes.py", "answers.json"):
            shutil.copy(os.path.join(example, name), tmp)
        with open(os.path.join(example, "expected.json"), encoding="utf-8") as f:
            want = json.load(f)
        c = Course.load(tmp)
        got = facts(c)
        bad = [k for k in want if not _same(want[k], got.get(k))]
        print(f"{len(want)} groups of numbers compared, different: {bad or 'none'}")
        import sheets
        for make in (sheets.questions_by_subject, sheets.priority, sheets.bank):
            make(c)
        import papers
        ex.save(c, ex.Maker(c, seed=1, shown=sheets.recipe_sheet(c)[1]).everything())
        n, problems = papers.check_answers(c)
        print(f"answers: {n['lines'] + n['own']} checks, wrong: {len(problems)}")
        try:
            print("PDFs:", papers.exam_pdf(c)[1], "and", papers.answer_pdf(c)[1], "pages")
        except RuntimeError as error:
            print("PDFs:", error)
    return 1 if bad or problems else 0


def facts(c):
    """The numbers of a course that must stay the same."""
    import sheets
    p, shown = predict(c), sheets.examples(c, ex.Recipes(c))
    made = ex.Maker(c, seed=1, shown={q.replace(" ", "") for q, *_ in shown.values()}).everything()
    return dict(counts={k: dict(v) for k, v in counts(c).items()}, K=p.K, Z=p.Z, subjects={k: [v.S, v.L, v.k, v.n, v.P] for k, v in p.subject.items()},
                units={k: [v.P, v.C] for k, v in p.unit.items()}, exact={str(i + 1): v for i, v in p.exact.items()}, forms={str(f): v for f, v in p.form.items()},
                exams=[[t.name, kind, [[z["unit"], z["form"], z["kind"], z["no"], z["q"], z["a"]] for z in items]] for t, kind, items in made])


def _same(a, b):
    if isinstance(a, dict):
        return isinstance(b, dict) and a.keys() == b.keys() and all(_same(v, b[k]) for k, v in a.items())
    if isinstance(a, list):
        return isinstance(b, list) and len(a) == len(b) and all(map(_same, a, b))
    return abs(a - b) < 1e-9 if isinstance(a, (int, float)) and isinstance(b, (int, float)) else a == b


def finish(problems, notes):
    for n in notes:
        print("note:", n)
    for p in problems:
        print("PROBLEM:", p)
    print("OK" if not problems else f"{len(problems)} problem(s) to fix")
    return 1 if problems else 0


def main():
    if len(sys.argv) < 2 or sys.argv[1] in ("-h", "--help"):
        print(__doc__)
        return 0
    name, rest = sys.argv[1].replace("-", "_"), sys.argv[2:]
    step = globals().get(f"step_{name}")
    if step is None or not rest and name != "selftest":
        print(__doc__)
        return 2
    try:
        return step(*rest) or 0
    except (CourseError, KeyError, ValueError, FileNotFoundError, RuntimeError) as error:
        print(f"PROBLEM: {type(error).__name__}: {error}")
        return 1


if __name__ == "__main__":
    sys.exit(main())
