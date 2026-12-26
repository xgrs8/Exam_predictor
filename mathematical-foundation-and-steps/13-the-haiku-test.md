# 13. The test with 20 Haikus

<sub>[Back: How good is it?](12-how-good-is-it.md) | Page 13 of 17 | [Next: What we found](14-what-we-found.md)</sub>

The test on the last page is our own test with our own formula. We wanted a second one with **somebody else** as the guesser. So 20 AI agents (Claude Haiku 5.5, a small and quick model) tried to predict exams that only the computer knew.

## The question of the test

Is somebody who has our method better than somebody who has only the lectures?

## How it was done

1. **Secret exams first.** Before any agent started, the computer made 42 secret exams and locked them with a fingerprint, so that nobody could change them later:
   - our 2 most likely exams,
   - 20 random exams, drawn by our chances,
   - 20 *pure* random exams, where every lecture question had the same chance.
2. **Two teams.** 10 Haikus got only the lectures. The other 10 got the lectures **and our method**: the chances and the rules of [page 9](09-building-the-exam.md). Nobody was told about the old mids or about the test.
3. **Everybody wrote 4 exams:** the most likely and a random one for both templates. That makes 720 questions.
4. **Blind marking.** All questions went into one mixed list, without the team. A question is *right* if it has the same form as a secret question, or is exactly the same.

## The result

**Right: the same form, or exactly the same**

| Test | Template | Places | Lectures only | With our method | Random guesser | Our own exams | Luck alone |
|---|---|---:|---:|---:|---:|---:|---:|
| Most likely exam against our most likely secret exam | 1 | 6 | 2.2 | **4.0** | 0.8 | – | under 0.1% |
| Most likely exam against our most likely secret exam | 2 | 12 | 3.5 | **7.2** | 3.1 | – | under 0.1% |
| Random exam against the random secrets | 1 | 6 | 0.6 | **1.3** | 0.6 | 1.2 | under 0.1% |
| Random exam against the random secrets | 2 | 12 | 3.0 | **3.1** | 2.8 | 2.0 | 87.1% |
| Most likely exam against the random secrets | 1 | 6 | 1.3 | **1.7** | 0.6 | 1.9 | 0.1% |
| Most likely exam against the random secrets | 2 | 12 | 3.5 | **4.4** | 2.8 | 4.1 | under 0.1% |
| All 4 exams together against the random secrets | 1 | 6 | 3.2 | **4.7** | 2.7 | 5.4 | under 0.1% |
| All 4 exams together against the random secrets | 2 | 12 | 6.3 | **7.6** | 5.8 | 9.3 | under 0.1% |
| All 4 exams together against the pure random secrets | 1 | 6 | 2.4 | **3.1** | 3.9 | 3.6 | under 0.1% |
| All 4 exams together against the pure random secrets | 2 | 12 | 5.8 | **5.8** | 7.2 | 6.3 | 72.9% |

**Exactly the same question**

| Test | Template | Places | Lectures only | With our method | Random guesser | Our own exams | Luck alone |
|---|---|---:|---:|---:|---:|---:|---:|
| Most likely exam against our most likely secret exam | 1 | 6 | 0.0 | **1.5** | 0.2 | – | under 0.1% |
| Most likely exam against our most likely secret exam | 2 | 12 | 0.2 | **2.7** | 0.8 | – | under 0.1% |
| Random exam against the random secrets | 1 | 6 | 0.0 | **0.2** | 0.1 | 0.1 | 3.3% |
| Random exam against the random secrets | 2 | 12 | 0.0 | **0.4** | 0.7 | 0.6 | under 0.1% |
| Most likely exam against the random secrets | 1 | 6 | 0.0 | **0.3** | 0.1 | 0.5 | under 0.1% |
| Most likely exam against the random secrets | 2 | 12 | 0.1 | **0.7** | 0.7 | 0.5 | under 0.1% |
| All 4 exams together against the random secrets | 1 | 6 | 0.0 | **0.7** | 0.7 | 0.9 | under 0.1% |
| All 4 exams together against the random secrets | 2 | 12 | 0.1 | **1.3** | 1.7 | 1.8 | under 0.1% |
| All 4 exams together against the pure random secrets | 1 | 6 | 0.0 | **0.8** | 2.0 | 1.0 | under 0.1% |
| All 4 exams together against the pure random secrets | 2 | 12 | 0.2 | **1.8** | 4.0 | 1.8 | under 0.1% |

*Luck alone* says how often two random teams would differ so much. Under 5% is a clear difference.

## What it shows

- **The method can be used by others.** With our rules, the Haikus found 4.0 of 6 questions of the most likely exam, and 7.2 of 12. With the lectures alone they found 2.2 and 3.5.
- **The lectures alone give almost no exact questions.** The Haikus without our method nearly always changed the numbers. They did not know that this teacher copies.
- **The set of 4 exams helps most.** All 4 exams together met 4.7 of 6 questions of a random secret, against 3.2 without the method.
- **The best guess helps against random exams too.** Our most likely exam met 1.9 of 6 questions of a random secret exam. A random guesser met 0.6.
- **It does not help everywhere.** For the *random* exam in Template 2, the Haikus with and without our method were equal (3.1 and 3.0 of 12).

## What it does not show

- **Not that the real final follows our chances.** The secret exams were made *with* our chances. If our chances are wrong, both the secret and team B are wrong in the same way. The honest number for real exams is on [page 12](12-how-good-is-it.md).
- **When every question is equal, nobody can be clever.** Against the pure random secrets, a blind guesser was even better than the Haikus (3.9 of 6 against 3.1), because he spreads his questions over the whole course. That is how it should be: a method can only win if the teacher has habits.

## The real mids

Team A never heard of the old mids, so for them the 7 real mids are a fair test too. Of 31 real questions, with 4 exams each:

|  | Right (of 31) | Exactly the same |
|---|---:|---:|
| Haikus with the lectures only | 12.4 | 0.4 |
| **Our formula, mid hidden** | **18.5** | **5.5** |
| Random guesser | 10.8 | 3.8 |

Our formula is counted with the mid hidden. Team B is not in this table, because its chances were made from these mids.

All 720 questions, every secret exam and every score are in [results/7-haiku-test.xlsx](../results/7-haiku-test.xlsx) and in [data/](../data/). The plan, the exact tasks, the 20 answers and the program that marks them are in [tests/haiku-test/](../tests/haiku-test/).

> **In short:** with our method the Haikus were about twice as good at finding the most likely exam. The test shows that the method is clear and useful. It can't show that the real teacher follows it.

---

[Back: How good is it?](12-how-good-is-it.md) | Page 13 of 17 | [Next: What we found](14-what-we-found.md)

<sub>This work was done by Ridha. It is under the [MIT License](../LICENSE), for all use cases.</sub>
