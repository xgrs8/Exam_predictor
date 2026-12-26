# How to write answers.json

Every question of every practice exam gets a worked answer. The student compares it with his lecture, so it has to look like the lecture: the same method, the same order of steps, the same names and letters. Look at a solved example of the form in the picture sheets before you write. Never use a shortcut or a method that the lectures don't have, even if it is faster.

## The format

```json
{
 "1": {
  "Q1": {
   "put": {"y": "e^(−x)(x + 1)", "C": "1"},
   "steps": [
    {"say": "Integrating factor:", "tex": "IF = e^{\\int 1\\,dx} = e^{x}"},
    {"say": "Multiply by the IF and integrate:", "tex": "e^{x}y = \\int e^{x}e^{-x}\\,dx = x + C", "check": "zero(exp(x)*exp(-x) - 1)"},
    ["Divide by $e^{x}$:", "y = e^(−x)(x + C)"],
    ["Use $y(0) = 1$:", "1 = 0 + C"],
    {"say": "", "final": "e^(−x)(x + 1)"}
   ]
  }
 }
}
```

The first key is the number of the exam, as `exams` printed it: "1" is the most likely exam of the first template, "2" its random exam, "3" and "4" the same for the second template. The names of the questions are Q1, Q2, ... or Q1A, Q1B, Q2A, ... in a template with two parts.

`put` holds the real values of the letters in the steps: the finished y, the constants. The check puts them in, so that a line like `y = e^(−x)(x + C)` can be tested. `y′` and `y″` are calculated from `y`. For a Laplace solution put the finished `Y`.

A step has words on the left and maths on the right. There are five kinds:

| Step | Use it for |
|---|---|
| `["words", "plain maths"]` | the normal line. Every sign "=" in it is tested by machine |
| `{"say": "...", "tex": "...", "check": "..."}` | a line that needs LaTeX (integrals, limits, arrows). `check` is one line or a list of lines, in the language of part 12 of `course-file.md` |
| `{"say": "Find the constants:", "cases": [["s = 2", "3 = A", ""], ["s²", "0 = A + B", "B = −3"]]}` | several small lines: where, the equation, the result |
| `{"say": "...", "text": "..."}` | a sentence, for explanations and theory. Maths stands between $ signs |
| `{"say": "...", "final": "...", "name": "f(t)"}` | the last line, printed in a box. It must be the answer of the question. `name` is what stands before the "=" |
A system has one `final` for x and one for y, each with its `name`. The words of every step can contain maths between $ signs.

## How much to write

- As many lines as a good student writes in the exam: 4 to 9 steps for a full question, 2 to 4 for half a question.
- Every line follows from the one before. If a step needs a rule from the lecture, name it: `"Shifting rule:"` or `"By parts, with $u = x$:"`.
- For partial fractions show how each constant is found.
- Proofs: write the proof of the lecture, line by line. A proof needs no `final`. Put its result into a box yourself: `"tex": "\\boxed{\\,= \\frac{1}{s-a}\\,}"`.
- One line must fit on the page (about 75 signs of maths). `answers` tells which lines are too wide. Split them.

## The check

`answers` tests every line that it can read, the own checks, and that the boxed line is the answer of the question. It prints how many lines it could not read. For those the machine can't help you, so read them twice yourself, or give them a `check`.

A line that is "not true" usually has one of these reasons: a real mistake, a missing value in `put`, or a letter with two meanings (C as a constant and as a partial fraction). In the last case rename one of them.

## Look at the pages

Open the answer PDF as pictures and look at every page once: is anything cut off, too small, or printed over something else? Does each answer start with the same question as in the exam?
