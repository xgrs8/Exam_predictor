# 7. Forms and new numbers

<sub>[Back: One exact question](06-one-exact-question.md) | Page 7 of 17 | [Next: Two templates](08-two-templates.md)</sub>

Most exam questions are not copies. They look like a lecture question, but the numbers are new. So we don't only want the chance of a question. We want the chance of its **form**.

## What is a form?

Two questions have the same form if you solve them with the same steps, and only the numbers are different. These three have the same form, *completing the square*:

| No. | Question | Where |
|---:|---|---|
| 75 | L⁻¹{1/(s² − 2s + 9)} | homework, came in mid 7/12/2022 |
| 76 | L⁻¹{(s + 4)/(s² + 4s + 8)} | homework, came in quiz s+4 |
| 82 | L⁻¹{(5s − 25)/(2s² − 4s + 12)} | only in an exam, came in Whiteboard mid |

The bank has **62 forms**. 11 of them are proofs, which never change. The other 51 can get new numbers.

## Step 1. Is the form known at all? (K)

24 exam questions were no copies. 17 of them had a form that was already in the bank, and 7 had a form that nobody had seen before.

```math
K = \frac{17 + 1}{24 + 3} = \frac{18}{27} = 66.7\%
```

So with one third, a changed question is something really new. No method can predict that, and we don't hide it.

## Step 2. Which form of the subject? (F)

Every form starts with a small equal share. Together these shares are worth 10 questions. Then every old exam question adds one point to its form:

```math
F = \frac{\text{times this form came} + 10 / \text{number of forms}}{\text{times the subject was asked} + 10}
```

*Inverse Laplace* has 9 forms and was asked 9 times. *Completing the square* came 3 times:

```math
F = \frac{3 + 10/9}{9 + 10} = \frac{4.11}{19} = 21.6\%
```

## Step 3. The chance with new numbers

Four things must happen: the subject comes, the teacher does **not** copy, the form is a known one, and it is this form.

```math
\text{Changed} = P \times (1 - C) \times K \times F = 87.8\% \times 72.7\% \times 66.7\% \times 21.6\% = 9.2\%
```

## Step 4. Everything together

The form can come exactly like one of its questions, **or** with new numbers. "Or" means add:

```math
\text{Overall} = \underbrace{3.2\% + 3.2\% + 0.3\%}_{\text{Exact of its three questions}} + 9.2\% = 15.9\%
```

## The question that everybody asks

> Why has this question 15% and never came in an exam, and that one 6% and came **twice**?

Good question, and here is the answer with real numbers. Question 21, x y′ + 2y = 10x², y(1) = 3, never came. Question 59, Prove that L{f(t)/t} = ∫ F(s) ds, from s to ∞, came in two mids.

| | Question 21 | Question 59 |
|---|---:|---:|
| Subject | Integrating factor | Properties, proofs |
| P | 43.4% | 24.2% |
| Copy rate C | 42.9% | 71.4% |
| Exact, this question alone | 2.3% | 4.3% |
| Changed, its form with new numbers | 5.0% | 1.7% |
| Exact of the other questions with this form | 8.1% | 0.0% |
| **Overall, the form** | **15.4%** | **6.0%** |

As an exact question, number 59 is stronger: 4.3% against 2.3%. But number 21 stands for a whole **form**, `x y′ + ay = f(x)`, which can come with a thousand different numbers. A proof has only one version.

So read the two columns like this: **Exact** tells you what to learn by heart, **Overall** tells you which type to practise.

In the question bank, every question has a third column, *Changed numbers*. It is Overall minus its own Exact chance: the form comes, but not with exactly these numbers.

## The top 15 forms

|  | Form | Subject | For example | Exact | Changed | Overall, T1 | Overall, T2 |
|---:|---|---|---|---:|---:|---:|---:|
| 1 | x′ + ay = f(t), y′ + bx = g(t) | Simultaneous D.E.s | y′ + z = t, z′ + 4y = 0, y(0) = 1, z(0) = −1 | 14.1% | 9.4% | **23.4%** | 41.4% |
| 2 | y″ + by′ + cy = e^(kt) | Solving D.E.s by Laplace | y″ − 5y′ + 6y = e^(3t), y(0) = 0, y′(0) = −2 | 15.4% | 5.4% | **20.8%** | 37.2% |
| 3 | 1/(s²(s² + a²)) | Convolution | L⁻¹{1/(s²(s² + 1))} by convolution | 16.0% | 4.1% | **20.1%** | 36.2% |
| 4 | 1/(s(s + a)) | Convolution | L⁻¹{1/(s(s + 3))} by convolution | 16.0% | 3.3% | **19.3%** | 34.9% |
| 5 | (ps + q)/(s² + bs + c), completing the square | Inverse Laplace | L⁻¹{(s + 4)/(s² + 4s + 8)} | 6.7% | 9.2% | **15.9%** | 29.3% |
| 6 | x y′ + a y = f(x) | Integrating factor (IF) | x y′ + 2y = 10x², y(1) = 3 | 10.5% | 5.0% | **15.4%** | 28.4% |
| 7 | y′ + ay = 0 | Solving D.E.s by Laplace | y′ − 5y = 0, y(π) = 2 | 10.3% | 4.2% | **14.4%** | 26.8% |
| 8 | N(s)/((s − a)²(s − b)), squared factor | Inverse Laplace | L⁻¹{1/(s³ + 3s²)} | 4.2% | 9.2% | **13.4%** | 25.0% |
| 9 | y′ + P(x)y = Q(x)yⁿ | Bernoulli | y′ + 2y = 3y² | 5.6% | 7.0% | **12.6%** | 23.7% |
| 10 | F(D){e^(ax) V} | D-operator | (D + 4){e^(3x) x²} | 8.0% | 3.5% | **11.5%** | 21.7% |
| 11 | F(D²){sin ax or cos ax} | D-operator | (D² + 5){sin 4x} | 8.0% | 3.5% | **11.5%** | 21.7% |
| 12 | y′ = f(x)·yⁿ | Separable | y′ = x²/y², y(1) = 2 | 5.7% | 5.2% | **10.9%** | 20.6% |
| 13 | Integral: L{∫f} | Properties | L{∫₀ᵗ sin 2u du} | 3.5% | 6.5% | **10.0%** | 18.9% |
| 14 | N(s)/((s − a)(s − b)…), different factors | Inverse Laplace | L⁻¹{(s² + 9s + 6)/(s³ + 4s² + 3s)} | 5.1% | 4.7% | **9.9%** | 18.8% |
| 15 | y″ + by′ + cy = power of t (with or without e^(kt)) | Solving D.E.s by Laplace | y″ + 3y′ − 4y = t², y(0) = 1, y′(0) = −1 | 5.6% | 4.2% | **9.8%** | 18.7% |

## Try it yourself

The form 1/(s²(s² + a²)) in *Convolution* came 2 times. The subject was asked 4 times and has 3 forms. P = 48.1%, C = 66.7%, K = 66.7%. Calculate F and Changed.

<details>
<summary>Answer</summary>

F = (2 + 10/3)/(4 + 10) = 5.33/14 = **38.1%**

Changed = 48.1% × 33.3% × 66.7% × 38.1% = **4.1%**

Its lecture question, number 84, has Exact 16.0%, so Overall = **20.1%**. That is number 3 in the list.
</details>

> **In short:** Changed = P × (1 − C) × K × F. Overall = Exact + Changed. Overall belongs to the form, not to one question.

---

[Back: One exact question](06-one-exact-question.md) | Page 7 of 17 | [Next: Two templates](08-two-templates.md)

<sub>This work was done by Ridha. It is under the [MIT License](../LICENSE), for all use cases.</sub>
