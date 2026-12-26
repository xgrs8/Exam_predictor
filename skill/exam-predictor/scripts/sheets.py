"""The Excel files. All chances are live formulas, so the user can change a number and see what happens."""
import os
import random
import re
import subprocess
import tempfile
import zipfile
from xml.sax.saxutils import escape

from openpyxl import Workbook, load_workbook
from openpyxl.formatting.rule import CellIsRule
from openpyxl.styles import Alignment, Border, Font, PatternFill, Side
from openpyxl.utils import get_column_letter as letter
from openpyxl.worksheet.datavalidation import DataValidation

from course import counts
from exams import Recipes
from model import predict

LINE = Side(style="thin", color="999999")
BORDER = Border(LINE, LINE, LINE, LINE)
HEAD, MAIN, GREY, DARK, INPUT = "BFBFBF", "E7E7E7", "F0F0F0", "D0D0D0", "FFF8DC"
BLUE, GREEN = "0000FF", "008000"
CENTER = Alignment(horizontal="center", vertical="center", wrap_text=True)


def left(indent=1):
    return Alignment(horizontal="left", vertical="center", wrap_text=True, indent=indent)


def font(**k):
    return Font(name="Arial", **k)


def fill(color):
    return PatternFill("solid", fgColor=color)


def cell(ws, row, col, value=None, size=11, bold=False, color="000000", align=CENTER, bg=None, form=None, border=True):
    c = ws.cell(row, col, value)
    c.font, c.alignment = font(size=size, bold=bold, color=color), align
    if border:
        c.border = BORDER
    if bg:
        c.fill = fill(bg)
    if form:
        c.number_format = form
    return c


def title(ws, text, under=None):
    ws["A1"] = text
    ws["A1"].font = font(size=16, bold=True)
    if under:
        ws["A2"] = under
        ws["A2"].font = font(size=11, color="555555")


def widths(ws, numbers):
    for i, w in enumerate(numbers, 1):
        ws.column_dimensions[letter(i)].width = w


def page(ws, last, across="landscape", tall=1, head=None, freeze=None):
    """Ready to print on A4."""
    ws.sheet_view.showGridLines = False
    ws.print_area = f"A1:{last}"
    ws.page_setup.paperSize, ws.page_setup.orientation = 9, across
    ws.sheet_properties.pageSetUpPr.fitToPage = True
    ws.page_setup.fitToWidth, ws.page_setup.fitToHeight = 1, tall
    ws.print_options.horizontalCentered = True
    ws.page_margins.left = ws.page_margins.right = 0.4
    if tall != 1:
        ws.oddFooter.center.text = "Page &P of &N"
    if head:
        ws.print_title_rows = f"{head}:{head}"
    if freeze:
        ws.freeze_panes = freeze


def rows_of(course):
    """The subject rows, the same in every file: ('main', group), ('sub', subject) or ('alone', subject)."""
    out = []
    for g in course.groups:
        if g.alone:
            out.append(("alone", g.subjects[0], g))
        else:
            out.append(("main", g, g))
            out += [("sub", s, g) for s in g.subjects]
    return out


def with_parts(template):
    names = {1: "", 2: " with A and B", 3: " with A, B and C"}
    return f"{template.questions} questions{names.get(template.parts, f' with {template.parts} parts')}"


# ---------------------------------------------------------------- 1. questions by subject
def questions_by_subject(course):
    wb = Workbook()
    ws = wb.active
    ws.title = "Questions by Subject"
    title(ws, f"{course.name}: Questions by Subject", course.data.get("about", "Lectures, plus exam and quiz papers"))
    for j, t in enumerate(["Subject", "Solved", "Unsolved (homework)", "Exam", "Total"], 1):
        cell(ws, 4, j, t, 12, True, align=CENTER if j > 1 else left(0), bg=HEAD)
    ws.row_dimensions[4].height = 34
    n, r, tops = counts(course), 5, []
    for kind, item, group in rows_of(course):
        if kind == "main":
            last = r + len(group.subjects)
            values = [f"=SUM({c}{r + 1}:{c}{last})" for c in "BCD"]
        else:
            k = n[item.name]
            values = [k["solved"], k["homework"], k["exam"]]
        big = kind != "sub"
        tops += [r] if big else []
        for j, v in enumerate([item.name, *values, f"=SUM(B{r}:D{r})"], 1):
            cell(ws, r, j, v, 12, big, align=CENTER if j > 1 else left(0 if big else 2), bg=MAIN if big else None)
        ws.row_dimensions[r].height = 24
        r += 1
    for j, v in enumerate(["Total"] + ["=" + "+".join(f"{c}{t}" for t in tops) for c in "BCDE"], 1):
        cell(ws, r, j, v, 13, True, align=CENTER if j > 1 else left(0), bg=HEAD)
    ws.row_dimensions[r].height = 24
    widths(ws, [36, 13, 16, 13, 13])
    page(ws, f"E{r}", "portrait")
    return finish(wb, course.file("questions by subject.xlsx"))


# ---------------------------------------------------------------- 2. priority of the subjects
def priority(course):
    n, rows = counts(course), rows_of(course)
    wb = Workbook()
    ws = wb.active
    ws.title = "Priority"
    pa = wb.create_sheet("Papers")
    weight, top, first = course.settings["lecture_weight"], 10, 11
    last = first + len(rows) - 1
    total = last + 1
    exams = [e for e in course.exams if e.name in course.full]
    free = max(10, len(exams) + 3)                               # some empty columns, so that a new exam can be added by hand
    T = len(course.templates)
    names = (["asked", "method", "could", "pages", "questions", "share", "estimate"] + [f"chance{t.no}" for t in course.templates]
             + ["sure", "kind", "copies", "sort"])
    col = {name: letter(2 + free + i) for i, name in enumerate(names)}
    end = letter(1 + free)                                       # last exam column
    title(pa, "Exam papers: what each full exam asked directly")
    for r, t in ((2, "A = asked directly.   M = only used as a method inside another question.   Empty = not in the exam.   x = not taught yet when the exam was set."),
                 (3, "To add an exam: write its name in the next empty yellow column, then mark each yellow row. The Priority sheet updates by itself, "
                     "except its “What to expect” text.")):
        cell(pa, r, 1, t, color="333333", align=Alignment(), border=False)
    asked = sum(sum(e in course.full for e in q.came) for q in course.Q)
    settings = [("Weight of the lectures, in exams", weight, "0")]
    settings += [(f"{t.name}: {'questions' if t.parts == 1 else 'parts'} in the final", t.places, "0") for t in course.templates]
    settings += [("Questions in an old exam, average", f"={asked}/{len(exams)}" if exams else 0, "0.0")]
    for r, (t, v, f) in enumerate(settings, 5):
        cell(pa, r, 1, t, align=Alignment(), border=False)
        cell(pa, r, 2, v, bold=True, color=BLUE, bg=INPUT, form=f)
    if 5 + len(settings) > top:
        raise ValueError("at most 3 templates")
    base = f"$B${6 + course.templates.index(min(course.templates, key=lambda t: t.places))}"
    heads = ["Subject"] + [e.title for e in exams] + [None] * (free - len(exams)) + [
        "Asked directly", "Used as a method", "Exams that could have it", "Lecture pages", "Lecture questions", "Lecture share", "Lecture estimate",
        *[f"Chance, {t.name}" for t in course.templates], "Sure it is in over half", "Kind", "Exact copies so far"]
    for j, t in enumerate(heads, 1):
        entry = 2 <= j <= 1 + free
        cell(pa, top, j, t, 10, True, BLUE if entry else "000000", CENTER if j > 1 else left(), INPUT if entry else HEAD)
    cell(pa, top, 2 + free + names.index("sort"), "Sort", 9, color="999999", border=False)
    pa.row_dimensions[top].height = 58
    mark = _marks(course, exams)
    for r, (kind, item, group) in enumerate(rows, first):
        main, big = kind == "main", kind != "sub"
        a, b = r + 1, r + len(group.subjects)
        cell(pa, r, 1, item.name, bold=big, align=left(1 if big else 3), bg=MAIN if big else None)
        for j in range(free):
            c = letter(2 + j)
            if main:
                cell(pa, r, 2 + j, f'=IF(COUNTIF({c}{a}:{c}{b},"A")>0,"A",IF(COUNTIF({c}{a}:{c}{b},"x")={b - a + 1},"x",""))')
            else:
                cell(pa, r, 2 + j, mark.get((exams[j].name, item.name)) if j < len(exams) else None, color=BLUE, bg=INPUT)
        area = f"$B{r}:${end}{r}"
        C = {k: f"{v}{r}" for k, v in col.items()}
        inside = lambda k: f"=SUM({col[k]}{a}:{col[k]}{b})"
        outside = kind != "main" and not (item.pages or item.lecture_questions)
        values = {
            "asked": f'=COUNTIF({area},"A")', "method": f'=COUNTIF({area},"M")', "could": f'=COUNTA($B${top}:${end}${top})-COUNTIF({area},"x")',
            "pages": inside("pages") if main else item.pages, "questions": inside("questions") if main else item.lecture_questions,
            "share": f"=({C['pages']}/{col['pages']}${total}+{C['questions']}/{col['questions']}${total})/2",
            "estimate": course.settings["outside_lectures"] if outside else f"=1-(1-{C['share']})^{base}",
            "sure": f'=IF({C["could"]}=0,"",1-BETADIST(0.5,MAX({C["asked"]}+$B$5*{C["estimate"]},0.001),MAX({C["could"]}-{C["asked"]}+$B$5*(1-{C["estimate"]}),0.001)))',
            "kind": f'=IF({C["could"]}=0,"Not tested yet",IF({C["could"]}<4,"Too few exams",IF({C["sure"]}>=0.9,"Fixed",IF({C["asked"]}/{C["could"]}>=0.3,"Rotating",'
                    f'IF({C["asked"]}>0,"Rare",IF({C["method"]}>0,"Method only","Not seen"))))))',
            "copies": inside("copies") if main else n[item.name]["copied"]}
        one = f"({C['asked']}+$B$5*{C['estimate']})/({C['could']}+$B$5)"
        for t in course.templates:
            values[f"chance{t.no}"] = f"={one}" if t.chances == 1 else f"=1-(1-{one})^($B${5 + t.no}/{base})"
        for name, v in values.items():
            typed = name in ("pages", "copies") and not main
            cell(pa, r, 2 + free + names.index(name), v, color=BLUE if typed else "000000", bg=MAIN if big else None,
                 form="0.0%" if name == "sure" else "0%" if name in ("share", "estimate") or name.startswith("chance") else None)
        if not main:
            cell(pa, r, 2 + free + names.index("sort"), f"={C['chance1']}-ROW()/1000000", 9, color="999999", border=False)
        pa.row_dimensions[r].height = 19
    tops = [r for r, (kind, *_) in enumerate(rows, first) if kind != "sub"]
    cell(pa, total, 1, "Total", bold=True, align=left())
    for k in ("pages", "questions"):
        cell(pa, total, 2 + free + names.index(k), "=" + "+".join(f"{col[k]}{t}" for t in tops), bold=True)
    choose = DataValidation(type="list", formula1='"A,M,x"', allow_blank=True)
    pa.add_data_validation(choose)
    for r, (kind, *_) in enumerate(rows, first):
        if kind != "main":
            choose.add(f"B{r}:{end}{r}")
    area = f"B{first}:{end}{last}"
    pa.conditional_formatting.add(area, CellIsRule(operator="equal", formula=['"A"'], fill=PatternFill("solid", bgColor="A6A6A6"), font=Font(bold=True)))
    pa.conditional_formatting.add(area, CellIsRule(operator="equal", formula=['"M"'], fill=PatternFill("solid", bgColor="EDEDED"), font=Font(color="808080")))
    widths(pa, [36] + [12] * len(exams) + [6] * (free - len(exams)) + [10.5] * (len(names) - 3) + [15, 10.5, 3])
    page(pa, f"{col['copies']}{total}", freeze=f"B{first}")
    # ---- the sheet to read
    title(ws, f"{course.name}: Chance of Each Subject in the Final", "Same names and same order as the Questions by Subject file")
    heads = ["Subject", "Solved", "Unsolved (homework)", "Exam", "Asked directly", *[f"Chance: {with_parts(t)}" for t in course.templates],
             "Kind", "Priority", "Copied so far", "Exact question", "Changed or new", "What to expect"]
    for j, t in enumerate(heads, 1):
        cell(ws, 4, j, t, bold=True, align=left() if j in (1, len(heads)) else CENTER, bg=HEAD)
    ws.row_dimensions[4].height = 48
    for r, (kind, item, group) in enumerate(rows, 5):
        P, main, big = r + first - 5, kind == "main", kind != "sub"
        C = {k: f"Papers!{v}{P}" for k, v in col.items()}
        k = n.get(item.name, {})
        number = [f"=SUM({c}{r + 1}:{c}{r + len(group.subjects)})" for c in "BCD"] if main else [k["solved"], k["homework"], k["exam"]]
        chance = [f'=IF({C[f"chance{t.no}"]}<0.025,"under 5%",MIN(0.95,ROUND({C[f"chance{t.no}"]}*20,0)/20))' for t in course.templates]
        e = letter(5 + T + 4)                                   # column of 'Exact question'
        values = [item.name, *number, f'=IF({C["could"]}=0,"–",{C["asked"]}&" of "&{C["could"]})', *chance, f"={C['kind']}",
                  None if main else f"=RANK({C['sort']},Papers!{col['sort']}${first}:{col['sort']}${last})",
                  f'=IF(D{r}=0,"–",{C["copies"]}&" of "&D{r})', f"=IF({C['questions']}=0,0,ROUND(({C['copies']}+1)/(D{r}+2)*20,0)/20)", f"=1-{e}{r}", item.expect]
        for j, v in enumerate(values, 1):
            words, strong = j in (1, len(values)), j in range(6, 6 + T) or j == 7 + T or j in (9 + T, 10 + T)
            cell(ws, r, j, v, 10 if j == len(values) else 11, (big and j < len(values)) or strong, align=left(1 if big or j > 1 else 3) if words else CENTER,
                 bg=MAIN if big else None, form="0%" if j in range(6, 6 + T) or j in (9 + T, 10 + T) else None)
        ws.row_dimensions[r].height = 22
    r = 5 + len(rows)
    tops = [k - first + 5 for k in tops]
    values = ["Total"] + ["=" + "+".join(f"{c}{t}" for t in tops) for c in "BCD"] + [None] * (3 + T)
    values += ["=(" + "+".join(f"Papers!{col['copies']}{t + first - 5}" for t in tops) + f')&" of "&D{r}', None, None, None]
    for j, v in enumerate(values, 1):
        cell(ws, r, j, v, 12, True, align=left() if j == 1 else CENTER, bg=HEAD)
    ws.row_dimensions[r].height = 22
    widths(ws, [32, 9, 13, 8, 11, *[12 if t.parts == 1 else 15 for t in course.templates], 15, 9, 10, 11, 11, 56])
    page(ws, f"{letter(len(heads))}{r}")
    return finish(wb, course.file("priority subjects.xlsx"))


def _marks(course, exams):
    """A, M or x for every exam and subject."""
    out = {}
    for e in exams:
        for s in course.subjects:
            if any(q.subject == s.name and e.name in q.came for q in course.Q):
                out[e.name, s.name] = "A"
            elif s.name in e.used:
                out[e.name, s.name] = "M"
            elif not course.could[e.name, s.name]:
                out[e.name, s.name] = "x"
    return out


# ---------------------------------------------------------------- 3. question bank
def bank(course):
    p, set_, Q = predict(course), course.settings, course.Q
    wb = Workbook()
    ws = wb.active
    ws.title = "Question Bank"
    fo, su, ma = wb.create_sheet("Forms"), wb.create_sheet("Subjects"), wb.create_sheet("Math")
    N, order = len(Q), {s.name: k for k, s in enumerate(course.subjects)}
    b0, b1, m0, m1 = 5, 4 + N, 6, 5 + N
    qb = "'Question Bank'!"
    # ---- the bank
    title(ws, f"{course.name}: Question Bank", "Same subject names and order as the Questions by Subject file")
    many = len(course.templates) > 1
    if many:
        ws["A3"] = "Final template:  " + ",  ".join(f"{t.no} = {with_parts(t)}" for t in course.templates)
        ws["A3"].font = font(size=11, bold=True)
        cell(ws, 3, 4, 1, 12, True, BLUE, CENTER, INPUT)
        choose = DataValidation(type="list", formula1='"' + ",".join(str(t.no) for t in course.templates) + '"', allow_blank=False)
        ws.add_data_validation(choose)
        choose.add("D3")
        ws.row_dimensions[3].height = 20
    heads = ["#", "Subject", "Question", "Answer", "Form no.", "Form", "Source", "Type", "Times in exams", "Came in", "Overall chance", "Exact as it is", "Changed numbers"]
    for j, t in enumerate(heads, 1):
        cell(ws, 4, j, t, bold=True, align=left() if j in (2, 3, 4, 6, 7, 10) else CENTER, bg=HEAD)
    ws.row_dimensions[4].height = 34
    kinds = {"solved": "Solved", "homework": "Unsolved", "exam": "Exam"}
    for q in Q:
        r, came = b0 + q.i, "; ".join(q.came)
        values = [q.no, q.subject, q.q, q.a, q.form, q.form_name, q.source, kinds[q.kind], len(q.came), came or None]
        values += [f"=INDEX(Math!${c}${m0}:${c}${m1},$A{r})" for c in "MNO"]
        for j, v in enumerate(values, 1):
            cell(ws, r, j, v, 10, j in (3, 11) or j == 9 and bool(q.came), align=left() if j in (2, 3, 4, 6, 7, 10) else CENTER,
                 bg=DARK if q.came else GREY if order[q.subject] % 2 else None, form="0.0%" if j > 10 else None)
        long = max(len(q.q) / 38, len(q.a) / 40, len(q.form_name) / 29, len(q.source) / 24, len(came) / 20)
        ws.row_dimensions[r].height = 18 if long <= 1 else 29 if long <= 2 else 42 if long <= 3 else 14 * (int(long) + 1)
    widths(ws, [5, 24, 42, 44, 7, 33, 27, 10, 9, 24, 10, 10, 11])
    ws.auto_filter.ref = f"A4:M{b1}"
    page(ws, f"M{b1}", tall=0, head=4, freeze="D5")
    # ---- the forms
    title(fo, f"{course.name}: Question Forms", "Questions with the same shape are one form. Each proof is its own form.")
    for j, t in enumerate(["Form no.", "Subject", "Form", "Questions in the bank", "From the lectures", "Times in exams"], 1):
        cell(fo, 4, j, t, bold=True, align=left() if j in (2, 3) else CENTER, bg=HEAD)
    fo.row_dimensions[4].height = 34
    for f, name in course.form_name.items():
        r, came, subject = 4 + f, sum(len(q.came) for q in course.of_form[f]), course.of_form[f][0].subject
        values = [f, subject, name, f"=COUNTIF({qb}$E${b0}:$E${b1},A{r})", f'=D{r}-COUNTIFS({qb}$E${b0}:$E${b1},A{r},{qb}$H${b0}:$H${b1},"Exam")',
                  f"=SUMIF({qb}$E${b0}:$E${b1},A{r},{qb}$I${b0}:$I${b1})"]
        for j, v in enumerate(values, 1):
            cell(fo, r, j, v, bold=j in (3, 6) and came > 0, align=left() if j in (2, 3) else CENTER, bg=DARK if came else GREY if order[subject] % 2 else None)
        fo.row_dimensions[r].height = 18
    r = 5 + len(course.form_name)
    for j, v in enumerate(["Total", None, None] + [f"=SUM({c}5:{c}{r - 1})" for c in "DEF"], 1):
        cell(fo, r, j, v, 12, True, bg=HEAD)
    widths(fo, [9, 28, 56, 14, 13, 13])
    page(fo, f"F{r}", "portrait", head=4, freeze="A5", tall=1 if r < 90 else 0)
    # ---- the numbers of the subjects
    title(su, "Subjects: the numbers the formula uses", "Blue = from the priority file or a setting. Black = calculated.")
    settings = [("Weight of the lectures, in exams", set_["lecture_weight"]), ("Homework counts as", set_["homework_weight"]),
                ("Weight for forms that never came", set_["form_start"]), ("Not copied, but the form was known", p.known), ("Not copied, new form", p.new),
                ("Not copied, repeat of another exam's own question", p.repeated)]
    for r, (t, v) in enumerate(settings, 4):
        cell(su, r, 1, t, align=Alignment(), border=False)
        cell(su, r, 2, v, bold=True, color=BLUE, bg=INPUT)
    chances = f"=CHOOSE({qb}$D$3,{','.join(f'{t.chances:g}' for t in course.templates)})" if many else 1
    for r, (t, v, f) in enumerate((("Chance that a changed question has a known form", "=(B7+1)/(B7+B8+B9+3)", "0.0%"),
                                   ("Chance that it repeats another exam's own question", "=(B9+1)/(B7+B8+B9+3)", "0.0%"),
                                   ("Chances for every subject in this template", chances, "0")), 4):
        su.merge_cells(start_row=r, end_row=r, start_column=4, end_column=8)
        cell(su, r, 4, t, align=Alignment(), border=False)
        cell(su, r, 9, v, bold=True, form=f)
    u0 = 12
    heads = ["Subject", "Exams that asked it", "Exams that could have it", "Lecture estimate", "Part of the subject", "Subject chance", "Exam questions", "Copied",
             "Copy rate", "Lecture questions, weighted", "Questions only from exams", "Forms"]
    for j, t in enumerate(heads, 1):
        cell(su, u0 - 1, j, t, bold=True, align=left() if j == 1 else CENTER, bg=HEAD)
    su.row_dimensions[u0 - 1].height = 50
    units = [u for u in course.units if u in p.unit]
    row, u1 = {u: u0 + i for i, u in enumerate(units)}, u0 + len(units) - 1
    m = lambda c: f"Math!${c}${m0}:${c}${m1}"
    fixed = [row[u] for u in units if u in course.fixed_units]
    for u, r in row.items():
        s, v = course.unit_subject[u], p.unit[u]
        chance = p.subject[s]
        twin = [row[o] for o in units if o != u and course.unit_subject[o] == s]
        part = 1 if not twin else f"=(G{r}+1)/(G{r}+G{twin[0]}+2)" if r in fixed else f"=1-E{twin[0]}"
        rate = (f"=({'+'.join(f'H{k}' for k in fixed)}+1)/({'+'.join(f'G{k}' for k in fixed)}+2)" if r in fixed else f"=IF(J{r}=0,0,(H{r}+1)/(G{r}+2))")
        values = [u, chance.k, chance.n, chance.L, part, f"=(B{r}+$B$4*D{r})/(C{r}+$B$4)*E{r}", f"=SUMIFS({m('E')},{m('B')},A{r})",
                  f'=G{r}-SUMIFS({m("E")},{m("B")},A{r},{m("D")},"Exam")', rate,
                  f'=COUNTIFS({m("B")},A{r},{m("D")},"Solved")+$B$5*COUNTIFS({m("B")},A{r},{m("D")},"Unsolved")', f'=COUNTIFS({m("B")},A{r},{m("D")},"Exam")',
                  f"=SUMPRODUCT(({m('B')}=A{r})/COUNTIFS({m('B')},{m('B')},{m('C')},{m('C')}))"]
        for j, x in enumerate(values, 1):
            cell(su, r, j, x, bold=j in (1, 6, 9), color=BLUE if j in (2, 3, 4) else "000000", align=left() if j == 1 else CENTER,
                 form="0.0%" if j in (4, 5, 6, 9) else "0" if j > 6 else None)
        su.row_dimensions[r].height = 19
    widths(su, [50, 12, 12, 11, 11, 11, 11, 9, 10, 13, 13, 8])
    page(su, f"L{u1}")
    # ---- one row of maths for every question
    title(ma, "Math: the formula for every question", "Exact = subject chance × copy rate × its share.   Overall = all exact and changed chances of the same form added together.   "
                                                      "Changed = overall − exact.")
    heads = ["#", "Subject", "Form no.", "Type", "Times in exams", "Subject chance", "Copy rate", "Its share of the subject", "Exact, one exam", "Share of its form",
             "Changed, its part", "Overall, one exam", "Overall chance", "Exact as it is", "Changed numbers"]
    for j, t in enumerate(heads, 1):
        cell(ma, 5, j, t, bold=True, align=left() if j == 2 else CENTER, bg=HEAD)
    ma.row_dimensions[5].height = 50
    for q in Q:
        r = m0 + q.i
        inbank = lambda c: f"INDEX({qb}${c}${b0}:${c}${b1},MATCH($A{r},{qb}$A${b0}:$A${b1},0))"
        insub = lambda c: f"INDEX(Subjects!${c}${u0}:${c}${u1},MATCH($B{r},Subjects!$A${u0}:$A${u1},0))"
        col = lambda c: f"${c}${m0}:${c}${m1}"
        values = [q.no, q.unit, f"={inbank('E')}", f"={inbank('H')}", f"={inbank('I')}", f"={insub('F')}", f"={insub('I')}",
                  f'=IF(D{r}="Exam",1/{insub("K")},IF(D{r}="Unsolved",Subjects!$B$5,1)/{insub("J")})',
                  f'=IF(D{r}="Exam",F{r}*(1-G{r})*Subjects!$I$5*H{r},F{r}*G{r}*H{r})',
                  f"=(SUMIFS({col('E')},{col('B')},B{r},{col('C')},C{r})+Subjects!$B$6/{insub('L')})/({insub('G')}+Subjects!$B$6)",
                  f"=F{r}*(1-G{r})*Subjects!$I$4*J{r}/COUNTIFS({col('B')},B{r},{col('C')},C{r})",
                  f"=SUMIF({col('C')},C{r},{col('I')})+SUMIF({col('C')},C{r},{col('K')})", f"=1-(1-L{r})^Subjects!$I$6", f"=1-(1-I{r})^Subjects!$I$6", f"=M{r}-N{r}"]
        for j, v in enumerate(values, 1):
            cell(ma, r, j, v, 10, j > 12, align=left() if j == 2 else CENTER, bg=GREY if order[q.subject] % 2 else None, form="0.0%" if j > 5 else None)
    widths(ma, [5, 28, 8, 10, 9, 10, 9, 11, 10, 10, 10, 10, 10, 10, 11])
    page(ma, f"O{m1}", tall=0, head=5, freeze="C6")
    return finish(wb, course.file("question bank.xlsx"))


# ---------------------------------------------------------------- 4. recipes for new questions
def examples(course, recipes):
    """One nice new question for every form: {form: (question, answer, number of the bank question)}. It looks like the question that came, if one came."""
    out = {}
    for f in recipes.make:
        r = random.Random(26 + f)
        best = {q.no for q in course.of_form[f] if q.came}
        found = []
        for _ in range(400):
            new = recipes.new(f, r)
            if recipes.nice(new.q):
                shape = lambda z: re.sub(r"\d+", "0", z)
                found.append((new.like not in best, -round(_ratio(shape(new.q), shape(course.Q[new.like - 1].q)), 2), len(found), new.q, new.a, new.like))
        out[f] = min(found)[3:] if found else (new.q, new.a, new.like)
    return out


def _ratio(a, b):
    import difflib
    return difflib.SequenceMatcher(None, a, b).ratio()


def recipe_sheet(course):
    recipes = Recipes(course)
    new = examples(course, recipes)
    wb = Workbook()
    ws = wb.active
    ws.title = "Recipes"
    title(ws, f"{course.name}: Recipes for New Questions", "Same subject names, order and form numbers as the Question Bank")
    for j, t in enumerate(["Form no.", "Subject", "Form", "Times in exams", "Question from the bank", "New question", "New answer", "Recipe"], 1):
        cell(ws, 4, j, t, bold=True, align=CENTER if j in (1, 4) else left(), bg=HEAD)
    ws.row_dimensions[4].height = 34
    order = {s.name: k for k, s in enumerate(course.subjects)}
    for f, name in course.form_name.items():
        qs = course.of_form[f]
        came, subject = sum(len(q.came) for q in qs), qs[0].subject
        if f in new:
            q, a, like = new[f]
            values = [f, subject, name, came, course.Q[like - 1].q, q, a, recipes.how(f)]
        else:
            old = next((q for q in qs if q.lecture), qs[0])
            same = f in course.fixed_forms
            values = [f, subject, name, came, old.q, "Stays exactly the same" if same else "No recipe yet", "Same answer" if same else "–",
                      f"{course.words['fixed'].capitalize()} don't change." if same else "–"]
        for j, v in enumerate(values, 1):
            cell(ws, 4 + f, j, v, 10, j == 6 and f in new or j == 4 and came > 0, "777777" if f not in new and j > 5 else "000000",
                 CENTER if j in (1, 4) else left(), DARK if came else GREY if order[subject] % 2 else None)
        long = max(len(str(v)) / w for v, w in zip(values[1:3] + values[4:], (21, 29, 33, 33, 36, 38)))
        ws.row_dimensions[4 + f].height = 18 if long <= 1 else 29 if long <= 2 else 41 if long <= 3 else 54 if long <= 4 else 14 * (int(long) + 1)
    widths(ws, [7, 23, 33, 9, 37, 37, 40, 42])
    last = 4 + len(course.form_name)
    ws.auto_filter.ref = f"A4:H{last}"
    page(ws, f"H{last}", tall=0, head=4, freeze="D5")
    return finish(wb, course.file("recipes.xlsx")), {q.replace(" ", "") for q, *_ in new.values()}


# ---------------------------------------------------------------- saving
def finish(wb, path):
    """Saves the file and lets LibreOffice work out the formulas, so that every viewer shows numbers."""
    wb.save(path)
    problems = work_out(path)
    if problems:
        raise ValueError(f"{os.path.basename(path)}: formula errors in {problems[:8]}")
    return path


def work_out(path):
    """Puts the calculated values into the file. Returns the cells with an error."""
    if not any("=" == str(c.value)[:1] for ws in load_workbook(path) for row in ws.iter_rows() for c in row if c.value is not None):
        return []
    with tempfile.TemporaryDirectory() as tmp:
        done = subprocess.run(["soffice", f"-env:UserInstallation=file://{tmp}/profile", "--headless", "--convert-to", "xlsx", "--outdir", f"{tmp}/out", path],
                              capture_output=True, text=True, timeout=240)
        copy = os.path.join(tmp, "out", os.path.basename(path))
        if not os.path.exists(copy):
            print("note: LibreOffice could not work out the formulas. They get their numbers when Excel opens the file.", done.stderr[-200:])
            return []
        values, bad = load_workbook(copy, data_only=True), []
        with zipfile.ZipFile(path) as z:
            files = {n: z.read(n) for n in z.namelist()}
        for k, ws in enumerate(load_workbook(path).worksheets, 1):
            got, name = values[ws.title], f"xl/worksheets/sheet{k}.xml"

            def put(m):
                place = re.search(r'r="([A-Z]+\d+)"', m[1])[1]
                v = got[place].value
                if isinstance(v, str) and v.startswith("#"):
                    bad.append(f"{ws.title}!{place} {v}")
                head = re.sub(r' t="[^"]*"', "", m[1])
                if v is None:
                    v = ""
                if isinstance(v, bool):
                    return f'<c{head} t="b">{m[2]}<v>{int(v)}</v></c>'
                if isinstance(v, (int, float)):
                    return f"<c{head}>{m[2]}<v>{v!r}</v></c>"
                return f'<c{head} t="str">{m[2]}<v>{escape(str(v))}</v></c>'

            text = files[name].decode("utf-8")
            files[name] = re.sub(r"<c([^>]*)>(<f>.*?</f>)<v ?/?>(?:</v>)?</c>", put, text, flags=re.S).encode("utf-8")
        with zipfile.ZipFile(path, "w", zipfile.ZIP_DEFLATED) as z:
            for n, data in files.items():
                z.writestr(n, data)
    return bad
