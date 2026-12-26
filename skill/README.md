# The skill

A *skill* is a folder that teaches Claude how to do one job. This one does everything in this repository for **any** course: it reads the lectures and old exams, counts, calculates, builds and solves the exams, tests them and draws the 3D graph.

- [exam-predictor.skill](exam-predictor.skill): the packed file. Add this one to Claude ([how](../learn/16-your-own-course.md)).
- [exam-predictor/](exam-predictor/): the same files, open to read.

## What is inside

| Part | What it is |
|---|---|
| [SKILL.md](exam-predictor/SKILL.md) | the ten steps, and how to talk to the user |
| [references/](exam-predictor/references/) | the exact rules: counting, formulas, exams, recipes, answers, team test, outputs |
| [examples/math1/](exam-predictor/examples/math1/) | this course as a complete example |
| [scripts/](exam-predictor/scripts/) | the program |
| [assets/graph.html](exam-predictor/assets/graph.html) | the page of the 3D graph |

## The scripts

Only `run.py` is called. It uses the others.

| Script | Its job | Page |
|---|---|---|
| [run.py](exam-predictor/scripts/run.py) | the one door to all steps | [16](../learn/16-your-own-course.md) |
| [pages.py](exam-predictor/scripts/pages.py) | makes PDFs and photos easy to read | [2](../learn/02-counting-the-questions.md) |
| [course.py](exam-predictor/scripts/course.py) | reads `course.json`, the one data file of a course | [2](../learn/02-counting-the-questions.md) |
| [model.py](exam-predictor/scripts/model.py) | **all formulas**, 110 lines | [4](../learn/04-the-chance-of-a-subject.md) to [8](../learn/08-two-templates.md) |
| [exams.py](exam-predictor/scripts/exams.py) | chooses the questions of the exams | [9](../learn/09-building-the-exam.md) |
| [writing.py](exam-predictor/scripts/writing.py) | writes clean maths for new questions | [10](../learn/10-new-questions.md) |
| [plain.py](exam-predictor/scripts/plain.py) | reads typed maths like `y″ + 3y′ = e^(2x)` | [10](../learn/10-new-questions.md) |
| [checks.py](exam-predictor/scripts/checks.py) | tests every answer | [10](../learn/10-new-questions.md), [11](../learn/11-the-answers.md) |
| [sheets.py](exam-predictor/scripts/sheets.py) | the Excel files | |
| [papers.py](exam-predictor/scripts/papers.py) | the exam and answer PDFs | [11](../learn/11-the-answers.md) |
| [strength.py](exam-predictor/scripts/strength.py) | hides every old exam once | [12](../learn/12-how-good-is-it.md) |
| [team.py](exam-predictor/scripts/team.py), [team_sheet.py](exam-predictor/scripts/team_sheet.py) | the test with agents | [13](../learn/13-the-haiku-test.md) |
| [graph.py](exam-predictor/scripts/graph.py), [check_graph.py](exam-predictor/scripts/check_graph.py), [film.py](exam-predictor/scripts/film.py) | the 3D graph, its check and its moving preview | [15](../learn/15-the-3d-graph.md) |

To see that everything works on your computer:

```bash
python skill/exam-predictor/scripts/run.py selftest
```

It calculates the whole example course again and compares it with the saved numbers.
