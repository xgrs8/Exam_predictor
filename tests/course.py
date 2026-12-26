# This work was done by Ridha. It is under the MIT License, for all use cases.
"""Reads math1.json, the one data file of a course, and gives every other script the same view of it.

math1.json is a complete example of the format.
"""
import json
import os
import re
from collections import Counter
from types import SimpleNamespace as Box

KINDS = ("solved", "homework", "exam")
SETTINGS = {
    "lecture_weight": 2,       # the lectures count like this many old exams
    "homework_weight": 2,      # a homework question counts like this many solved ones
    "form_start": 10,          # a small start for forms that never came
    "outside_lectures": 0.01,  # lecture estimate of a subject that is not in the lectures
    "exact_from": 0.5,         # from this copy rate on, the exam takes the exact question
}
TEMPLATES = [                  # the usual final at the owner's college, used when nobody says otherwise
    {"name": "Template 1", "questions": 6, "answer": 5, "parts": 1, "marks": 10},
    {"name": "Template 2", "questions": 6, "answer": 5, "parts": 2, "marks": 5},
]


class CourseError(Exception):
    """Something in course.json is missing or does not fit together."""


class Course:
    def __init__(self, data, folder="."):
        self.data, self.folder = data, folder
        self.name = data["course"]
        self.short = data.get("short", self.name)
        self.settings = {**SETTINGS, **data.get("settings", {})}
        self.words = {"fixed": "proofs", "numbers": "calculations", **data.get("words", {})}
        self._subjects(data["groups"])
        self._exams(data.get("exams", []))
        self._questions(data["questions"])
        self._templates(data.get("final", {}))

    @classmethod
    def load(cls, folder):
        path = folder if folder.endswith(".json") else os.path.join(folder, "course.json")
        with open(path, encoding="utf-8") as f:
            return cls(json.load(f), os.path.dirname(path) or ".")

    def path(self, *parts):
        """A file inside the work folder."""
        full = os.path.join(self.folder, *parts)
        os.makedirs(os.path.dirname(full) or ".", exist_ok=True)
        return full

    def file(self, title):
        """A finished file for the user, like 'Math 1 question bank.xlsx'."""
        return self.path("out", f"{self.short} {title}")

    # ---------------------------------------------------------------- parts of the file
    def _subjects(self, groups):
        self.groups, self.subjects, self.by_name = [], [], {}
        for g in groups:
            inside = g.get("subjects") or [{k: v for k, v in g.items() if k != "subjects"}]
            group = Box(name=g["name"], short=g.get("short", g["name"]), step=g.get("step", False), expect=g.get("expect", ""), subjects=[],
                        alone=not g.get("subjects"))
            for s in inside:
                subject = Box(name=s["name"], group=group, step=group.step, pages=s.get("pages", 0), expect=s.get("expect", ""),
                              say=s.get("say", ""), dydx=s.get("dydx", False), lecture_questions=0)
                if subject.name in self.by_name:
                    raise CourseError(f"the subject '{subject.name}' is there twice")
                self.by_name[subject.name] = subject
                group.subjects.append(subject)
                self.subjects.append(subject)
            self.groups.append(group)
        self.pages = sum(s.pages for s in self.subjects)

    def _exams(self, exams):
        self.exams = []
        for e in exams:
            if e.get("kind") not in ("final", "mid", "quiz"):
                raise CourseError(f"exam '{e.get('name')}': kind must be final, mid or quiz")
            self.exams.append(Box(name=e["name"], kind=e["kind"], title=e.get("title", e["name"]), label=e.get("label", e["name"]),
                                  used=e.get("used", []), up_to=e.get("up_to")))
        self.exam_names = [e.name for e in self.exams]
        if len(set(self.exam_names)) < len(self.exam_names):
            raise CourseError("two exams have the same name")
        self.full = [e.name for e in self.exams if e.kind != "quiz"]     # exams that ask about the whole course so far
        self.finals = [e.name for e in self.exams if e.kind == "final"]

    def _questions(self, questions):
        self.Q, self.forms = [], {}
        for i, q in enumerate(questions):
            where = f"question {i + 1} ({str(q.get('q'))[:40]})"
            for key in ("subject", "form", "kind", "q"):
                if not q.get(key):
                    raise CourseError(f"{where}: '{key}' is missing")
            if q["subject"] not in self.by_name:
                raise CourseError(f"{where}: there is no subject '{q['subject']}'")
            if q["kind"] not in KINDS:
                raise CourseError(f"{where}: kind must be solved, homework or exam")
            came = q.get("came", [])
            for e in came:
                if e not in self.exam_names:
                    raise CourseError(f"{where}: there is no exam '{e}'")
            if q["kind"] == "exam" and not came:
                raise CourseError(f"{where}: an exam question needs 'came'")
            form = self.forms.setdefault(q["form"], len(self.forms) + 1)
            self.Q.append(Box(i=i, no=i + 1, subject=q["subject"], form=form, form_name=q["form"], kind=q["kind"], lecture=q["kind"] != "exam",
                              homework=q["kind"] == "homework", source=q.get("from", "Exam"), q=q["q"], a=q.get("a", ""), size=q.get("size", 2),
                              came=came, fixed=q.get("fixed", False), tex=q.get("tex"), check=q.get("check"), say=q.get("say")))
        self.form_name = {i: f for f, i in self.forms.items()}
        self.of_form = {i: [q for q in self.Q if q.form == i] for i in self.form_name}
        self.fixed_forms = {i for i, qs in self.of_form.items() if all(q.fixed for q in qs)}
        info = self.data.get("forms", {})
        self.form_say = {self.forms[f]: v.get("say", "") for f, v in info.items() if f in self.forms}
        self.form_how = {self.forms[f]: v.get("how", "") for f, v in info.items() if f in self.forms}
        for s in self.subjects:
            s.lecture_questions = sum(q.subject == s.name and q.lecture for q in self.Q)
        self.lecture_total = sum(q.lecture for q in self.Q)
        # a subject with calculations and with proofs is counted in two units, because exams copy proofs much more often
        mixed = {s.name for s in self.subjects if len({q.fixed for q in self.Q if q.subject == s.name}) == 2}
        for q in self.Q:
            q.unit = q.subject if q.subject not in mixed else f"{q.subject} ({self.words['fixed' if q.fixed else 'numbers']})"
        self.units, self.unit_subject, self.fixed_units = [], {}, set()
        for q in self.Q:
            if q.unit not in self.unit_subject:
                self.units.append(q.unit)
                self.unit_subject[q.unit] = q.subject
                if q.fixed:
                    self.fixed_units.add(q.unit)
        # which old exams could ask a subject: a final could ask all, a mid only what was taught before it
        order = {s.name: k for k, s in enumerate(self.subjects)}
        mids = {e.name for e in self.exams if e.kind == "mid"}
        in_lectures = lambda s: s.pages or s.lecture_questions
        reached = max([order[q.subject] for q in self.Q if set(q.came) & mids and in_lectures(self.by_name[q.subject])], default=-1)
        self.could = {}
        for e in self.exams:
            last = len(order) if e.kind == "final" else order[e.up_to] if e.up_to else reached
            for s in self.subjects:
                self.could[e.name, s.name] = order[s.name] <= last or not in_lectures(s)

    def _templates(self, final):
        self.given = "templates" in final
        self.templates = []
        for k, t in enumerate(final.get("templates", TEMPLATES)):
            parts = t.get("parts", 1)
            self.templates.append(Box(no=k + 1, name=t.get("name", f"Template {k + 1}"), questions=t["questions"], answer=t.get("answer", t["questions"]),
                                      parts=parts, marks=t["marks"], places=t["questions"] * parts, need=t.get("min_size")))
        most = max(t.marks for t in self.templates)
        self.base = min(t.places for t in self.templates)          # the lecture estimate is for an exam of this size
        for t in self.templates:
            t.chances = t.places / self.base                       # Template 2 has twice as many places, so every chance counts twice
            t.need = t.need if t.need is not None else 2 if t.marks == most else 1
        self.marks = final.get("marks", self.templates[0].answer * self.templates[0].parts * self.templates[0].marks)

    # ---------------------------------------------------------------- small helpers
    def base_of(self, unit):
        return self.unit_subject[unit]

    def short_unit(self, unit):
        return self.unit_subject[unit]

    def part_name(self, template, k):
        """Name of place k (0, 1, 2...) in an exam: Q1, Q2 or 1A, 1B."""
        if template.parts == 1:
            return f"Q{k + 1}"
        return f"Q{k // template.parts + 1}{'ABCDEFGH'[k % template.parts]}"

    def blocks(self):
        """The main groups that get their own places in the exam, and the ones that are only steps."""
        return [g for g in self.groups if not g.step], [g for g in self.groups if g.step]


def core(q):
    """The maths of a question without the method, so 'F by convolution' and 'F by the integral rule' are the same maths."""
    return re.sub(r" by [a-z ]+$", "", q).replace(" ", "")


def counts(course):
    """Solved, homework and exam questions of every subject. An exam question counts once for every exam that asked it."""
    out = {s.name: Counter() for s in course.subjects}
    for q in course.Q:
        out[q.subject]["solved"] += q.kind == "solved"
        out[q.subject]["homework"] += q.kind == "homework"
        out[q.subject]["exam"] += len(q.came)
        out[q.subject]["copied"] += len(q.came) if q.lecture else 0
    return out
