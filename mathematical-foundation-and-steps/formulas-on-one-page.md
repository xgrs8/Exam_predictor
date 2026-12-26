# All formulas on one page

<sub>[Start](../README.md) | [Page 1: The idea, and what we have](01-the-idea.md)</sub>

Every number in this project comes from these formulas. The example is always *Inverse Laplace*, and its form *completing the square*.

| | Formula | In words | Example | Page |
|---|---|---|---:|---|
| **S** | $`S = \frac12\left(\frac{\text{pages}}{106} + \frac{\text{questions}}{95}\right)`$ | share of the subject in the lectures | 9.6% | [4](04-the-chance-of-a-subject.md) |
| **L** | $`L = 1 - (1 - S)^6`$ | chance from the lectures alone | 45.3% | [4](04-the-chance-of-a-subject.md) |
| **P** | $`P = \frac{k + 2L}{n + 2}`$ | chance of the subject, with the old exams | 87.8% | [4](04-the-chance-of-a-subject.md) |
| **C** | $`C = \frac{\text{copied} + 1}{\text{asked} + 2}`$ | how often it is an exact lecture question | 27.3% | [5](05-the-copy-rate.md) |
| **s** | $`s = \frac{\text{weight}}{\text{sum of weights}}`$ | share of one question (homework 2, solved 1) | 2/15 | [6](06-one-exact-question.md) |
| **Exact** | $`P \times C \times s`$ | this question comes word for word | 3.2% | [6](06-one-exact-question.md) |
| **K** | $`K = \frac{\text{known} + 1}{\text{all} + 3}`$ | a changed question has a form that we know | 66.7% | [7](07-forms-and-new-numbers.md) |
| **F** | $`F = \frac{\text{came} + 10/\text{forms}}{\text{asked} + 10}`$ | share of the form in its subject | 21.6% | [7](07-forms-and-new-numbers.md) |
| **Changed** | $`P \times (1 - C) \times K \times F`$ | this form comes with new numbers | 9.2% | [7](07-forms-and-new-numbers.md) |
| **Overall** | $`\text{all Exact} + \text{Changed}`$ | this form comes in any way | 15.9% | [7](07-forms-and-new-numbers.md) |
| **Template 2** | $`1 - (1 - x)^2`$ | two tries in place of one | 29.3% | [8](08-two-templates.md) |
| **Second time** | $`P^2/2`$, in Template 2 $`P^2`$ | the same subject takes a second place | 38.6% | [9](09-building-the-exam.md) |

An old exam question that is not in the lectures: $`\text{Exact} = P \times (1 - C) \times Z / m`$ with $`Z = 1/27`$, and *m* such questions in the subject ([page 6](06-one-exact-question.md)).

A subject with proofs and calculations: each part gets $`\frac{\text{its exam questions} + 1}{\text{all its exam questions} + 2}`$ of P ([page 5](05-the-copy-rate.md)).

## The numbers inside the formulas

| Number | What it is |
|---|---|
| 106 | lecture pages that teach a subject |
| 95 | lecture questions |
| 6 | places in Template 1 |
| +1 and +2 | the rule of Laplace: two imagined cases, so that few exams don't give 0% or 100% ([page 3](03-probability-from-zero.md)) |
| 2 | the lectures count like two old exams |
| 10 | every form starts with a small share, together worth 10 questions |

## The whole way for one question

Question 90, y″ − 5y′ + 6y = e^(3t), y(0) = 0, y′(0) = −2, is a homework question of *Solving D.E.s by Laplace*:

```math
\begin{aligned}
S &= \tfrac12\left(\tfrac{8}{106} + \tfrac{5}{95}\right) = 6.4\% \\
L &= 1 - (1 - S)^6 = 32.8\% \\
P &= \frac{5 + 2L}{7 + 2} = 62.8\% \\
C &= \frac{3 + 1}{5 + 2} = 57.1\% \\
s &= \frac{2}{7} = 28.6\% \\
\text{Exact} &= P \times C \times s = \mathbf{10.3\%} \\
F &= \frac{2 + 10/4}{5 + 10} = 30.0\% \\
\text{Changed} &= P \times (1 - C) \times K \times F = 5.4\% \\
\text{Overall} &= 15.4\% + 5.4\% = \mathbf{20.8\%}
\end{aligned}
```

(The 15.4% are the Exact chances of the two questions with this form, numbers 89 and 90.)

---

<sub>This work was done by Ridha. It is under the [MIT License](../LICENSE), for all use cases.</sub>
