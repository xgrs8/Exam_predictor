# 1. The idea, and what we have

<sub>[Back: start](../README.md) | Page 1 of 17 | [Next: Counting the questions](02-counting-the-questions.md)</sub>

A teacher has about 100 questions in his lectures. He puts 6 of them into the final, or 12 small ones. Nobody can know which ones.

But the choice is not blind. Some subjects are bigger than others. Some come every year. Some questions come exactly like in the lecture, others come with new numbers. All of this can be **counted**, and what can be counted can become a **chance**.

So the goal is not to say "question 90 will come". The goal is to say "question 90 has a chance of 10.3%", for every single question, and to build the most likely exam from these chances.

## The course

Engineering Mathematics I, second year. It teaches differential equations and the Laplace transform.

| What we have | How much |
|---|---:|
| Lecture files | 6 PDFs with 121 pages |
| Pages that really teach a subject | 106 |
| Old midterm exams (mids) | 7, with 31 questions |
| Old quizzes | 5, with 8 questions |
| Old final exams | none |

The other 15 pages are titles, contents, a general introduction, references and end pages.

**No old final** is the biggest gap. A mid asks only the first part of the course. For the second part (simultaneous equations and second order equations) nobody has ever seen an exam question here, so everything about it comes from the lectures alone. Keep this in mind on every page.

## The way from start to finish

| Step | What happens | Page |
|---|---|---|
| Count | write down every question, with its subject and where it came | [2](02-counting-the-questions.md) |
| Learn the tools | five rules of probability, from zero | [3](03-probability-from-zero.md) |
| Subject | how likely is each subject? | [4](04-the-chance-of-a-subject.md) |
| Copy | how often is an exam question exactly a lecture question? | [5](05-the-copy-rate.md) |
| Question | how likely is one exact question? | [6](06-one-exact-question.md) |
| Form | how likely is a question with new numbers? | [7](07-forms-and-new-numbers.md) |
| Templates | the final can have two shapes | [8](08-two-templates.md) |
| Build | choose the questions of the most likely exam, place by place | [9](09-building-the-exam.md) |
| New numbers | make new questions that are easy to solve by hand | [10](10-new-questions.md) |
| Answers | solve everything the way the lectures do it | [11](11-the-answers.md) |
| Test 1 | hide each old mid and look how much we would have known | [12](12-how-good-is-it.md) |
| Test 2 | 20 small AI agents try to guess secret exams | [13](13-the-haiku-test.md) |
| Learn from it | what we found, what we threw away, what is still weak | [14](14-what-we-found.md) |

## Words that we use everywhere

| Word | What it means |
|---|---|
| Subject | one method of the course, for example *Convolution*. There are 16 |
| Form | the shape of a question, without its numbers. `y″ + 3y′ + 2y = eᵗ` and `y″ − y = e²ᵗ` have the same form |
| Copy | an exam question that is word for word in the lectures |
| Exact | the chance that this question comes word for word |
| Changed | the chance that this form comes with new numbers |
| Overall | Exact and Changed together |
| Place | one question of the exam. The final has 6 places, or 12 small ones |
| Mid | a midterm exam. It asks several subjects |
| Quiz | a short test with one or two questions |

> **In short:** we want an honest chance for every question. We have good data for the first part of the course and only the lectures for the second part.

---

[Back: start](../README.md) | Page 1 of 17 | [Next: Counting the questions](02-counting-the-questions.md)

<sub>This work was done by Ridha. It is under the [MIT License](../LICENSE), for all use cases.</sub>
