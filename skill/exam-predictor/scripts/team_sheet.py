"""The Excel file of the team test: the result, every agent, every secret exam and every written question."""
import json

import numpy as np
from openpyxl import Workbook
from openpyxl.styles import Alignment
from openpyxl.utils import get_column_letter as letter
from scipy.optimize import linear_sum_assignment

from sheets import BORDER, DARK, GREY, HEAD, fill, finish, font
from team import RANDOM_EACH, SAME, Marker

GOOD, HALF = "D9EAD3", "FFF2CC"
TEAM = {"A": "Lectures only", "B": "With our method"}
KIND = {"likely": "Most likely", "chance": "Random by our chances", "neutral": "Pure random"}


def new_sheet(wb, name, title, heads, widths, height=62):
    ws = wb.create_sheet(name)
    ws["A1"] = title
    ws["A1"].font = font(size=13, bold=True)
    for j, (h, w) in enumerate(zip(heads, widths), 1):
        c = ws.cell(3, j, h)
        c.font, c.fill, c.border = font(size=10, bold=True), fill(HEAD), BORDER
        c.alignment = Alignment(wrap_text=True, horizontal="center", vertical="center")
        ws.column_dimensions[letter(j)].width = w
    ws.row_dimensions[3].height = height
    ws.freeze_panes, ws.sheet_view.showGridLines, ws.print_title_rows = "A4", False, "3:3"
    ws.page_setup.paperSize, ws.page_setup.orientation = 9, "landscape"
    ws.sheet_properties.pageSetUpPr.fitToPage = True
    ws.page_setup.fitToWidth, ws.page_setup.fitToHeight = 1, 0
    ws.oddFooter.center.text = "Page &P of &N"
    ws.page_margins.left = ws.page_margins.right = 0.4
    return ws


def put(ws, r, values, words=(), forms=None, bold=False, bg=None):
    for j, v in enumerate(values, 1):
        c = ws.cell(r, j, v)
        c.font, c.border = font(size=10, bold=bold), BORDER
        c.alignment = Alignment(horizontal="left" if j in words else "center", vertical="center", wrap_text=True)
        if forms and v is not None:
            c.number_format = forms
        if bg:
            c.fill = fill(bg)


def best_pairs(A, B):
    """The best one-to-one marking of one paper: exact first, then the same form, then the same subject. {i: (j, worth)}"""
    W = np.zeros((len(A), len(B)))
    for i, a in enumerate(A):
        for j, b in enumerate(B):
            W[i, j] = max((10101 if SAME["exact"](x, b) else 101 if SAME["form"](x, b) else 1 if SAME["subject"](x, b) else 0) for x in a) if a else 0
    rows, cols = linear_sum_assignment(-W)
    return {i: (j, int(W[i, j])) for i, j in zip(rows, cols) if W[i, j] > 0}


def team_sheet(course, strength=None):
    m = Marker(course).load()
    with open(course.path("team", "result.json"), encoding="utf-8") as f:
        result = json.load(f)
    teams, scores = result["teams"], {tuple(k.split("|")): v for k, v in result["scores"].items()}
    label = {c: f"{x}{i + 1}" for x in "AB" for i, c in enumerate(teams[x])}
    secret = {s["id"]: s for s in m.hidden}
    ids = lambda kind, t: [s["id"] for s in m.hidden if s["kind"] == kind and s["template"] == t]
    T, name = course.templates, {t.no: t.name for t in course.templates}
    called = {f"t{t.no}_{k}": f"{'Most likely' if k == 'likely' else 'Random'}, {t.name}" for t in T for k in ("likely", "random")}
    title = lambda s: f"{KIND[s['kind']]}, {name[s['template']]}" + ("" if s["kind"] == "likely" else f", paper {s['id'].split('-')[1]}")
    first = lambda u: next((s.name for s in course.subjects if s.name in u), "–")
    wb = Workbook()
    wb.remove(wb.active)
    total = sum(t.places for t in T) * 2
    # ---- every written question
    raw = {}
    for z in m.pool:
        raw.setdefault((z["code"], z["paper"]), []).append(z)
    written = sum(len(v) for v in raw.values())
    every = new_sheet(wb, f"All {written} questions", "Every question that each agent wrote",
                      ["Agent", "Team", "Exam", "No.", "Question it wrote", "Subject", "Copied from the lectures?", "Result against the most likely secret exam",
                       "The secret question it matched", f"Right in how many of the {RANDOM_EACH} random secret exams", "Exactly the same in how many",
                       f"Right in how many of the {RANDOM_EACH} pure random exams", "Exactly the same in how many ", f"In how many of the {len(m.real)} real exams"],
                      [8, 17, 25, 6, 56, 25, 11, 24, 44, 12, 12, 12, 12, 10])
    r = 4
    for team in "AB":
        for c in teams[team]:
            for n in m.papers:
                t, items = T[int(n[1]) - 1], m.written[c][n]
                verdict, matched = ["–"] * len(items), ["–"] * len(items)
                if n.endswith("likely"):
                    s = secret[f"L{t.no}"]
                    found = best_pairs(items, s["items"])
                    for i in range(len(items)):
                        j, worth = found.get(i, (None, 0))
                        verdict[i] = "Exactly the same" if worth > 9999 else "Same form, other numbers" if worth > 99 else "Same subject only" if worth else "Wrong"
                        matched[i] = s["questions"][j]["q"] if worth else "–"
                hits = {k: [[0, 0] for _ in items] for k in ("chance", "neutral")}
                for k in hits:
                    for s in ids(k, t.no):
                        for i, (_, worth) in best_pairs(items, secret[s]["items"]).items():
                            hits[k][i][0] += worth > 99
                            hits[k][i][1] += worth > 9999
                for i, (item, z) in enumerate(zip(items, raw[c, n])):
                    subjects = " + ".join(dict.fromkeys(first(a["u"]) for a in item))
                    real = sum(any(SAME["form"](a, b) for a in item for b in e["items"]) for e in m.real)
                    put(every, r, [label[c], TEAM[team], called[n], course.part_name(t, i).lstrip("Q"), z["q"].replace("\n", "   "), subjects, "Yes" if any(a["k"][0] in m.lecture for a in item) else "No",
                                   verdict[i], matched[i], *hits["chance"][i], *hits["neutral"][i], real], words=(5, 6, 9))
                    if verdict[i] in ("Exactly the same", "Same form, other numbers"):
                        every.cell(r, 8).fill = fill(GOOD)
                    elif verdict[i] == "Same subject only":
                        every.cell(r, 8).fill = fill(HALF)
                    r += 1
    end = r - 1
    every.auto_filter.ref = f"A3:N{end}"
    area = lambda c: f"'{every.title}'!${c}$4:${c}${end}"
    # ---- every agent
    against = [(f"t{t.no}_likely", 1, t.places) for t in T] + [(f"t{t.no}_random", RANDOM_EACH, t.places * RANDOM_EACH) for t in T]
    heads = ["Agent", "Team"] + [f"{called[n]} ({size}): {x}" for n, _, size in against for x in ("exactly the same", "same form, other numbers", "right", "wrong")]
    heads += [f"Copied from the lectures ({total})", f"Not one of our {len(course.form_name)} forms ({total})"]
    each = new_sheet(wb, "Each agent", "Each agent: how many right and wrong", heads, [8, 17] + [10, 11, 8, 8] * len(against) + [11, 11], 66)
    r, average = 4, {}
    for team in "AB":
        first = r
        for c in teams[team]:
            v = [label[c], TEAM[team]]
            for k, (n, times, size) in enumerate(against):
                a, b, d = (letter(3 + 4 * k + x) for x in range(3))
                if times == 1:
                    v += [f'=COUNTIFS({area("A")},$A{r},{area("C")},"{called[n]}",{area("H")},"Exactly the same")',
                          f'=COUNTIFS({area("A")},$A{r},{area("C")},"{called[n]}",{area("H")},"Same form, other numbers")', f"={a}{r}+{b}{r}", f"={size}-{d}{r}"]
                else:
                    v += [f'=SUMIFS({area("K")},{area("A")},$A{r},{area("C")},"{called[n]}")', f"={d}{r}-{a}{r}",
                          f'=SUMIFS({area("J")},{area("A")},$A{r},{area("C")},"{called[n]}")', f"={size}-{d}{r}"]
            none = sum(all(a["f"] == 0 for a in item) for n in m.papers for item in m.written[c][n])
            put(each, r, v + [f'=COUNTIFS({area("A")},$A{r},{area("G")},"Yes")', none])
            r += 1
        if teams[team]:
            put(each, r, ["Average", TEAM[team]] + [f"=AVERAGE({letter(j)}{first}:{letter(j)}{r - 1})" for j in range(3, len(heads) + 1)], forms="0.0", bold=True, bg=DARK)
            average[team] = r
            r += 1
    v = ["Average", "Random guesser"]
    for n, times, size in against:
        t = int(n[1])
        e, f, _ = np.mean([result["random_one"][i] for i in (ids("likely", t) if times == 1 else ids("chance", t))], 0) * times
        v += [e, f - e, f, size - f]
    put(each, r, v + [total, 0], forms="0.0", bold=True, bg=GREY)
    # ---- all papers of one agent together
    groups = [(f"{KIND[k]}, {t.name}", ids(k, t.no), t.places * len(ids(k, t.no))) for k in ("likely", "chance", "neutral") for t in T]
    if m.real:
        groups.append((f"{len(m.real)} real exams", [e["id"] for e in m.real], sum(len(e["items"]) for e in m.real)))
    many = len(m.papers)
    whole = new_sheet(wb, f"{many} exams together", f"All {many} exams of one agent together, against every secret exam and the real exams",
                      ["Agent", "Team"] + [f"{n} ({size}): {x}" for n, _, size in groups for x in ("exactly the same", "right", "wrong")], [8, 17] + [10, 8, 8] * len(groups), 66)
    r = 4
    for team in "AB":
        first = r
        for c in teams[team]:
            v = [label[c], TEAM[team]]
            for k, (_, against_, size) in enumerate(groups):
                v += [sum(scores[c, "all", i][x] for i in against_) for x in (0, 1)] + [f"={size}-{letter(4 + 3 * k)}{r}"]
            put(whole, r, v)
            r += 1
        if teams[team]:
            put(whole, r, ["Average", TEAM[team]] + [f"=AVERAGE({letter(j)}{first}:{letter(j)}{r - 1})" for j in range(3, 3 + 3 * len(groups))], forms="0.0", bold=True, bg=DARK)
            r += 1
    v = ["Average", "Random guesser"]
    for _, against_, size in groups:
        e, f, _ = np.sum([result["random_all"][i] for i in against_], 0)
        v += [e, f, size - f]
    put(whole, r, v, forms="0.0", bold=True, bg=GREY)
    v = [f"{many} exams", "Our own exams"]
    for n, against_, size in groups:
        if against_ and against_[0][0] == "L" and against_[0] in secret:
            v += ["–"] * 3
        elif against_ and against_[0] in secret:
            e, f = (sum(scores["ours", "all", i][x] for i in against_) for x in (0, 1))
            v += [e, f, size - f]
        elif strength and strength.get("questions"):
            e, f = strength["ours"]["exact"] * size, strength["ours"]["form"] * size
            v += [e, f, size - f]
        else:
            v += ["–"] * 3
    put(whole, r + 1, v, forms="0.0", bold=True, bg=GREY)
    # ---- the secret exams, question by question
    detail = new_sheet(wb, "Secret exams", f"The {len(m.hidden)} secret exams, and how many agents had each question",
                       ["Secret exam", "No.", "Question", "Subject", "Copied from the lectures or new numbers", *[f"{TEAM[x]}: {y} (of {len(teams[x])})" for x in "AB" for y in ("had this form", "exactly the same")]],
                       [40, 6, 54, 27, 17, 14, 14, 14, 14])
    r = 4
    flat = {c: [a for n in m.papers for i in m.written[c][n] for a in i] for c in m.key}
    for s in m.hidden:
        for k, (q, b) in enumerate(zip(s["questions"], s["items"])):
            had = [sum(any(SAME[x](a, b) for a in flat[c]) for c in teams[y]) for y in "AB" for x in ("form", "exact")]
            put(detail, r, [title(s), course.part_name(T[s["template"] - 1], k).lstrip("Q"), q["q"], q["unit"], "Copied" if q["kind"] == "exact" else "New numbers", *had], words=(1, 3, 4))
            r += 1
    detail.auto_filter.ref = f"A3:I{r - 1}"
    # ---- the secret exams, averages
    means = new_sheet(wb, "Each secret exam", "Each secret exam: average number of right questions",
                      ["Secret exam", "Questions", *[f"{x} exam, {TEAM[y].lower()}" for x in ("Most likely", "Random") for y in "AB"], "One exam of the random guesser",
                       *[f"{many} exams together, {TEAM[y].lower()}" for y in "AB"], f"{many} exams of the random guesser"], [42, 10] + [13] * 8)
    for r, s in enumerate(m.hidden, 4):
        t, i = s["template"], s["id"]
        mean = lambda paper, team: float(np.mean([scores[c, paper, i][1] for c in teams[team]])) if teams[team] else None
        put(means, r, [title(s), len(s["items"]), *[mean(f"t{t}_{k}", y) for k in ("likely", "random") for y in "AB"], result["random_one"][i][1], *[mean("all", y) for y in "AB"],
                       result["random_all"][i][1]], words=(1,), forms="0.0")
        means.cell(r, 2).number_format = "0"
    # ---- the real exams
    sheets = ["Results", "Each agent", f"{many} exams together", "Each secret exam", "Secret exams", every.title]
    if m.real and strength and strength.get("questions"):
        real = new_sheet(wb, "Real exams", f"The {len(m.real)} real exams: average number of right questions with {many} exams ({total} questions)",
                         ["Real exam", "Questions", "Lectures only: right", "With our method: right (its chances were made from these exams)", "Our formula with this exam hidden: right",
                          "Random guesser: right", "Random with the same number of forms as our formula: right", "Lectures only: exactly the same", "With our method: exactly the same",
                          "Our formula with this exam hidden: exactly the same", "Random guesser: exactly the same"], [24, 10, 11, 18, 15, 11, 19, 12, 12, 15, 12], 80)
        for r, e in enumerate(m.real, 4):
            i, x = e["id"], strength["each"][e["id"]]
            mean = lambda team, k: float(np.mean([scores[c, "all", i][k] for c in teams[team]])) if teams[team] else None
            put(real, r, [i, len(e["items"]), mean("A", 1), mean("B", 1), x["form"], result["random_all"][i][1], x["fair"], mean("A", 0), mean("B", 0), x["exact"], result["random_all"][i][0]],
                words=(1,), forms="0.0")
            real.cell(r, 2).number_format = "0"
        last = 3 + len(m.real)
        put(real, last + 1, ["Total"] + [f"=SUM({letter(j)}4:{letter(j)}{last})" for j in range(2, 12)], words=(1,), forms="0.0", bold=True, bg=DARK)
        real.cell(last + 1, 2).number_format = "0"
        sheets.insert(3, "Real exams")
    # ---- the result
    agents = len(m.key)
    main = new_sheet(wb, "Results", f"The test: {agents} agents guess the secret final exams",
                     ["Test", "Questions in the exam", "What counts as right", "Lectures only, average", "Lectures only, worst to best", "With our method, average",
                      "With our method, worst to best", "Random guesser, average", "Our own exams", "How often luck alone gives a gap this big between the two teams"],
                     [58, 11, 30, 11, 12, 11, 12, 11, 16, 18])
    span = lambda v: f"{v[0]:.1f} to {v[1]:.1f}" if v else "–"
    for k, z in enumerate(result["rows"]):
        level = "Same form or exactly the same" if z["level"] == "form" else "Exactly the same question"
        luck = "–" if z["luck"] is None else "less than 0.1%" if z["luck"] < 0.001 else f"{100 * z['luck']:.1f}%"
        put(main, 4 + k, [z["test"], z["size"], level, z["A"], span(z["A_range"]), z["B"], span(z["B_range"]), z["random"], "it is the secret" if z["ours"] is None else z["ours"], luck],
            words=(1, 3), forms="0.0", bg=None if (k // 2) % 2 else GREY)
        main.cell(4 + k, 2).number_format = "0"
    wb._sheets = [wb[n] for n in sheets]
    return finish(wb, course.file("team test.xlsx"))
