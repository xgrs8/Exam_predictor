# 4. The chance of a subject

<sub>[Back: Probability from zero](03-probability-from-zero.md) | Page 4 of 17 | [Next: The copy rate](05-the-copy-rate.md)</sub>

We want **P**, the chance that a subject comes in the final. It has two sources: what the **lectures** teach, and what the **old exams** asked. We go through it with one example, *Inverse Laplace*.

## Step 1. The share in the lectures: S

How big is the subject? There are two ways to measure it: pages show how much time the teacher spent on it, and questions show how much he wants you to practise it. We take the middle of both.

```math
S = \frac12\left(\frac{\text{pages of the subject}}{106} + \frac{\text{its lecture questions}}{95}\right)
```

*Inverse Laplace* has 8 pages and 11 lecture questions:

```math
S = \frac12\left(\frac{8}{106} + \frac{11}{95}\right) = \frac12\,(7.5\% + 11.6\%) = 9.6\%
```

If the teacher put his finger blindly on one spot of his lectures, he would hit *Inverse Laplace* with 9.6%.

## Step 2. The lectures alone: L

The final has 6 places. So the teacher puts his finger down 6 times. The chance to hit the subject **at least once** is rule 4 from the last page:

```math
L = 1 - (1 - S)^6 = 1 - 0.9044^6 = 45.3\%
```

## Step 3. The old exams: P

*Inverse Laplace* came in 7 of 7 mids. The lectures alone say 45%, the mids say 100%. We join them with rule 5: the lectures count like **two more exams**.

```math
P = \frac{k + 2L}{n + 2}
```

*k* = in how many old exams it came, *n* = how many old exams could ask it.

```math
P = \frac{7 + 2 \times 0.453}{7 + 2} = \frac{7.906}{9} = 87.8\%
```

The mids are strong here, because 7 is much more than 2. The lectures only stop us from saying 100%.

## Two special cases

**A subject that no mid could ask.** The mids came before the second part of the course. So *D-operator* was not asked in 0 of 7 mids, it was asked in **0 of 0**. With n = 0 the formula gives P = 2L/2 = **L**. The lectures decide alone.

**A subject that is not in the lectures.** *Basic integration* has no page and no lecture question, but it was in a quiz once. The lectures would say 0%, and that is too strong. We give it L = 1%. After 0 of 7 mids it has P = 0.2%.

Quizzes don't count in *n*, because a quiz asks only one subject. If a quiz asks about Laplace, that says nothing about the other subjects.

## All subjects

| Subject | Pages | Questions | S | L | Asked | P |
|---|---:|---:|---:|---:|---:|---:|
| Direct integration | 5 | 6 | 5.5% | 28.9% | 0 of 7 | **6.4%** |
| Separable | 3 | 2 | 2.5% | 13.9% | 3 of 7 | **36.4%** |
| Exact | 5 | 2 | 3.4% | 18.8% | 0 of 7 | **4.2%** |
| Integrating factor (IF) | 9 | 10 | 9.5% | 45.1% | 3 of 7 | **43.4%** |
| Bernoulli | 7 | 1 | 3.8% | 20.9% | 1 of 7 | **15.8%** |
| Partial fractions | 7 | 10 | 8.6% | 41.6% | 0 of 7 | **9.2%** |
| Definition (proofs) | 10 | 7 | 8.4% | 40.9% | 2 of 7 | **31.3%** |
| Properties | 10 | 14 | 12.1% | 53.8% | 4 of 7 | **56.4%** |
| Inverse Laplace | 8 | 11 | 9.6% | 45.3% | 7 of 7 | **87.8%** |
| Convolution | 4 | 2 | 2.9% | 16.4% | 4 of 7 | **48.1%** |
| Solving D.E.s by Laplace | 8 | 5 | 6.4% | 32.8% | 5 of 7 | **62.8%** |
| Simultaneous D.E.s | 8 | 3 | 5.4% | 28.1% | 0 of 0 | **28.1%** |
| Homogeneous | 6 | 3 | 4.4% | 23.7% | 0 of 0 | **23.7%** |
| Undetermined coefficients | 6 | 6 | 6.0% | 31.0% | 0 of 0 | **31.0%** |
| D-operator | 10 | 13 | 11.6% | 52.1% | 0 of 0 | **52.1%** |
| Basic integration | 0 | 0 | 0.0% | 1.0% | 0 of 7 | **0.2%** |

## Fixed, rotating or rare?

For a study plan, words are easier than percentages. So the [priority file](../results/2-priority-subjects.xlsx) also gives every subject a *kind*:

| Kind | When | Subjects |
|---|---|---|
| **Fixed** | we are at least 90% sure that it comes in more than half of the exams | Inverse Laplace |
| **Rotating** | it came in 30% or more of the mids | Separable, Integrating factor (IF), Properties, Convolution, Solving D.E.s by Laplace |
| **Rare** | it came, but less often | Bernoulli, Definition (proofs) |
| **Method only** | no mid asked it alone, but they need it inside other questions | Partial fractions, Basic integration |
| **Not seen** | no mid asked it | Direct integration, Exact |
| **Not tested yet** | no mid could ask it | Simultaneous D.E.s, Homogeneous, Undetermined coefficients, D-operator |

What does "90% sure" mean? After 7 mids we don't know the true habit of the teacher, we only see a part of it. All habits that fit to the data form a curve (a *beta distribution*), built from the same numbers as P: k + 2L times yes, and the rest no. If 90% of this curve lies above one half, we call the subject fixed. For *Inverse Laplace* it is 99%, for *Solving D.E.s by Laplace* only 79%.

The main groups *First order* and *Laplace* are also fixed: every one of the 7 mids had at least one question from each.

## Try it yourself

*Convolution* has 4 pages and 2 lecture questions, and it came in 4 of 7 mids. Calculate S, L and P.

<details>
<summary>Answer</summary>

S = ½ (4/106 + 2/95) = ½ (3.8% + 2.1%) = **2.9%**

L = 1 − (1 − 0.0294)⁶ = **16.4%**

P = (4 + 2 × 0.164)/(7 + 2) = 4.328/9 = **48.1%**
</details>

> **In short:** S is the size of the subject, L turns it into a chance for 6 places, and P mixes L with the old exams.

---

[Back: Probability from zero](03-probability-from-zero.md) | Page 4 of 17 | [Next: The copy rate](05-the-copy-rate.md)

<sub>This work was done by Ridha. It is under the [MIT License](../LICENSE), for all use cases.</sub>
