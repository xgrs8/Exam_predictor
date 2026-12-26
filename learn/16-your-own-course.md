# 16. Use it for your own course

<sub>[Back: The 3D graph](15-the-3d-graph.md) | Page 16 of 16 | [Next: all formulas on one page](formulas-on-one-page.md)</sub>

You need the lectures of a course and some old exams (finals, mids, quizzes). Photos are fine.

## The easy way: give it to Claude

The folder [skill/](../skill/) holds a *skill*: a package that teaches Claude to do this whole project alone.

1. Download [exam-predictor.skill](../skill/exam-predictor.skill). It is a ZIP file with another ending.
2. Add it in Claude under *Customize*, *Skills*, *+*, *Create skill*, *Upload a skill*. Claude needs code execution for it. If your Claude looks different, [this help page](https://support.claude.com/en/articles/12512180) shows the current way.
3. Start a new chat, attach the lectures and the old exams, and write for example: *"Here are my lectures and old exams of Electronics I. Predict my final."*

Claude then reads every page, counts, calculates, builds the exams, solves them, tests everything and sends you the files. It asks nothing in between.

## What you get

| File | What is inside |
|---|---|
| Questions by subject | how many solved, homework and exam questions every subject has |
| Priority subjects | the chance of every subject |
| Question bank | every question with its answer and its Exact, Changed and Overall chance |
| Recipes | how to make new questions of every form |
| Practice exams | the most likely and a random exam for every template |
| Answers | everything solved the way your lectures do it |
| Team test | the test with 20 small agents |
| 3D graph | the whole calculation to turn and click |

## The hard way: do it yourself with Python

The scripts work without Claude too. You write the three files that a person (or Claude) has to write, and the scripts do the rest.

```bash
pip install sympy openpyxl numpy scipy pillow latex2mathml playwright
S=skill/exam-predictor/scripts/run.py

python $S selftest              # Math 1 must give its numbers again
python $S pages   my-course lecture1.pdf lecture2.pdf exam1.jpg
python $S check   my-course     # after you wrote my-course/course.json
python $S predict my-course     # all chances
python $S tables  my-course     # three Excel files
python $S recipes my-course     # after you wrote my-course/recipes.py
python $S exams   my-course     # the practice exams
python $S answers my-course     # after you wrote my-course/answers.json
python $S strength my-course    # how good is it?
python $S graph   my-course     # the 3D graph
```

(On Windows, write the path of `run.py` in place of `$S`.)

You also need LibreOffice (for the Excel values), `pdflatex` (for the PDFs) and poppler (`pdftotext`, `pdftoppm`).

| You write | How | Example |
|---|---|---|
| `course.json`: all subjects, exams and questions | [course-file.md](../skill/exam-predictor/references/course-file.md) | [course.json](../skill/exam-predictor/examples/math1/course.json) |
| `recipes.py`: one small function for every form | [recipes.md](../skill/exam-predictor/references/recipes.md) | [recipes.py](../skill/exam-predictor/examples/math1/recipes.py) |
| `answers.json`: the worked answers | [answers.md](../skill/exam-predictor/references/answers.md) | [answers.json](../skill/exam-predictor/examples/math1/answers.json) |

## Before you trust it

- **Count carefully.** Everything comes from the count. Look at every page twice.
- **More old exams, better chances.** With fewer than 3 full exams there is no honest test.
- **A new teacher is a new course.**
- It was tested on one real course, this one, and on one small made-up course with questions in words. In your course something can be different, so look at the results with your own eyes.
- Use old exams only. If somebody offers you the real coming exam, that is cheating, not predicting.

> **In short:** give the skill and your files to Claude, or write three files yourself and run the scripts.

---

[Back: The 3D graph](15-the-3d-graph.md) | Page 16 of 16 | [Next: all formulas on one page](formulas-on-one-page.md)
