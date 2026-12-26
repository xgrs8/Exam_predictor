# 2. Counting the questions

<sub>[Back: The idea, and what we have](01-the-idea.md) | Page 2 of 16 | [Next: Probability from zero](03-probability-from-zero.md)</sub>

This step looks boring, and it is the most important one. Every number on the later pages comes from this count. One missed example changes the chances.

## Three rules for counting

**Rule 1. Count what is asked directly.** The question "find the inverse Laplace transform of 1/((s − 1)(s + 2))" needs partial fractions, but it does not ask for them. It is a question about *Inverse Laplace*. We want to know what will be **asked**, not which tools are used inside.

**Rule 2. Every question is solved, homework or exam.**

| Kind | When |
|---|---|
| Solved | the lecture shows the steps |
| Homework | the lecture only asks it. A final answer without steps is still homework |
| Exam | it was in a mid or a quiz |

**Rule 3. The same question is one question,** even if it is in the lecture and in three exams.

## The count

| Where | Questions |
|---|---:|
| Lectures, solved | 71 |
| Lectures, homework | 24 |
| 7 mids | 31 |
| 5 quizzes | 8 |
| **Together** | **134** |

## From 134 to 119

Of the 39 exam questions, **15 were word for word in the lectures**. They are already in the list, so they must not be counted again:

```math
95 \text{ lecture questions} + 39 \text{ exam questions} - 15 \text{ copies} = 119 \text{ different questions}
```

These 119 questions are the *question bank*. Every question has a number, from 1 to 119, in the order of the lectures. You find them all in [data/questions.csv](../data/questions.csv) and in [results/3-question-bank.xlsx](../results/3-question-bank.xlsx).

## All subjects

The order is the order of the lectures. *Copied* means: exam questions that were exactly lecture questions.

| Subject | Main group | Pages | Solved | Homework | In exams | Copied |
|---|---|---:|---:|---:|---:|---:|
| Direct integration | First order | 5 | 6 | 0 | 0 | 0 |
| Separable | First order | 3 | 2 | 0 | 5 | 1 |
| Exact | First order | 5 | 2 | 0 | 0 | 0 |
| Integrating factor (IF) | First order | 9 | 4 | 6 | 5 | 2 |
| Bernoulli | First order | 7 | 1 | 0 | 1 | 0 |
| Partial fractions | (a step) | 7 | 6 | 4 | 1 | 0 |
| Definition (proofs) | Laplace | 10 | 7 | 0 | 3 | 2 |
| Properties | Laplace | 10 | 11 | 3 | 5 | 2 |
| Inverse Laplace | Laplace | 8 | 7 | 4 | 9 | 2 |
| Convolution | Laplace | 4 | 2 | 0 | 4 | 3 |
| Solving D.E.s by Laplace | Laplace | 8 | 3 | 2 | 5 | 3 |
| Simultaneous D.E.s | Laplace | 8 | 2 | 1 | 0 | 0 |
| Homogeneous | Second order | 6 | 3 | 0 | 0 | 0 |
| Undetermined coefficients | Second order | 6 | 2 | 4 | 0 | 0 |
| D-operator | Second order | 10 | 13 | 0 | 0 | 0 |
| Basic integration | (a step) | 0 | 0 | 0 | 1 | 0 |
| **All** |  | **106** | **71** | **24** | **39** | **15** |

*Partial fractions* and *Basic integration* are special. They were asked alone only in a quiz. Normally they are a step inside another question. They get a chance, but no place of their own in our exams.

## The copies

These are all exam questions that came word for word from the lectures. 13 different questions, two of them came twice.

| No. | Question | Subject | In the lecture | Came in |
|---:|---|---|---|---|
| 8 | sin x/(1 + y) · y′ = cos x | Separable | solved | quiz IF and separable |
| 23 | x y′ − 2y = x⁴ sin x | Integrating factor (IF) | homework | quiz on the handwritten page |
| 24 | x y′ − 2y = x² | Integrating factor (IF) | homework | mid 5s²+8s−1 |
| 44 | Prove that L{sin at} = a/(s² + a²) | Definition (proofs) | solved | quiz sin at |
| 46 | Prove that L{sinh at} = a/(s² − a²) | Definition (proofs) | solved | mid 5s²+8s−1 |
| 59 | Prove that L{f(t)/t} = ∫ F(s) ds, from s to ∞ | Properties | solved | Handwritten page, mid 3s+1 |
| 75 | L⁻¹{1/(s² − 2s + 9)} | Inverse Laplace | homework | mid 7/12/2022 |
| 76 | L⁻¹{(s + 4)/(s² + 4s + 8)} | Inverse Laplace | homework | quiz s+4 |
| 84 | L⁻¹{1/(s²(s² + 1))} by convolution | Convolution | solved | mid s²+9s+6, mid 3s+1 |
| 85 | L⁻¹{1/(s(s + 3))} by convolution | Convolution | solved | mid 4s+5 |
| 89 | y″ + 3y′ + 2y = eᵗ, y(0) = 1, y′(0) = 0 | Solving D.E.s by Laplace | solved | mid s²+9s+6 |
| 90 | y″ − 5y′ + 6y = e^(3t), y(0) = 0, y′(0) = −2 | Solving D.E.s by Laplace | homework | mid 4s+5 |
| 91 | y′ − 5y = 0, y(π) = 2 | Solving D.E.s by Laplace | homework | Whiteboard mid |

## First finding: do your homework

Which lecture questions did the teacher take, solved ones or homework? We look only at subjects that a mid could ask.

| Kind | Questions | Came in an exam | Rate |
|---|---:|---:|---:|
| Homework | 19 | 6 | 31.6% |
| Solved | 51 | 7 | 13.7% |

Homework questions came **2.3 times as often**. That is why a homework question gets twice the weight later, on [page 6](06-one-exact-question.md).

> **In short:** 134 questions, 119 different ones, 16 subjects. 15 of the 39 exam questions were copies. Homework is worth more than solved examples.

---

[Back: The idea, and what we have](01-the-idea.md) | Page 2 of 16 | [Next: Probability from zero](03-probability-from-zero.md)

<sub>This work was done by Ridha. It is under the [MIT License](../LICENSE), for all use cases.</sub>
