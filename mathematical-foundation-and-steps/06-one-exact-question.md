# 6. One exact question

<sub>[Back: The copy rate](05-the-copy-rate.md) | Page 6 of 16 | [Next: Forms and new numbers](07-forms-and-new-numbers.md)</sub>

Now we can answer the first big question: how likely is it that **this one question** comes, word for word?

Three things must happen, one after the other: the subject comes (P), the teacher copies (C), and he takes this question and not another one of the subject (s). "And" means multiply:

```math
\text{Exact} = P \times C \times s
```

P and C are on the last two pages. Only s is new.

## The share of a question: s

If all questions of a subject were equal, each of 5 questions would have s = 1/5. But [homework came more than twice as often](02-counting-the-questions.md#first-finding-do-your-homework) as solved examples. So a homework question gets weight 2 and a solved one gets weight 1:

```math
s = \frac{\text{weight of the question}}{\text{sum of all weights of the subject}}
```

## Example: question 90

y″ − 5y′ + 6y = e^(3t), y(0) = 0, y′(0) = −2. It is a homework question of *Solving D.E.s by Laplace*. The subject has 5 lecture questions:

| No. | Question | Kind | Weight | s | Exact |
|---:|---|---|---:|---:|---:|
| 87 | y″ + 3y′ − 4y = t², y(0) = 1, y′(0) = −1 | solved | 1 | 1/7 | 5.1% |
| 88 | y″ − 2y′ + 4y = 0, y(0) = 1, y′(0) = 2 | solved | 1 | 1/7 | 5.1% |
| 89 | y″ + 3y′ + 2y = eᵗ, y(0) = 1, y′(0) = 0 | solved | 1 | 1/7 | 5.1% |
| 90 | y″ − 5y′ + 6y = e^(3t), y(0) = 0, y′(0) = −2 | homework | 2 | 2/7 | 10.3% |
| 91 | y′ − 5y = 0, y(π) = 2 | homework | 2 | 2/7 | 10.3% |
|  |  | **Sum** | **7** |  |  |

```math
\text{Exact} = 62.8\% \times 57.1\% \times \frac27 = 10.3\%
```

## Questions that were only in an exam

24 questions of the bank are not in the lectures. They come from an old exam. Can the same one come again? In our data it never happened: of 24 such questions, none came twice. With rule 5 (here with three cases: known form, repeated, new) that is

```math
Z = \frac{0 + 1}{24 + 3} = \frac1{27} = 3.7\%
```

So an old exam question has the chance P × (1 − C) × Z, divided by the number of such questions in its subject. For question 78, which is one of 7 in *Inverse Laplace*, this is 0.3%. Old exams are good to learn the **forms**, not to learn the questions by heart.

## The top 15

|  | No. | Question | Subject | Template 1 | Template 2 | Came before |
|---:|---:|---|---|---:|---:|---|
| 1 | 84 | L⁻¹{1/(s²(s² + 1))} by convolution | Convolution | 16.0% | 29.5% | mid s²+9s+6, mid 3s+1 |
| 2 | 85 | L⁻¹{1/(s(s + 3))} by convolution | Convolution | 16.0% | 29.5% | mid 4s+5 |
| 3 | 90 | y″ − 5y′ + 6y = e^(3t), y(0) = 0, y′(0) = −2 | Solving D.E.s by Laplace | 10.3% | 19.5% | mid 4s+5 |
| 4 | 91 | y′ − 5y = 0, y(π) = 2 | Solving D.E.s by Laplace | 10.3% | 19.5% | Whiteboard mid |
| 5 | 96 | y′ + z = t, z′ + 4y = 0, y(0) = 1, z(0) = −1 | Simultaneous D.E.s | 7.0% | 13.6% | – |
| 6 | 28 | y′ + 2y = 3y² | Bernoulli | 5.3% | 10.2% | – |
| 7 | 7 | y′ = x y² | Separable | 5.2% | 10.1% | – |
| 8 | 8 | sin x/(1 + y) · y′ = cos x | Separable | 5.2% | 10.1% | quiz IF and separable |
| 9 | 87 | y″ + 3y′ − 4y = t², y(0) = 1, y′(0) = −1 | Solving D.E.s by Laplace | 5.1% | 10.0% | – |
| 10 | 88 | y″ − 2y′ + 4y = 0, y(0) = 1, y′(0) = 2 | Solving D.E.s by Laplace | 5.1% | 10.0% | – |
| 11 | 89 | y″ + 3y′ + 2y = eᵗ, y(0) = 1, y′(0) = 0 | Solving D.E.s by Laplace | 5.1% | 10.0% | mid s²+9s+6 |
| 12 | 51 | Prove that L{a f(t) + b g(t)} = a F(s) + b G(s) | Properties | 4.3% | 8.4% | – |
| 13 | 55 | Prove that L{e^(at) f(t)} = F(s − a) | Properties | 4.3% | 8.4% | – |
| 14 | 57 | Prove that L{tⁿ f(t)} = (−1)ⁿ F⁽ⁿ⁾(s) | Properties | 4.3% | 8.4% | – |
| 15 | 59 | Prove that L{f(t)/t} = ∫ F(s) ds, from s to ∞ | Properties | 4.3% | 8.4% | Handwritten page, mid 3s+1 |

## No extra points for "it came before"

Two lecture questions came twice, for example number 84. Should a question that came before get a bonus? We tested it: we hid each mid, gave the bonus, and looked if the prediction got better. It got **worse**, with every size of the bonus. The numbers are on [page 14](14-what-we-found.md). So there is no bonus.

## Try it yourself

Question 28, y′ + 2y = 3y², is the only lecture question of *Bernoulli*. P = 15.8% and C = 33.3%. How likely is it?

<details>
<summary>Answer</summary>

It is alone, so s = 1. Exact = 15.8% × 33.3% × 1 = **5.3%**
</details>

> **In short:** Exact = P × C × s. The best single question has only 16.0%. That is why it is not enough to learn questions by heart.

---

[Back: The copy rate](05-the-copy-rate.md) | Page 6 of 16 | [Next: Forms and new numbers](07-forms-and-new-numbers.md)

<sub>This work was done by Ridha. It is under the [MIT License](../LICENSE), for all use cases.</sub>
