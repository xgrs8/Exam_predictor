# The test with 20 Haikus: every detail

20 small AI agents (Claude Haiku 5.5) tried to guess secret final exams. 10 of them had only the lectures. The other 10 had the lectures **and our method**. [Page 13](../../mathematical-foundation-and-steps/13-the-haiku-test.md) explains the result. This folder has everything behind it, so you can check it yourself.

## What is here

| File | What it is |
|---|---|
| [plan.md](plan.md) | the plan, written before the first agent started |
| [secret-exams.json](secret-exams.json) | the 42 secret exams |
| [task-lectures-only.md](task-lectures-only.md) | the exact task of Haikus 1 to 10 |
| [task-with-our-method.md](task-with-our-method.md) | the exact task of Haikus 11 to 20. It has only one more sentence, and one more file to read |
| [method.md](method.md) | that file: our chances and rules |
| [answers/](answers/) | the 20 answers, exactly as the agents saved them. `why` is their own explanation |
| [forms.py](forms.py) | the rules that give every written question its form |
| [haiku_test.py](haiku_test.py) | marks everything again and prints all results |

In the task files only the folder name is replaced, and the license line at the end is new.

The agents also got one file that is not here: the text of the lectures, with the 95 lecture questions typed clearly, each with its answer. The lectures belong to the teachers. The questions themselves are in [questions.csv](../../data/questions.csv).

## Run it again

```bash
python tests/haiku-test/haiku_test.py
```

It needs nothing but Python, and takes about one minute. It reads the 20 answers, marks all 720 questions, and compares the results with [haiku-results.csv](../../data/haiku-results.csv). No AI is needed for that.

## How the test was made

1. **The secret exams came first.** There are 42, with 378 questions:

   | Name | How many | What it is |
   |---|---:|---|
   | L1, L2 | 2 | our most likely exam for Template 1 and for Template 2 |
   | C1-1 to C2-10 | 20 | random exams, drawn by our chances. 10 for each template |
   | N1-1 to N2-10 | 20 | *pure* random exams, where every lecture question has the same chance. 10 for each template |

2. **They were locked** with a fingerprint (SHA-256). If somebody changes one letter of the file, the fingerprint is another one:
   `6f9aa6bfb925e095ce7457d706c725dcd1c31b70818b926305c5af1519541508`
3. **Every agent worked alone**, in its own folder with a name that says nothing about its team. The task forbids to open other folders or to use the web, and nobody was told about the old mids or about the test.
4. **Every agent wrote 4 exams:** the most likely one and a random one, for both templates. That is 6 + 6 + 12 + 12 = 36 questions, and 720 for all agents.
5. **The marking was blind.** The rules in [forms.py](forms.py) see only the question and the method that the agent named, never the agent or its team.

## How a question is marked

| Word | Meaning |
|---|---|
| *exactly the same* | the same maths, and the same method |
| *right* | the same form with other numbers, or exactly the same |
| *unknown form* | the question has a shape that is not one of our 62 forms |

Every question can be used only once. If an agent wrote the same form two times, and the secret exam has it once, it counts once. For the 7 real mids it is simpler: a mid question is right if its form is somewhere in the 36 questions of the agent.

**The random guesser** takes lecture questions, all with the same chance, and never the same form twice in one exam. We let 20,000 of them guess for single exams, and 4,000 for the 4 exams together. The plan said 10,000.

**Luck alone** looks at all 184,756 ways to split the 20 Haikus into two teams of 10. It says how many of them have a gap at least as big as the real one. Under 5% is a clear difference.

## Every Haiku

*T1* and *T2* are its most likely exams against our most likely secret exams. The last three columns are about all its 36 questions.

| Haiku | In Excel | Team | T1 right (of 6) | T1 exactly | T2 right (of 12) | T2 exactly | Real mids right (of 31) | Copied from the lectures (of 36) | Different forms |
|---|---|---|---:|---:|---:|---:|---:|---:|---:|
| [Haiku 1](answers/haiku-01.json) | A5 | lectures only | 3 | 0 | 5 | 0 | 14 | 1 | 18 |
| [Haiku 2](answers/haiku-02.json) | A6 | lectures only | 2 | 0 | 5 | 1 | 11 | 2 | 20 |
| [Haiku 3](answers/haiku-03.json) | A9 | lectures only | 1 | 0 | 2 | 0 | 10 | 1 | 19 |
| [Haiku 4](answers/haiku-04.json) | A2 | lectures only | 3 | 0 | 4 | 0 | 11 | 0 | 18 |
| [Haiku 5](answers/haiku-05.json) | A1 | lectures only | 3 | 0 | 3 | 0 | 15 | 0 | 20 |
| [Haiku 6](answers/haiku-06.json) | A10 | lectures only | 2 | 0 | 4 | 1 | 14 | 13 | 22 |
| [Haiku 7](answers/haiku-07.json) | A3 | lectures only | 2 | 0 | 2 | 0 | 12 | 0 | 24 |
| [Haiku 8](answers/haiku-08.json) | A8 | lectures only | 2 | 0 | 3 | 0 | 13 | 0 | 20 |
| [Haiku 9](answers/haiku-09.json) | A4 | lectures only | 2 | 0 | 3 | 0 | 12 | 0 | 17 |
| [Haiku 10](answers/haiku-10.json) | A7 | lectures only | 2 | 0 | 4 | 0 | 12 | 1 | 19 |
| [Haiku 11](answers/haiku-11.json) | B5 | with our method | 5 | 2 | 8 | 4 | 20 | 18 | 26 |
| [Haiku 12](answers/haiku-12.json) | B2 | with our method | 5 | 2 | 7 | 2 | 19 | 18 | 26 |
| [Haiku 13](answers/haiku-13.json) | B9 | with our method | 3 | 1 | 7 | 3 | 20 | 14 | 26 |
| [Haiku 14](answers/haiku-14.json) | B6 | with our method | 3 | 0 | 6 | 0 | 20 | 3 | 26 |
| [Haiku 15](answers/haiku-15.json) | B4 | with our method | 4 | 2 | 6 | 1 | 22 | 17 | 25 |
| [Haiku 16](answers/haiku-16.json) | B10 | with our method | 5 | 2 | 7 | 3 | 19 | 8 | 22 |
| [Haiku 17](answers/haiku-17.json) | B8 | with our method | 3 | 1 | 8 | 3 | 23 | 10 | 27 |
| [Haiku 18](answers/haiku-18.json) | B7 | with our method | 3 | 1 | 8 | 4 | 20 | 17 | 23 |
| [Haiku 19](answers/haiku-19.json) | B3 | with our method | 5 | 2 | 8 | 4 | 23 | 20 | 24 |
| [Haiku 20](answers/haiku-20.json) | B1 | with our method | 4 | 2 | 7 | 3 | 19 | 19 | 24 |

- **The method makes them copy more.** The Haikus with our method took 14.4 of 36 questions word for word from the lectures. The others took 1.8.
- **Two did not do like their team.** Haiku 6 copied 13 questions without our method, and Haiku 14 copied only 3 with it.
- **The real mids are not fair for Haikus 11 to 20**, because the chances in their file were made from these mids. Their number is here only to be complete.

All other results are in the two tables of [page 13](../../mathematical-foundation-and-steps/13-the-haiku-test.md), and in [7-haiku-test.xlsx](../../results/7-haiku-test.xlsx). The Haikus have other names there: see the column *In Excel*.

## What to keep in mind

- The secret exams were made with **our** chances. So the test shows that others can use the method. It does not show that the real teacher follows it.
- All 20 are the same small model. Other models or real students can be different.
- If you ask the agents again, they will write other questions. The marking is always the same, the agents are not.
- We could not watch the agents all the time. That they stayed in their own folder is a rule of the task, not something that we measured.

---

[Back: the experiments](../README.md) | [Page 13: the result](../../mathematical-foundation-and-steps/13-the-haiku-test.md)

<sub>This work was done by Ridha. It is under the [MIT License](../../LICENSE), for all use cases.</sub>
