# How to read, count and write course.json

Everything in the end is built on this one file. The formulas can't repair a question that was missed or put into the wrong subject. Take the time that it needs.

1. [Read everything](#1-read-everything)
2. [What counts as one question](#2-what-counts-as-one-question)
3. [Solved, homework or exam](#3-solved-homework-or-exam)
4. [Subjects and main groups](#4-subjects-and-main-groups)
5. [Pages](#5-pages)
6. [Forms](#6-forms)
7. [The old exams](#7-the-old-exams)
8. [The size of a question](#8-the-size-of-a-question)
9. [The file, key by key](#9-the-file-key-by-key)
10. [How to type maths](#10-how-to-type-maths)
11. [Questions in words](#11-questions-in-words)
12. [The check line](#12-the-check-line)
13. [Before you go on](#13-before-you-go-on)

## 1. Read everything

`pages` makes one picture for every 6 slides (or 2 tall pages) and one for every photo, and prints the list. Look at every picture with the Read tool, in order: lectures first, then exams. The text files in `pages/` help to copy long questions, but formulas are often broken in them, and pages that are pictures have no text at all. The picture is right, the text is only a help.

Keep a running list while you read: page, subject, question, solved or homework. If the lectures are long, write the questions of each lecture into course.json as soon as that lecture is finished. Reading ten more pictures makes you forget details.

If something can't be read: read the neighbours, solve the question and see which number makes sense, and write in your notes what you assumed. Tell the user at the end.

## 2. What counts as one question

- Every separate task that a student could be asked: "Example 3", "H.W: find ...", one line of an exercise sheet, a proof that is done on the board, a definition that has to be written.
- An exercise with several independent lines (1, 2, 3, or a, b, c) is several questions.
- A question with parts that build on each other is one question. "Find y(x), then y(2)" is one.
- A rule that is only stated, a table, or a picture is no question. A **proof** or derivation that is shown step by step is a question, because exams ask for it.
- The same question on two pages (the text and later its solution) is one question. Give the page where it is solved.
- Old exams: the same rules. An exam question with A and B counts as two.

## 3. Solved, homework or exam

| `kind` | When |
|---|---|
| `solved` | the lecture shows the steps |
| `homework` | the lecture only asks it: H.W, exercise, sheet. A final answer without steps is still homework |
| `exam` | it is in an old exam and **not** in the lectures |

An exam question that is the same as a lecture question (same maths, same numbers; other words or another name of the variable don't matter) is **not** a new entry. Add the exam to `came` of the lecture question. This is how the copy rate is counted, so look for it on purpose: go through every exam question and compare it with all lecture questions of its subject.

## 4. Subjects and main groups

Make the list from the headings of the lectures, in the order in which they are taught, with their names. 10 to 20 subjects are good. A subject is one method or one kind of task: "Separable", "Integrating factor", "Convolution". Not too wide ("Differential equations") and not too small ("Separable with x²").

Join them into 2 to 6 **main groups** ("First order", "Laplace", "Second order"). The main groups get their own places in the exam, so they must be the big chapters of the course. If the course has one chapter only, make one group.

A subject belongs to what is **asked directly**. "Find L⁻¹{1/((s−1)(s+2))}" is a question about inverse Laplace, even if partial fractions are half of the work. This was a correction of the user: he wants to know what will be asked, not which methods are used inside.

A **step subject** is one that the course teaches, but that normally only helps inside other questions (partial fractions, basic integration). Give its group `"step": true`. It keeps its chance and its bank questions, but gets no place in the practice exams. A subject of the old exams that is not in the lectures at all is a step subject with 0 pages.

## 5. Pages

Count for every subject the pages that teach it: rules, explanations, examples, homework. One page belongs to one subject; if two share it, give it to the bigger one. Title pages, contents, general introductions, references and "thank you" pages belong to nobody. The sum of all subjects must not be larger than all pages (`check` tests it).

## 6. Forms

Two questions have the same form when a student solves them with the same steps and only the numbers are different.

- `y′ = f(x)·yⁿ` is one form: x²/y², x·y², x/y. 
- Completing the square and a squared factor are two forms of inverse Laplace, because the steps are different.
- An equation with `= e^(3x)` on the right and one with `= x²` on the right are two forms.
- Every proof, derivation, definition or explanation is a form of its own, with `"fixed": true` on the question. It can't get new numbers.
- Look at the old exams too: a new form there needs a form of its own.

2 to 6 questions in a form are normal, one is fine. If one form has more than about 10 questions, it is too wide. If nearly every question has its own form, they are too narrow, and then nothing can be predicted.

The name is short and shows the shape: `a y′ + b y = f(x)`, `N(s)/(s − a)³`, `Two machines`. It is used in all Excel files, so write it carefully.

## 7. The old exams

Every paper gets a short name that the user recognises (`Mid 2023`, `Quiz (sin at)`), and a kind:

- `final`: a final exam. It could ask everything, and it also shows the shape of the coming final.
- `mid`: a midterm. It could ask only what was taught before it. The script takes the last subject that any mid asked as the limit. If one mid was clearly earlier, set `"up_to": "<last subject taught before it>"`.
- `quiz`: one or two questions. It counts for the copy rates and forms, but not for "asked in 3 of 7 exams", because a quiz asks only one subject.

Two photos of the same paper are one exam. A repeat of a paper (same questions, other year) is two exams, because it was really asked twice. Two questions of one form in the same exam are two entries.

`used` is the list of subjects that this exam needed only as a step. It is shown in the priority file, and it changes no chance.

Solutions written by a student on an exam photo are a help, but not a proof: work out the answer yourself.

## 8. The size of a question

| `size` | Meaning | Example |
|---|---|---|
| 0 | one line, straight from the table | L{5} |
| 1 | short, a few lines | L{t cosh 2t} |
| 2 | a full question (this is the default) | y″ + 3y′ + 2y = eᵗ by Laplace |
| 3 | long | a system of two equations |

The size decides where a question may stand: places with the highest marks need size 2 or more, half questions size 1 or more. One-line questions never come alone.

## 9. The file, key by key

```json
{
 "course": "Engineering Mathematics I",
 "short": "Math 1",
 "about": "Lectures 1 to 8, plus exam and quiz papers",
 "words": {"fixed": "proofs", "numbers": "calculations"},
 "final": {"marks": 50, "templates": [
   {"name": "Template 1", "questions": 6, "answer": 5, "parts": 1, "marks": 10},
   {"name": "Template 2", "questions": 6, "answer": 5, "parts": 2, "marks": 5}]},
 "lectures": [{"name": "Lecture 1", "pages": 37}],
 "groups": [
   {"name": "First order D.E.", "short": "First order", "expect": "One in every exam.", "subjects": [
     {"name": "Separable", "pages": 3, "expect": "dy/dx = f(x)·g(y), like x²/y².", "say": "Solve the differential equation using the separable method:", "dydx": true}]},
   {"name": "Partial fractions", "pages": 7, "expect": "Normally a step.", "say": "Write as partial fractions:", "step": true}],
 "exams": [{"name": "Mid 2023", "kind": "mid", "label": "mid 2023", "title": "Mid 2023, typed", "used": ["Partial fractions"]}],
 "forms": {"N(s)/(s − a)³": {"say": "Find the inverse Laplace transform using partial fractions:"}},
 "questions": [
   {"subject": "Separable", "form": "y′ = f(x)·yⁿ", "kind": "solved", "from": "Lecture 1, p. 14", "q": "y′ = x y²", "a": "y = −1/(x²/2 + C)", "size": 1, "came": ["Mid 2023"]}]
}
```

| Key | What it is |
|---|---|
| `course`, `short` | full name, and the short one that starts every file name |
| `about` | one line under the title of the Excel file |
| `words` | how the fixed questions and the questions with numbers are called in this course: proofs / calculations, theory / calculations, ... |
| `final` | the format of the real final. Leave it out if nobody told you. `questions` are printed, `answer` are answered, `parts` is 2 for A and B, `marks` are the marks of one part. Optional `min_size` |
| `lectures` | every file with all its pages |
| `groups` | main groups with their subjects, in teaching order. A group with one subject can be written as one line, like Partial fractions above |
| `expect` | one short sentence for the priority file: what to expect from this subject, with a real example |
| `say` | the line above the question in the exam paper, in the words of the lectures and old exams. A form or a question can have its own `say` |
| `dydx` | true: print dy/dx and d²y/dx² in place of y′ and y″, if the lectures write it like this |
| `exams` | see part 7. `label` is the short name inside tables, `title` the long one |
| `from` | where it is: lecture and page. Not needed for `exam` |
| `q`, `a` | question and answer in plain maths, see part 10 |
| `came` | all exams that asked exactly this |
| `fixed` | true for proofs, definitions, theory |
| `tex` | LaTeX for the PDF, only if the plain text can't be read by the machine |
| `check` | a line that proves the answer, only if the machine can't read it by itself, see part 12 |
| `settings` | leave it out. It exists for experiments |

Work out the answer of **every** question, also of homework and exam questions. The answers are printed in the bank, and a wrong answer hurts a student more than a wrong chance.

## 10. How to type maths

The same text goes into the Excel files, the PDFs, the graph and the checks. So type it like this:

| Write | Not |
|---|---|
| `y″ + 3y′ + 2y = e^(2x),  y(0) = 1, y′(0) = 0` (comma and **two** spaces before the conditions, one space between them) | `y'' + 3y' ...` |
| `x²  x³  yⁿ  s⁻¹  e^(−2x)  eˣ  eᵗ` | `x^2  e^-2x` |
| `−` for minus | `-` |
| `3s/(s² + 4)`, `(4s + 5)/((s − 1)²(s + 2))` | a fraction without brackets |
| `√2  √(x + 1)  ∛x  ½  ¾` | `sqrt(2)` |
| `sin 2x  cos²x  tan⁻¹(s/3)  ln x  sinh at` | `sin(2*x)` |
| `L{t cosh 2t}`, `L⁻¹{1/(s² + 4)}`, `(D² + 3D){e^(2x)}` | |
| `∫ x eˣ dx`, `∫₀ᵗ sin 2u du` | |
| `(2x + y)dx + (x + 2y)dy = 0` | |
| `Prove that L{sin at} = a/(s² + a²)` | |
| `L⁻¹{1/(s(s + 3))} by convolution` (the method at the end, only if the question names it) | |
| `x′ − 2y = cos 2t,  y′ + 2x = sin 2t,  x(0) = 1, y(0) = 0` for a system | |

Constants of integration are A, B, C. An answer starts with its name if the question has one: `y = ...`, `x = ...,  y = ...`.

## 11. Questions in words

Many courses ask in sentences. Then `q` is simply the sentence with its numbers:

```json
{"subject": "Bayes", "form": "Two machines", "kind": "homework", "from": "Lecture 2, p. 12",
 "q": "Machine 1 makes 60% of the parts with 1% bad, machine 2 makes 40% with 3% bad. A part is bad. Find the probability that machine 2 made it.",
 "a": "2/3", "check": "near(0.4*0.03/(0.4*0.03 + 0.6*0.01), 2/3)"}
```

Maths inside a sentence can stand in a `tex` text between $ signs: `"tex": "Prove that $P(A \\cup B) = P(A) + P(B) - P(A \\cap B)$."`. If a question needs a picture (a circuit, a beam), describe the picture in the sentence so that the question is complete without it.

## 12. The check line

`check` tests every answer by machine. It understands differential equations, systems, Laplace transforms and their inverse, integrals, D-operators, exact equations and plain equalities. For everything else write one line of Python that must be True:

| Line | Tests |
|---|---|
| `near(12/4, 3)` | a number |
| `near(1 - 0.9**3, 0.271, 0.001)` | a rounded number, with the allowed error |
| `same("sin(x)**2", "(1 - cos(2*x))/2")` | two expressions are always equal |
| `ode("y1 + 2*y - x", "x/2 - 1/4 + C*exp(-2*x)")` | y solves the equation, `y1` is y′ and `y2` is y″ |
| `ode("y1 - y", "3*exp(x)", (0, 0, 3))` | also with y(0) = 3: (order, point, number) |
| `laplace("t*sin(t)", "2*s/(s**2 + 1)**2")` | a transform |
| `zero(diff(exp(2*x), x) - 2*exp(2*x))` | something is always 0 |

sympy names (`exp`, `sin`, `sqrt`, `diff`, `integrate`, `Matrix`, `Rational`, `pi` ...) and all single letters can be used. The check must work with the numbers of the **question**, not only repeat the answer, or it proves nothing.

## 13. Before you go on

- Run `check`. Fix every PROBLEM. Read every note.
- Compare the count with the lectures once more: open the picture sheets again and count the examples and homework lines of each lecture. The numbers must agree with what `check` prints. A second look finds a missed question nearly every time.
- Go through the exam questions once more: is each one really not in the lectures?
- Does every exam have all its questions?
- Are two of your forms really the same? Is one form really two?
