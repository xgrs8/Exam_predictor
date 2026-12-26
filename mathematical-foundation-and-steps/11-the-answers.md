# 11. The answers, the lecture way

<sub>[Back: New questions with clean answers](10-new-questions.md) | Page 11 of 16 | [Next: How good is it?](12-how-good-is-it.md)</sub>

A practice exam without answers is only half as useful. But the answers must look like the lecture. If a student learned "C.F. and P.I.", the answer must use C.F. and P.I., and not a faster trick from another book.

So all 36 answers follow the lectures: the same method, the same order of steps, the same names. You find them in [results/6-practice-exam-answers.pdf](../results/6-practice-exam-answers.pdf).

## One complete example

Exam 1, question 4. It is the exact lecture question number 90, a homework question that came in a mid.

**Solve y″ − 5y′ + 6y = e³ᵗ with y(0) = 0, y′(0) = −2, using the Laplace transform.**

**1.** Laplace of both sides:

```math
s^2Y - s\,y(0) - y'(0) - 5\,[\,sY - y(0)\,] + 6Y = \frac{1}{s-3}
```

**2.** Put $`y(0) = 0`$ and $`y'(0) = -2`$:

```math
s^{2} Y + 2 - 5 s Y + 6 Y = \frac{1}{s - 3}
```

**3.** Collect $`Y`$:

```math
(s^{2} - 5 s + 6) Y = \frac{1}{s - 3} - 2 = \frac{7 - 2 s}{s - 3}
```

**4.** Partial fractions:

```math
Y = \frac{7 - 2 s}{(s - 2)(s - 3)^{2}} = \frac{A}{s - 2} + \frac{B}{s - 3} + \frac{C}{(s - 3)^{2}}
```

**5.** Multiply by the bottom:

```math
7 - 2 s = A(s - 3)^{2} + B(s - 2)(s - 3) + C(s - 2)
```

**6.** Find the constants:

```math
\begin{aligned}s = 2:&\quad 3 = A\\ s = 3:&\quad 1 = C\\ s^{2}:&\quad 0 = A + B\;\Rightarrow\; B = -3\end{aligned}
```

**7.** Inverse Laplace:

```math
\boxed{y = 3 e^{2 t} - 3 e^{3 t} + t e^{3 t}}
```

## How every line is checked

A solution has many lines, and a mistake can hide in each one. So the computer reads the lines, puts in the real values of the letters (here A = 3, B = −3, C = 1 and the finished Y) and looks if both sides of every "=" are equal:

| Check | Number |
|---|---:|
| Lines that the computer read and found true | 87 |
| Extra checks for lines with integrals and limits | 48 |
| Lines that the computer can't read, checked by eye | 32 |
| **Wrong ones** | **0** |

At the end it takes the answer in the box and puts it back into the question, like on the last page.

The lines that were checked by eye are mostly the first line of a Laplace question and the steps of the proofs.

> **In short:** the same steps as in the lecture, 135 checks by computer, and the final answer tested against the question.

---

[Back: New questions with clean answers](10-new-questions.md) | Page 11 of 16 | [Next: How good is it?](12-how-good-is-it.md)

<sub>This work was done by Ridha. It is under the [MIT License](../LICENSE), for all use cases.</sub>
