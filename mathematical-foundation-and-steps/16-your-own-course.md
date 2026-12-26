# 16. Use it for your own course

<sub>[Back: The 3D graph](15-the-3d-graph.md) | Page 16 of 16 | [Next: all formulas on one page](formulas-on-one-page.md)</sub>

You need the lectures of a course and some old exams (finals, mids, quizzes). Photos are fine. The work is the same as on the pages before, only with your own numbers.

## Step by step

| Step | What you do | Page |
|---|---|---|
| 1 | Write down every question of the lectures: subject, solved or homework | [2](02-counting-the-questions.md) |
| 2 | Write down every exam question, and mark the ones that are copies | [2](02-counting-the-questions.md) |
| 3 | Count the lecture pages of every subject | [4](04-the-chance-of-a-subject.md) |
| 4 | Calculate S, L and P for every subject | [4](04-the-chance-of-a-subject.md) |
| 5 | Calculate the copy rate C | [5](05-the-copy-rate.md) |
| 6 | Put questions with the same shape into one form | [7](07-forms-and-new-numbers.md) |
| 7 | Calculate Exact, Changed and Overall | [6](06-one-exact-question.md), [7](07-forms-and-new-numbers.md) |
| 8 | Choose the questions of the exam, place by place | [9](09-building-the-exam.md) |
| 9 | Hide each old exam once and look how good you are | [12](12-how-good-is-it.md) |

All formulas are together on [one page](formulas-on-one-page.md), and the [Excel files](../results/) show how the tables can look.

## Let Python calculate

You don't have to calculate by hand. All formulas are in [model.py](../tests/model.py), and it needs nothing but Python. Copy [math1.json](../tests/math1.json), put your own subjects, exams and questions into it, and run this in the main folder:

```python
import json, sys
sys.path.insert(0, "tests")
from course import Course
from model import predict

with open("tests/math1.json", encoding="utf-8") as file:
    course = Course(json.load(file))
result = predict(course)

for name, subject in result.subject.items():
    print(f"{name:28s} {100 * subject.P:5.1f}%")
```

It prints the chance P of every subject. `result.exact` holds the Exact chance of every question, and `result.form` the Overall chance of every form.

## Before you trust it

- **Count carefully.** Everything comes from the count. Look at every page twice.
- **More old exams, better chances.** With fewer than 3 full exams there is no honest test.
- **A new teacher is a new course.**
- It was tested on one real course, this one. In your course something can be different, so look at the results with your own eyes.
- Use old exams only. If somebody offers you the real coming exam, that is cheating, not predicting.

> **In short:** count, put your numbers into the formulas, and test the result on your old exams.

---

[Back: The 3D graph](15-the-3d-graph.md) | Page 16 of 16 | [Next: all formulas on one page](formulas-on-one-page.md)

<sub>This work was done by Ridha. It is under the [MIT License](../LICENSE), for all use cases.</sub>
