# 10. New questions with clean answers

<sub>[Back: Building the most likely exam](09-building-the-exam.md) | Page 10 of 16 | [Next: The answers, the lecture way](11-the-answers.md)</sub>

19 of our 36 exam questions have new numbers. You can't just change a number, because then most answers become ugly. Try it: L⁻¹{(s + 1)/(s² − 7s + 6)} has a nice answer, but with 5 in place of 6 at the end the roots are full of √29.

## The trick: go backwards

Choose the **answer** first. Then calculate the question from it.

**Example 1, inverse Laplace with two factors.**

1. Choose clean roots and numbers: roots 1 and −2, numbers 3 and 2.
2. So the answer will be 3eᵗ + 2e^(−2t).
3. In the s-world this is 3/(s − 1) + 2/(s + 2).
4. Add the two fractions: (3(s + 2) + 2(s − 1))/((s − 1)(s + 2)) = (5s + 4)/(s² + s − 2).
5. The question is: **find L⁻¹{(5s + 4)/(s² + s − 2)}**. Nobody sees that it was made backwards.

**Example 2, a separable equation.**

1. Choose a clean y: y = 1/(4 − 2x²).
2. Then y′ = 4x/(4 − 2x²)² = 4x·y².
3. At x = 0 it is y = 1/4.
4. The question is: **solve y′ = 4x y², y(0) = 1/4**. This is question 2 B of Exam 3.

**Example 3, an exact equation.**

1. Choose the answer F(x, y) = C first: 2x² + 3xy + y² = C.
2. The first part is its x-derivative: 4x + 3y. The second part is its y-derivative: 3x + 2y.
3. The question is: **solve (4x + 3y)dx + (3x + 2y)dy = 0**. It is exact by construction.

## One recipe for every form

There are 51 recipes, one for each form that can get new numbers. Some of them:

| Form | Recipe | A new question | Its answer |
|---|---|---|---|
| y′ = f(x)·yⁿ | Choose a clean y, then separate x and y backwards. | y′ = 3x²/y², y(1) = 3 | y = ∛(3x³ + 24) |
| x y′ + a y = f(x) | Choose y first (a power of x plus C), then put it in the left side to get f(x). | x y′ − 2y = 2x² | y = 2x² ln x + Cx² |
| Shifting: L{e^(at) f(t)} | Change a and b, or change the function next to e^(at). | Find L{e^(−5t) sin 3t} | 3/((s + 5)² + 9) |
| N(s)/((s − a)²(s − b)), squared factor | Choose the answer first, then add the three fractions. | L⁻¹{(7s + 5)/((s − 1)²(s + 3))} | eᵗ + 3t eᵗ − e^(−3t) |
| y″ + by′ + cy = e^(kt) | Choose the roots and the full answer, then calculate b, c, the right side and the conditions. | y″ − 7y′ + 12y = e^(3t), y(0) = 0, y′(0) = −2 | y = e^(3t) − e^(4t) − t e^(3t) |
| x′ + ay = f(t), y′ + bx = g(t) | Choose x(t) and y(t) first, then calculate the right sides and the conditions. | x′ − 3y = −cos 2t, y′ + 3x = sin 2t, x(0) = −1, y(0) = 1 | x = sin 2t − cos 3t, y = cos 2t + sin 3t |
| ay″ + by′ + cy = 0, complex roots | Choose the roots p ± qi. Then b = −2p and c = p² + q². | y″ + 4y′ + 5y = 0 | y = e^(−2x)(A cos x + B sin x) |

The full list with one old and one new question for each form is in [results/4-recipes.xlsx](../results/4-recipes.xlsx).

## The most important rule: nothing new

A recipe never makes a new topic, a new method or a new type of question. It does only what the lectures and the old exams already do. A practice exam with a strange question would be worse than none.

## How we know that the answers are right

- The computer made **8,186 new questions** with all recipes. Then it read each question again **as text** and tested the answer in another way. All of them were right.
- A checker that always says "right" is worth nothing. So we also tested the checker: we changed one number in 301 answers. It found **all 301**.

How does the computer check an answer without solving the question the same way? It puts the answer back into the question. For a differential equation it calculates y′ and y″ from the answer and looks if both sides are equal, at a few odd points like x = 0.63 and x = 1.17. For an inverse Laplace question it transforms the answer back with an integral and compares. A wrong answer can't pass by luck.

## Try it yourself

Make a new question of the form y″ + by′ + cy = 0 with the roots −1 and −3 and the start values y(0) = 2, y′(0) = −4. What is the question, and what is its answer?

<details>
<summary>Answer</summary>

(m + 1)(m + 3) = m² + 4m + 3, so the equation is **y″ + 4y′ + 3y = 0, y(0) = 2, y′(0) = −4**.

y = Ae^(−x) + Be^(−3x), with A + B = 2 and −A − 3B = −4. So B = 1 and A = 1: **y = e^(−x) + e^(−3x)**.
</details>

> **In short:** choose the answer first and calculate the question from it. Then let the computer check every question again from its text.

---

[Back: Building the most likely exam](09-building-the-exam.md) | Page 10 of 16 | [Next: The answers, the lecture way](11-the-answers.md)

<sub>This work was done by Ridha. It is under the [MIT License](../LICENSE), for all use cases.</sub>
