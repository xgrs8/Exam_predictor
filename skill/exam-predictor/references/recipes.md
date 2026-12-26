# How to write recipes.py

A recipe is one short Python function for one form. It gets random numbers and gives back a new question with its answer. It works **backwards**: choose a clean answer first, then calculate the question from it. If you choose the question first, most answers become ugly, and no teacher asks such a question.

Example, partial fractions with two different factors: choose the roots 1 and −2 and the constants A = 3 and B = 2 first. Then 3/(s − 1) + 2/(s + 2) = (5s + 4)/((s − 1)(s + 2)) = (5s + 4)/(s² + s − 2). The question is the right side, and the answer 3eᵗ + 2e^(−2t) is clean by construction.

## The file

```python
"""The recipes of <course>."""
from fractions import Fraction
from writing import *


def two_factors(r):
    """Choose the roots and the constants A and B first, then add the two fractions to get the question."""
    a, b = two_roots(r, -5, 5)                            # two different whole numbers, no 0
    while True:
        A, B = r.choice([-3, -2, -1, 1, 2, 3, 4]), r.choice([-3, -2, -1, 1, 2, 3, 4])
        if A + B > 0:                                     # the top starts with a positive number, like in the lectures
            break
    top = plus(scaled(A, [1, -b]), scaled(B, [1, -a]))
    bottom = times([1, -a], [1, -b])
    question = inverse(over(poly(top, "s"), poly(bottom, "s")))
    return question, terms([(A, expo(a)), (B, expo(b))]), 68      # 68: the bank question that it imitates


RECIPES = {
    "N(s)/((s − a)(s − b)…), different factors": two_factors,
}
```

- The key in `RECIPES` is the name of the form, exactly as in course.json.
- `r` is `random.Random`. Use only `r` for random numbers, so that the same seed gives the same exam.
- The first line under the name is the recipe in one sentence. It is printed in the recipe file, so write it for a student: "Choose y first, then differentiate it to get f(x)."
- Return `(question, answer, number)` or `(question, answer, number, size)`. The number is the `no` of a bank question **of the same form**. Give the size only if some of the new questions are shorter or longer than the form normally is.
- Proofs, definitions and theory (`"fixed": true`) get no recipe. They never change.

Use `examples/math1/recipes.py` as a shelf: separable, integrating factor, Bernoulli, exact, all kinds of partial fractions, Laplace and its inverse, convolution, systems, second order with all right sides, D-operator. Copy a function when the form is the same, and change the name of the form and the number of the bank question.

## The writing helpers

They print clean plain maths, without `1x`, `+ −3` or `0y`.

| Call | Gives |
|---|---|
| `terms([(2, "x"), (-1, "y"), (3, "")])` | 2x − y + 3 |
| `terms([(1, None, "s²"), (2, None, "s")])` | 1/s² + 2/s |
| `poly([1, -5, 6], "s")` | s² − 5s + 6 |
| `factor("s", 3, 2)` | (s − 3)² |
| `expo(-2)`, `expo(1, "x")` | e^(−2t), eˣ |
| `power(3, "x")`, `angle(2, "x")` | x³, 2x |
| `over("3s", "s² + 4")` | 3s/(s² + 4). `several=True` puts brackets around a product |
| `inverse("1/s²")` | L⁻¹{1/s²} |
| `left_side(3, 2)` | y″ + 3y′ + 2y |
| `start(1, 0)` | ",  y(0) = 1, y′(0) = 0" |
| `minus(-3)` | −3 with a real minus sign |
| `two_roots(r)`, `from_roots(a, b)` | two different whole numbers; b and c of m² + bm + c |
| `times(p, q)`, `plus(p, q)`, `scaled(k, p)` | polynomials as lists of numbers, highest power first |

## Rules

1. **Nothing new.** The new question can be solved with the same steps as the bank questions of its form. No new function, no new method, no third factor if the bank has two. The user asked about this twice, because a practice exam with foreign questions is worse than none.
2. **Numbers like the lecture's numbers.** Whole numbers up to about 6, simple fractions only if the lecture has them.
3. **At least about 20 different questions**, better some hundred.
4. **Both variants if both came:** with and without starting values, sin and cos.
5. No special case by accident: two equal roots in a form with different roots, a constant 0 that removes half of the question, a top and bottom that cancel. Use `while` or a list of allowed values.
6. **Same text shape as the bank questions.** If the lecture writes the bottom as s² + 5s + 6, the new question does not write (s + 2)(s + 3). The script compares them without their numbers and prefers the ones that are at least 90% alike.

## The test

`recipes` makes 500 questions with every recipe, solves each one again **from the printed text** and compares. Then it changes one number in some answers and looks if the check notices. All must be right, and all changed answers must be found. (With rounded answers a change in the last digit can stay unnoticed. That is fine.)

If the machine can't read a kind of question (a question in words, statistics, circuits), write a function in recipes.py. It gets the form, the question and the answer as text, and says True or False:

```python
import re

def check(form, q, a):
    x = [float(z) for z in re.findall(r"\d+(?:\.\d+)?", q)]          # the numbers in the question
    y = [float(z) for z in re.findall(r"\d+(?:\.\d+)?", a)]
    if form == "At least one of n":
        return abs(1 - (1 - x[0] / 100) ** x[1] - y[0]) < 1e-3
    return None                                                      # None: I can't test this one
```

It must calculate from the numbers in the question, in another way than the recipe does it. If it only repeats the recipe, it can't find a mistake.

An optional `nice(q)` returns False for questions that are right but not good enough to be shown as the example of their form, for example one where both starting values are 0.

## When a recipe is not possible

Some forms can't get new numbers in a sensible way (a question about a given picture or table). Leave the form out of `RECIPES`. Then it can only come as an exact question, `recipes` prints a note, and you tell the user in one line.
