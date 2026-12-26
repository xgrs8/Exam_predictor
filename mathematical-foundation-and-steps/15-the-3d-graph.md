# 15. The 3D graph

<sub>[Back: What we found](14-what-we-found.md) | Page 15 of 16 | [Next: Use it for your own course](16-your-own-course.md)</sub>

The whole calculation is one picture: [index.html](../index.html). You can turn it, zoom, and click on everything.

[![The 3D graph turns, and the path to the most likely exam lights up](../preview.webp)](../index.html)

## How to open it

- **On your computer:** download [index.html](../index.html) and open it with a browser. It is one file, without any installation. It also works without internet, then only the letters look different.
- **As a web page:** switch on GitHub Pages for this repository (*Settings*, then *Pages*, then *Deploy from a branch*, `main` and `/ (root)`). Then it opens at <https://xgrs8.github.io/Exam_predictor/>. GitHub itself shows only the code of an HTML file.

## How to read it

Every line means "**goes into**". You read from left to right:

| Column | What it is | Page |
|---|---|---|
| Data | pages, lecture questions, mids, quizzes, the template | [1](01-the-idea.md), [2](02-counting-the-questions.md) |
| Chance | the formulas S, L, k and P | [4](04-the-chance-of-a-subject.md) |
| Subjects | 16 balls. A bigger ball has a bigger chance | [4](04-the-chance-of-a-subject.md) |
| Questions | 119 small balls, one for each question | [6](06-one-exact-question.md) |
| Forms | 62 forms with their Overall chance | [7](07-forms-and-new-numbers.md) |
| Places | how many places every main group gets, and the rules | [9](09-building-the-exam.md) |
| Final exam | Q1 to Q6, or 1A to 6B in Template 2 | [9](09-building-the-exam.md) |

The colors are the main groups: gold for first order equations, blue for Laplace, red for second order equations. Grey means data, formulas and rules, which belong to everybody.

## What you can do

- **Drag** to turn it, **scroll** or pinch to zoom.
- **Click a point.** The panel shows its formula with its real numbers and everything that goes in and out.
- **"Light up the path step by step"** shows how the exam grows, from the data to the last question.
- **Template 1 or 2** changes the exam at the end.
- **Search** for a subject, a form or a question.

## How it is made

The graph has 223 points and 481 lines. It is drawn on a normal canvas of the browser, without any library. The formulas are MathML, which every new browser can show. Before it was finished, a computer opened every point and calculated **every shown formula again** (952 of them), on a big screen and on a phone.

The whole code and all its data are inside [index.html](../index.html).

> **In short:** the graph is the whole repository in one picture. Click on Q1 and go backwards, and you see every number that brought it there.

---

[Back: What we found](14-what-we-found.md) | Page 15 of 16 | [Next: Use it for your own course](16-your-own-course.md)

<sub>This work was done by Ridha. It is under the [MIT License](../LICENSE), for all use cases.</sub>
