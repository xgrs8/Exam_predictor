# 8. Two templates

<sub>[Back: Forms and new numbers](07-forms-and-new-numbers.md) | Page 8 of 17 | [Next: Building the most likely exam](09-building-the-exam.md)</sub>

The final has 50 marks, and it can have two shapes. Nobody knows which one comes, so we calculate everything for both.

| | Template 1 | Template 2 |
|---|---|---|
| Questions | 6 | 6 |
| You answer | 5 (you leave one) | 5 (you leave one) |
| One question is | one big question | part A and part B, about any two subjects |
| Marks | 10 | 5 + 5 |
| **Places** | **6** | **12** |

## What changes in the formula?

All chances up to now were for 6 places. Template 2 has 12, so every subject and every question gets **two tries**. That is rule 4, "at least once in two tries":

```math
\text{chance in Template 2} = 1 - (1 - x)^2
```

*Completing the square* has 15.9% in Template 1:

```math
1 - (1 - 0.159)^2 = 1 - 0.841^2 = 29.3\%
```

It is a little less than double, because the two tries can also hit the same thing twice.

## Some examples

|  | Template 1 | Template 2 |
|---|---:|---:|
| *Subjects* |  |  |
| Inverse Laplace | 87.8% | 98.5% |
| Solving D.E.s by Laplace | 62.8% | 86.2% |
| D-operator | 52.1% | 77.1% |
| Convolution | 48.1% | 73.1% |
| Bernoulli | 15.8% | 29.0% |
| *Forms, Overall* |  |  |
| x′ + ay = f(t), y′ + bx = g(t) (Simultaneous D.E.s) | 23.4% | 41.4% |
| y″ + by′ + cy = e^(kt) (Solving D.E.s by Laplace) | 20.8% | 37.2% |
| 1/(s²(s² + a²)) (Convolution) | 20.1% | 36.2% |
| (ps + q)/(s² + bs + c), completing the square (Inverse Laplace) | 15.9% | 29.3% |
| *One question, Exact* |  |  |
| no. 84: L⁻¹{1/(s²(s² + 1))} by convolution | 16.0% | 29.5% |
| no. 90: y″ − 5y′ + 6y = e^(3t), y(0) = 0, y′(0) = −2 | 10.3% | 19.5% |
| no. 28: y′ + 2y = 3y² | 5.3% | 10.2% |

The order never changes. What is likely in Template 1 is also likely in Template 2. Only the numbers are higher.

## The size of a question

A question with 10 marks must be longer than a question with 5 marks. So every question of the bank has a size:

| Size | Meaning | Where it can stand |
|---|---|---|
| 0 | one line, straight from the table | nowhere alone |
| 1 | short, a few lines | Template 2 |
| 2 | a full question | both |
| 3 | long, for example a system of two equations | both |

> **In short:** twice as many places are two tries, so the chance becomes 1 − (1 − x)². The size of a question decides if it fits 10 marks or 5.

---

[Back: Forms and new numbers](07-forms-and-new-numbers.md) | Page 8 of 17 | [Next: Building the most likely exam](09-building-the-exam.md)

<sub>This work was done by Ridha. It is under the [MIT License](../LICENSE), for all use cases.</sub>
