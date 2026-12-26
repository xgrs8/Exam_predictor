# 3. Probability from zero

<sub>[Back: Counting the questions](02-counting-the-questions.md) | Page 3 of 17 | [Next: The chance of a subject](04-the-chance-of-a-subject.md)</sub>

Five small rules are enough for the whole project. If you know them already, go to the next page.

A **chance** is a number between 0 and 1, or between 0% and 100%. A chance of 30% means: in 100 situations like this one, it happens about 30 times. It does not mean that it will not happen.

## Rule 1. The opposite

If something happens with 30%, it does *not* happen with 70%.

```math
\text{chance of not } A = 1 - \text{chance of } A
```

## Rule 2. "And": multiply

You throw a coin and a die. Heads **and** a six: half of the time you get heads, and in one sixth of these times you also get a six.

```math
\tfrac12 \times \tfrac16 = \tfrac1{12} = 8.3\%
```

In our project: first the subject must come, **and then** the teacher must copy a lecture question, **and then** it must be this one. Three chances, multiplied.

## Rule 3. "Or": add

If two things can't happen together, you add them. A die shows a 1 **or** a 2: 1/6 + 1/6 = 1/3.

In our project: a form comes exactly like in the lecture, **or** it comes with new numbers. One question can't be both, so we add.

## Rule 4. "At least once" in several tries

You throw a die 6 times. What is the chance of at least one six? It is **not** 6 × 1/6 = 100%, because you know that sometimes no six comes.

The trick is to look at the opposite. No six in one throw: 5/6. No six in all 6 throws: (5/6)⁶ = 33.5%. So at least one six: 100% − 33.5% = 66.5%.

```math
\text{at least once in } n \text{ tries} = 1 - (1 - p)^n
```

In our project: the final has 6 places, and each place is one try for a subject.

## Rule 5. From counting to a chance

A subject came in 3 of 3 old exams. Is its chance 100%? And if it came in 0 of 3, is it 0%? Three exams are not enough to be so sure.

An old and simple idea from Laplace (the same man as in the Laplace transform!) helps. We **add two imagined exams**: one where it came and one where it didn't.

```math
\text{chance} = \frac{k + 1}{n + 2} \qquad (k \text{ times in } n \text{ exams})
```

| Came | Simple share | With Laplace's rule |
|---|---:|---:|
| 0 of 3 | 0% | 1/5 = 20% |
| 3 of 3 | 100% | 4/5 = 80% |
| 0 of 30 | 0% | 1/32 = 3% |
| 30 of 30 | 100% | 31/32 = 97% |
| no exam yet | ? | 1/2 = 50% |

With few exams the rule is careful. With many exams the two imagined ones don't matter any more, and the data speaks alone.

We improve it a little: we don't imagine a coin, we ask the **lectures** what the two imagined exams would look like. That comes on the next page.

## Try it yourself

A subject has a chance of 10% at each place of an exam with 6 places. What is the chance that it comes at least once?

<details>
<summary>Answer</summary>

1 − (1 − 0.1)⁶ = 1 − 0.9⁶ = 1 − 0.531 = **46.9%**
</details>

> **In short:** opposite: 1 − p. And: multiply. Or: add. At least once: 1 − (1 − p)ⁿ. From counts: (k + 1)/(n + 2).

---

[Back: Counting the questions](02-counting-the-questions.md) | Page 3 of 17 | [Next: The chance of a subject](04-the-chance-of-a-subject.md)

<sub>This work was done by Ridha. It is under the [MIT License](../LICENSE), for all use cases.</sub>
