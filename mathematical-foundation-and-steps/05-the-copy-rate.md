# 5. The copy rate

<sub>[Back: The chance of a subject](04-the-chance-of-a-subject.md) | Page 5 of 17 | [Next: One exact question](06-one-exact-question.md)</sub>

We know how likely a subject is. The next question: when the subject comes, does the teacher take a question **exactly from the lectures**, or does he change the numbers?

## The formula

Look at all exam questions of the subject and count the copies. Then use rule 5 again:

```math
C = \frac{\text{copied} + 1}{\text{asked} + 2}
```

*Convolution* was asked 4 times, and 3 of these questions were word for word in the lectures:

```math
C = \frac{3 + 1}{4 + 2} = \frac46 = 66.7\%
```

*Inverse Laplace* was asked 9 times, but only 2 were copies:

```math
C = \frac{2 + 1}{9 + 2} = \frac{3}{11} = 27.3\%
```

So a student should learn the two convolution questions of the lectures by heart, but for inverse Laplace he should learn the **method**, because the numbers will probably be new.

Quizzes count here too, because every question is a decision of the teacher: copy or change.

A subject that was never asked gets C = 1/2 = 50%. That is the honest "we don't know".

## Proofs are different

A proof can't get new numbers. "Prove that L{sin at} = a/(s² + a²)" is always the same question. In our data, 5 proofs were asked, and 4 of them were in the lectures. So all proofs of the course share **one** copy rate:

```math
C_\text{proofs} = \frac{4 + 1}{5 + 2} = \frac57 = 71.4\%
```

The subject *Properties* has both, proofs and calculations. We split its chance into two parts. Its 5 exam questions were 2 proofs and 3 calculations, so (rule 5 once more):

```math
\text{proofs} = \frac{2 + 1}{5 + 2} = 42.9\% \qquad \text{calculations} = \frac{3 + 1}{5 + 2} = 57.1\%
```

*Properties* has P = 56.4%. So the proofs get 56.4% × 42.9% = 24.2%, and the calculations get 32.2%.

## All copy rates

| Subject | Asked | Copied | C | What we take |
|---|---:|---:|---:|---|
| Direct integration | 0 | 0 | 50.0% | exact question |
| Separable | 5 | 1 | 28.6% | new numbers |
| Exact | 0 | 0 | 50.0% | exact question |
| Integrating factor (IF) | 5 | 2 | 42.9% | new numbers |
| Bernoulli | 1 | 0 | 33.3% | new numbers |
| Partial fractions | 1 | 0 | 33.3% | new numbers |
| Definition (proofs) | 5 | 4 | 71.4% | exact question |
| Properties (calculations) | 3 | 0 | 20.0% | new numbers |
| Properties (proofs) | 5 | 4 | 71.4% | exact question |
| Inverse Laplace | 9 | 2 | 27.3% | new numbers |
| Convolution | 4 | 3 | 66.7% | exact question |
| Solving D.E.s by Laplace | 5 | 3 | 57.1% | exact question |
| Simultaneous D.E.s | 0 | 0 | 50.0% | exact question |
| Homogeneous | 0 | 0 | 50.0% | exact question |
| Undetermined coefficients | 0 | 0 | 50.0% | exact question |
| D-operator | 0 | 0 | 50.0% | exact question |
| Basic integration | 1 | 0 | 0% | new numbers |

(*Basic integration* has no lecture question, so nothing can be copied. For the proofs, 5 and 4 are the numbers of all proofs together.)

## What it is good for

The copy rate decides what we put into the exam later:

- **50% or more:** take the exact question from the lectures.
- **under 50%:** take the same form with new numbers.

## Try it yourself

*Separable* was asked 5 times, and 1 question was a copy. What is C, and what do we put into the exam?

<details>
<summary>Answer</summary>

C = (1 + 1)/(5 + 2) = 2/7 = **28.6%**. That is under 50%, so we take a separable equation with **new numbers**.
</details>

> **In short:** C says "copy or new numbers?". Proofs are copied often (71%), inverse Laplace rarely (27%).

---

[Back: The chance of a subject](04-the-chance-of-a-subject.md) | Page 5 of 17 | [Next: One exact question](06-one-exact-question.md)

<sub>This work was done by Ridha. It is under the [MIT License](../LICENSE), for all use cases.</sub>
