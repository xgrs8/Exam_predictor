# Exam Predictor

**It reads the lectures and the old exams of a course, calculates the chance of every question, and writes the most likely final exam.**

## The 3D graph

[![The 3D graph of the whole calculation. It turns, and the path to the most likely exam lights up](preview.webp)](index.html)

This is the whole calculation in one picture. Every ball is a number, and every line means "**goes into**". Read it from left to right:

| Part | What it shows |
|---|---|
| **Data** | the lectures and the old exams that we counted |
| **Chance** | the formulas that make a chance from the counts |
| **Subjects** | 16 balls. A bigger ball has a bigger chance to come |
| **Questions** | 119 small balls, one for each question |
| **Forms** | 62 types of questions, with the chance of new numbers |
| **Places** | the rules of the exam: how many questions every main group gets |
| **Final exam** | the questions that won. This is the most likely exam |

Gold is first order equations, blue is Laplace, red is second order equations, and grey is data, formulas and rules.

**An example:** Q2 is *Inverse Laplace*. Its subject ball is the biggest one, because it has the highest chance: 88%. So it wins a place in the exam.

To turn the graph and click on every number, download [index.html](index.html) and open it in a browser. [Page 15](mathematical-foundation-and-steps/15-the-3d-graph.md) explains more.

## Does it work?

The course is *Engineering Mathematics I*. We hid each of the 7 old midterm exams once, predicted it from everything else, and then looked at it:

|  | Our 4 exams | Likely range | Random guesser |
|---|---:|---:|---:|
| Exactly the same question | **18%** | 8% to 29% | 12% |
| Same form, any numbers | **60%** | 49% to 73% | 35% |
| Same subject | **98%** | 94% to 100% | 86% |

So about 6 of 10 real questions had a form that a student had already practised with our 4 exams. That is better than a blind guesser, but 7 exams are few, so we don't call it proven. [Page 12](mathematical-foundation-and-steps/12-how-good-is-it.md) shows the whole test.

With 3 more exams on a [fixed template](mathematical-foundation-and-steps/17-the-fixed-template.md), where every place has its own subject, the 60% becomes **78%**. A blind guesser with as many questions gets 54%. The new exams don't guess better, they fill the holes of the first 4.

## The most likely exam

This is what comes out at the end, for a final with 6 big questions:

|  | Question | Subject |  | Chance |
|---|---|---|---|---:|
| Q1 | x y′ − y = x³ sin x | Integrating factor (IF) | new numbers | 15.4% |
| Q2 | L⁻¹{(4s − 12)/(s² − 2s + 17)} | Inverse Laplace | new numbers | 15.9% |
| Q3 | L⁻¹{1/(s²(s² + 1))} by convolution | Convolution | exact | 16.0% |
| Q4 | y″ − 5y′ + 6y = e^(3t), y(0) = 0, y′(0) = −2 | Solving D.E.s by Laplace | exact | 10.3% |
| Q5 | y″ + 4y′ + 3y = e^(2x) | D-operator | exact | 2.0% |
| Q6 | y′ = −4x/(y e^(x²)), y(0) = 2 | Separable | new numbers | 10.9% |

*Exact* means word for word from the lectures. For *new numbers* the chance belongs to the type of the question. All 4 exams with every step are on [page 9](mathematical-foundation-and-steps/09-building-the-exam.md), and you can print them from [results/](results/).

## The idea in one minute

1. **Count** every question in the lectures and in the old exams: 134, and 119 of them are different.
2. **Subject:** how big is it in the lectures, and how often was it asked? This gives a chance **P**.
3. **Copy or not?** Does the teacher take the exact lecture question, or does he change the numbers? This is the copy rate **C**.
4. **Question:** the chance that this one question comes word for word: `Exact = P × C × s`.
5. **Form:** the chance that this type comes with new numbers: `Changed = P × (1 − C) × K × F`.
6. **Exam:** every place goes to the subject with the best chance, and then to its best question.
7. **Test:** hide old exams, and let 20 small AI agents try to guess secret ones.

All formulas on one page: [formulas-on-one-page.md](mathematical-foundation-and-steps/formulas-on-one-page.md).

## Read it one by one

Start here if you want to understand everything. You need only school maths. The formula pages have a worked example, and a small exercise with its answer.

|  | Page | What it is about |
|---:|---|---|
| 1 | [The idea, and what we have](mathematical-foundation-and-steps/01-the-idea.md) | what we want, and what we have |
| 2 | [Counting the questions](mathematical-foundation-and-steps/02-counting-the-questions.md) | 134 questions, 119 different ones |
| 3 | [Probability from zero](mathematical-foundation-and-steps/03-probability-from-zero.md) | five rules, with dice and coins |
| 4 | [The chance of a subject](mathematical-foundation-and-steps/04-the-chance-of-a-subject.md) | S, L and P |
| 5 | [The copy rate](mathematical-foundation-and-steps/05-the-copy-rate.md) | exact question or new numbers? |
| 6 | [One exact question](mathematical-foundation-and-steps/06-one-exact-question.md) | Exact = P × C × s |
| 7 | [Forms and new numbers](mathematical-foundation-and-steps/07-forms-and-new-numbers.md) | Changed and Overall |
| 8 | [Two templates](mathematical-foundation-and-steps/08-two-templates.md) | 6 big questions, or 12 small ones |
| 9 | [Building the most likely exam](mathematical-foundation-and-steps/09-building-the-exam.md) | place by place, all 4 exams |
| 10 | [New questions with clean answers](mathematical-foundation-and-steps/10-new-questions.md) | backwards from a clean answer |
| 11 | [The answers, the lecture way](mathematical-foundation-and-steps/11-the-answers.md) | 135 checks by computer, and no mistake |
| 12 | [How good is it?](mathematical-foundation-and-steps/12-how-good-is-it.md) | every old exam hidden once |
| 13 | [The test with 20 Haikus](mathematical-foundation-and-steps/13-the-haiku-test.md) | 20 small AI agents and 42 secret exams |
| 14 | [What we found](mathematical-foundation-and-steps/14-what-we-found.md) | what works, what does not, and the limits |
| 15 | [The 3D graph](mathematical-foundation-and-steps/15-the-3d-graph.md) | how to read it |
| 16 | [Use it for your own course](mathematical-foundation-and-steps/16-your-own-course.md) | the same steps with your own numbers |
| 17 | [The fixed template](mathematical-foundation-and-steps/17-the-fixed-template.md) | 3 more exams, every place has its own subject |

In a hurry? Read pages 1, 7, 9 and 12.

## What is in this repository

| Folder | What you find there |
|---|---|
| [mathematical-foundation-and-steps/](mathematical-foundation-and-steps/) | the 17 pages above and the formula sheet |
| [data/](data/) | all numbers as CSV tables: subjects, questions, forms, exams, tests |
| [exams/](exams/) | **the best two exams** with their answers: the most likely one (exam 3), and the most likely one with the fixed template (exam 5). Start with them if you have little time |
| [results/](results/) | the finished files: 5 Excel files, the practice exams and their answers as PDF |
| [tests/](tests/) | the experiments behind every number inside the formulas, and the whole [test with 20 Haikus](tests/haiku-test/) |
| [index.html](index.html) | the 3D graph |

## Use it for your own course

[Page 16](mathematical-foundation-and-steps/16-your-own-course.md) shows how to do the same with your own lectures and old exams, step by step.

## Be honest with yourself

- A chance is not a promise. The most likely exam is one exam out of many.
- There was no old **final** here, only midterms. The second part of the course is predicted from the lectures alone.
- A new teacher has new habits.
- Learn the subject. The chances only tell you where to start.

## License

This work was done by Ridha. It is under the [MIT License](LICENSE), for all use cases. The license covers the code, the pages and the calculations. The lecture and exam questions belong to the teachers.

*Made in December 2026 by a second-year student and Claude, in one long chat. The lecture files and the photos of the exams are not in this repository, because they belong to the teachers. Only the questions are here, as typed maths.*
