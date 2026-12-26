# 14. What we found

<sub>[Back: The test with 20 Haikus](13-the-haiku-test.md) | Page 14 of 16 | [Next: The 3D graph](15-the-3d-graph.md)</sub>

This page collects everything that we learned, also the ideas that did not work. The numbers of the tests come from [tests/experiments.py](../tests/experiments.py). You can run it yourself in one second.

## About the teacher

1. **Homework is worth twice as much.** 6 of 19 homework questions came in an exam (31.6%), but only 7 of 51 solved ones (13.7%).
2. **He copies, but not everything.** 15 of 39 exam questions (38%) were word for word in the lectures.
3. **It depends on the subject.** Proofs (4 of 5) and convolution (3 of 4) are copied. Inverse Laplace (2 of 9) gets new numbers.
4. **Some subjects always come.** Inverse Laplace was in 7 of 7 mids, solving equations by Laplace in 5 of 7.
5. **One changed question in three is really new.** Of 24 questions that were no copies, 7 had a form that we had never seen.

## What we tried

Every idea was tested by hiding old exams.

### Weight of homework: kept, 2

The typical chance that we gave to the exact questions that really came. Higher is better.

| Weight | 1 | 1.5 | 2 | 3 |
|---|---:|---:|---:|---:|
| Typical chance | 3.7% | 4.0% | 4.1% | 4.3% |

The step from 1 to 2 is clear. From 2 to 3 it is small, so we stopped at the round number that fits the rates above.

### Bonus for questions that came before: thrown away

If a question came once, does it come again more often? It looks like it: 4.8% of them came again, and only 1.7% of the others came. But the formula already knows that, because these questions are in strong subjects. It says 6.5% and 1.8%, without any bonus. And every bonus made the prediction worse in 5 of 7 mids:

| Bonus | 0 | 0.25 | 0.5 | 1 | 2 |
|---|---:|---:|---:|---:|---:|
| Change of the score | 0 | −0.39 | −0.76 | −1.46 | −2.68 |

(0 is our formula. Below 0 is worse.)

### The small start of a form: kept, 10

The typical share that we gave to the form that really came. Higher is better.

| Start | 1 | 2 | 5 | 10 | 20 | very big |
|---|---:|---:|---:|---:|---:|---:|
| Typical share | 13.1% | 15.8% | 18.6% | 19.8% | 20.3% | 20.2% |

A small start believes too much in a few old exams. From 10 on it does not matter any more.

### One copy rate or many: no clear winner

| How to guess "copy or not" | Average squared error (lower is better) |
|---|---:|
| One rate for every subject, all proofs together (**ours**) | 0.241 |
| One rate for all proofs, one for all calculations | 0.227 |
| One rate for everything | 0.248 |

With only 38 questions the three are nearly the same. We kept one rate for every subject, because it can grow with new exams. But we say it openly: this is not proven.

## Are the chances honest?

If we say 60%, it should happen about 60 times out of 100. We put all subject chances of the 7 hidden mids into groups:

| We said | Cases | On average | It really came |
|---|---:|---:|---:|
| 0% to 10% | 15 | 6% | 1 of 15 = 7% |
| 10% to 30% | 11 | 22% | 5 of 11 = 45% |
| 30% to 50% | 20 | 41% | 7 of 20 = 35% |
| 50% to 70% | 15 | 56% | 9 of 15 = 60% |
| 70% to 100% | 9 | 83% | 7 of 9 = 78% |

All together the formula expected 27.3 subjects in the 7 mids, and 29 came. The groups are small, so they jump, but there is no sign that the chances are too high or too low.

## Mistakes that we made and corrected

- First we ranked **subjects**. But the question was: which *question* will come? So we added the exact chance and the forms.
- First we gave Laplace fixed places like in the mids. That was wrong: **a mid is not a final**. Now the lectures decide the places.
- First we counted a subject also when it was only used **inside** another question. Then partial fractions and basic integration would look like top subjects, because 6 and 7 of the 7 mids need them somewhere. Now only questions that are asked directly count.
- "6 of 6" in the first tables looked like 6 exam papers, but there were more papers. The number means the full mids, without the quizzes. When a new mid was found, it became 7.

## The limits

- **No old final.** The second part of the course is predicted from the lectures alone.
- **7 mids are few.** 60% can also be 50% or 70%.
- **A new teacher changes everything.** The old exams show the habits of the old one.
- **Really new questions can't be predicted.** Nobody can do that.
- **The chances are not grades.** Who learns only the top 15 forms can still meet the other half.

> **In short:** homework counts double, copies depend on the subject, repeats get no bonus. The chances are honest, but they are built on few exams.

---

[Back: The test with 20 Haikus](13-the-haiku-test.md) | Page 14 of 16 | [Next: The 3D graph](15-the-3d-graph.md)

<sub>This work was done by Ridha. It is under the [MIT License](../LICENSE), for all use cases.</sub>
