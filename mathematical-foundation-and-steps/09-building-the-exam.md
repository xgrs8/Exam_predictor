# 9. Building the most likely exam

<sub>[Back: Two templates](08-two-templates.md) | Page 9 of 17 | [Next: New questions with clean answers](10-new-questions.md)</sub>

Every subject, question and form has its chance. Now we choose the questions, place by place.

## Step 1. How many places does each main group get?

The course has three main groups. Their size in the lectures is the sum of S over their subjects. We leave out the two subjects that are only steps, and make the rest 100%:

| Main group | Sum of S | Share | 6 places × share | **Gets** | 12 places × share | **Gets** |
|---|---:|---:|---:|---:|---:|---:|
| First order | 24.7% | 27.0% | 1.62 | 1 | 3.25 | 3 |
| Laplace | 44.7% | 48.9% | 2.94 | 3 | 5.87 | 6 |
| Second order | 22.0% | 24.0% | 1.44 | 1 | 2.88 | 3 |
| Open place |  |  |  | 1 |  | 0 |

Whole places first: Laplace gets 2, the others get 1 each. Then the biggest rest gets the next place: Laplace has 0.94 left, so it gets a third one. One place is still free, and First order (0.62) and Second order (0.44) are close. So it stays an **open place**, and the chances decide.

In Template 2 the rests are clear: 3, 6 and 3.

**Why don't the old mids decide this?** Because a mid is not a final. All 7 mids together asked nothing from the second order chapter, but the final will. The mids tell us *what* a subject looks like. The lectures tell us *how much* of the exam it gets.

## Step 2. The rules

| Rule | Why |
|---|---|
| Every place goes to the subject with the top chance | it is the best single guess |
| A subject comes at most twice, and the second time it counts much less | the teacher wants to test the whole course |
| A form never comes twice | two equal questions test nothing new |
| Copy rate 50% or more: the exact question with the best Exact chance | this subject is usually copied |
| Copy rate under 50%: the form with the best Overall chance, with new numbers | this subject usually gets new numbers |
| The size of the question fits the marks | 10 marks need a full question |
| Equal chances: the better size, then a draw | somebody has to choose |

**The second question of a subject.** The chance that the same subject takes two places is about P²/2 for Template 1 and P² for Template 2. *Inverse Laplace* has P = 87.8%, so a second one counts 0.878²/2 = 38.6%.

## Step 3. Exam 1, place by place

This is the most likely exam in Template 1. For every place you see who wanted it.

| Place | Group | Who wanted it | What was taken |
|---|---|---|---|
| Q1 | First order | **Integrating factor (IF) 43.4%**, Separable 36.4%, Bernoulli 15.8%, Direct integration 6.4% | C = 43%, so new numbers: form *x y′ + a y = f(x)* |
| Q2 | Laplace | **Inverse Laplace 87.8%**, Solving D.E.s by Laplace 62.8%, Convolution 48.1%, Simultaneous D.E.s 28.1% | C = 27%, so new numbers: form *(ps + q)/(s² + bs + c), completing the square* |
| Q4 | Laplace | **Solving D.E.s by Laplace 62.8%**, Convolution 48.1%, Inverse Laplace 38.6% (again), Simultaneous D.E.s 28.1% | C = 57%, so exact: no. 90 |
| Q3 | Laplace | **Convolution 48.1%**, Inverse Laplace 38.6% (again), Simultaneous D.E.s 28.1%, Properties (proofs) 24.2% | C = 67%, so exact: no. 84 |
| Q5 | Second order | **D-operator 52.1%**, Undetermined coefficients 31.0% | C = 50%, so exact: no. 116, drawn from 2 equal ones |
| Q6 | Open place | **Separable 36.4%**, Undetermined coefficients 31.0%, Bernoulli 15.8%, D-operator 13.6% (again) | C = 29%, so new numbers: form *y′ = f(x)·yⁿ* |

Look at place Q3: *Inverse Laplace* would like to come again, but its second question counts only 38.6%, and *Convolution* has 48.1%. So Convolution wins.

And at place Q6, the open one: *Separable* wins against *Undetermined coefficients*, 36.4% to 31.0%.

## Step 4. Exam 3, the most likely one in Template 2

The same rules with 12 places. Here the parts are mixed in the end, because A and B can be any two subjects.

| Place | Group | Who wanted it | What was taken |
|---|---|---|---|
| Q5A | First order | **Integrating factor (IF) 67.9%**, Separable 59.6%, Bernoulli 29.0% | C = 43%, so new numbers: form *x y′ + a y = f(x)* |
| Q2B | First order | **Separable 59.6%**, Bernoulli 29.0%, Integrating factor (IF) 18.8% (again) | C = 29%, so new numbers: form *y′ = f(x)·yⁿ* |
| Q3B | First order | **Bernoulli 29.0%**, Integrating factor (IF) 18.8% (again), Separable 13.3% (again) | C = 33%, so new numbers: form *y′ + P(x)y = Q(x)yⁿ* |
| Q6A | Laplace | **Inverse Laplace 98.5%**, Solving D.E.s by Laplace 86.2%, Convolution 73.1% | C = 27%, so new numbers: form *(ps + q)/(s² + bs + c), completing the square* |
| Q3A | Laplace | **Solving D.E.s by Laplace 86.2%**, Inverse Laplace 77.2% (again), Convolution 73.1% | C = 57%, so exact: no. 91 (no. 90 is better, but Exam 1 has it) |
| Q2A | Laplace | **Inverse Laplace 77.2%** (again), Convolution 73.1%, Properties (calculations) 54.1% | C = 27%, so new numbers: form *N(s)/((s − a)²(s − b)), squared factor* |
| Q5B | Laplace | **Convolution 73.1%**, Properties (calculations) 54.1%, Definition (proofs) 52.8% | C = 67%, so exact: no. 85 (no. 84 is better, but Exam 1 has it) |
| Q4B | Laplace | **Properties (calculations) 54.1%**, Definition (proofs) 52.8%, Simultaneous D.E.s 48.3% | C = 20%, so new numbers: form *Shifting: L{e^(at) f(t)}* |
| Q6B | Laplace | **Definition (proofs) 52.8%**, Simultaneous D.E.s 48.3%, Solving D.E.s by Laplace 39.5% (again) | C = 71%, so exact: no. 43 |
| Q4A | Second order | **D-operator 77.1%**, Undetermined coefficients 52.3%, Homogeneous 41.8% | C = 50%, so exact: no. 110, drawn from 3 equal ones |
| Q1B | Second order | **Undetermined coefficients 52.3%**, Homogeneous 41.8%, D-operator 27.2% (again) | C = 50%, so exact: no. 102, drawn from 2 equal ones |
| Q1A | Second order | **Homogeneous 41.8%**, D-operator 27.2% (again), Undetermined coefficients 9.6% (again) | C = 50%, so exact: no. 99, drawn from 3 equal ones |

*Inverse Laplace* comes twice here, with two different forms, because its second question still counts P² = 77.2%.

## Step 5. The random exams

The most likely exam is one exam out of many. So for every template there is also a **random** one. It is not blind: every place is drawn like in a lottery, where each subject has as many tickets as its chance says. And it uses other forms than the most likely exams, so that a student practises more.

One more rule for the whole set of 4 exams: no subject with a chance over 20% may be missing, and lecture questions that came twice must be somewhere in it. If not, we draw again.

## The four exams

The chance next to an exact question is its Exact chance. Next to a question with new numbers it is the Overall chance of its form.

### Exam 1: Template 1, most likely

|  | Question | Subject | Taken as | Chance |
|---|---|---|---|---:|
| Q1 | x y′ − y = x³ sin x | Integrating factor (IF) | new numbers, like no. 23 | 15.4% |
| Q2 | L⁻¹{(4s − 12)/(s² − 2s + 17)} | Inverse Laplace | new numbers, like no. 82 | 15.9% |
| Q3 | L⁻¹{1/(s²(s² + 1))} by convolution | Convolution | exact, no. 84 | 16.0% |
| Q4 | y″ − 5y′ + 6y = e^(3t), y(0) = 0, y′(0) = −2 | Solving D.E.s by Laplace | exact, no. 90 | 10.3% |
| Q5 | y″ + 4y′ + 3y = e^(2x) | D-operator | exact, no. 116 | 2.0% |
| Q6 | y′ = −4x/(y e^(x²)), y(0) = 2 | Separable | new numbers, like no. 11 | 10.9% |

### Exam 2: Template 1, random

|  | Question | Subject | Taken as | Chance |
|---|---|---|---|---:|
| Q1 | y′ + y = e^(−x), y(0) = 1 | Integrating factor (IF) | exact, no. 20 | 2.3% |
| Q2 | L⁻¹{(2s² − 11s + 12)/(s³ − 5s² + 6s)} | Inverse Laplace | new numbers, like no. 79 | 9.9% |
| Q3 | y″ − 3y′ + 2y = 4t, y(0) = 5, y′(0) = 7 | Solving D.E.s by Laplace | new numbers, like no. 87 | 9.8% |
| Q4 | x′ + 3y = 5 cos 2t, y′ + 3x = sin 2t, x(0) = 0, y(0) = −1 | Simultaneous D.E.s | new numbers, like no. 94 | 23.4% |
| Q5 | y″ + 3y′ + 2y = sin 2x | D-operator | exact, no. 118 | 2.0% |
| Q6 | y′ = y² + 9, y(1) = 0 | Separable | new numbers, like no. 10 | 4.3% |

### Exam 3: Template 2, most likely

|  | Question | Subject | Taken as | Chance |
|---|---|---|---|---:|
| Q1&nbsp;A | y″ + y′ + y = 0 | Homogeneous | exact, no. 99 | 7.7% |
| Q1&nbsp;B | y″ − 5y′ + 6y = x² | Undetermined coefficients | exact, no. 102 | 6.1% |
| Q2&nbsp;A | L⁻¹{(3s − 5)/((s − 1)²(s − 3))} | Inverse Laplace | new numbers, like no. 78 | 25.0% |
| Q2&nbsp;B | y′ = 4x y², y(0) = 1/4 | Separable | new numbers, like no. 7 | 20.6% |
| Q3&nbsp;A | y′ − 5y = 0, y(π) = 2 | Solving D.E.s by Laplace | exact, no. 91 | 19.5% |
| Q3&nbsp;B | y′ − (5/(2x))y = 6x y^(−1) | Bernoulli | new numbers, like no. 29 | 23.7% |
| Q4&nbsp;A | (D² + 2D − 3){e^(2x) sin x} | D-operator | exact, no. 110 | 4.0% |
| Q4&nbsp;B | Find L{6t² e^(−3t) cosh 3t} | Properties | new numbers, like no. 62 | 13.7% |
| Q5&nbsp;A | x y′ − 3y = x³ | Integrating factor (IF) | new numbers, like no. 24 | 28.4% |
| Q5&nbsp;B | L⁻¹{1/(s(s + 3))} by convolution | Convolution | exact, no. 85 | 29.5% |
| Q6&nbsp;A | L⁻¹{(s + 2)/(s² − 4s + 20)} | Inverse Laplace | new numbers, like no. 76 | 29.3% |
| Q6&nbsp;B | Prove that L{e^(at)} = 1/(s − a) | Definition (proofs) | exact, no. 43 | 6.3% |

### Exam 4: Template 2, random

|  | Question | Subject | Taken as | Chance |
|---|---|---|---|---:|
| Q1&nbsp;A | cos x · y′ + sin x · y = 1, y(π) = 2 | Integrating factor (IF) | exact, no. 15 | 2.3% |
| Q1&nbsp;B | Prove that L{f(t)/t} = ∫ F(s) ds, from s to ∞ | Properties | exact, no. 59 | 8.4% |
| Q2&nbsp;A | L⁻¹{8s/(s² + 16)²} | Inverse Laplace | new numbers, like no. 83 | 9.9% |
| Q2&nbsp;B | (x² + 3) y′ + 2xy = x | Integrating factor (IF) | new numbers, like no. 25 | 10.8% |
| Q3&nbsp;A | L⁻¹{4s/(s − 2)³} | Inverse Laplace | new numbers, like no. 69 | 8.0% |
| Q3&nbsp;B | y″ − 3y′ − 4y = 0 | Homogeneous | new numbers, like no. 97 | 12.7% |
| Q4&nbsp;A | sin x/(1 + y) · y′ = cos x | Separable | exact, no. 8 | 10.1% |
| Q4&nbsp;B | Prove that L{e^(at) f(t)} = F(s − a) | Properties | exact, no. 55 | 8.4% |
| Q5&nbsp;A | L⁻¹{1/(s² + 9)²} by convolution | Convolution | new numbers, like no. 86 | 7.7% |
| Q5&nbsp;B | y″ − 5y′ + 6y = 24 | Undetermined coefficients | exact, no. 100 | 3.1% |
| Q6&nbsp;A | y″ + 4y′ + 3y = 0, y(0) = −3, y′(0) = 7 | Solving D.E.s by Laplace | new numbers, like no. 88 | 18.7% |
| Q6&nbsp;B | y″ + 6y′ + 9y = 2e^(2x) | Undetermined coefficients | exact, no. 104 | 6.1% |

You can print them: [results/5-practice-exams.pdf](../results/5-practice-exams.pdf). Three more exams, where every place has its own subject, are on [page 17](17-the-fixed-template.md).

> **In short:** the lectures give the places, the chances choose the subjects, the copy rate says "exact or new numbers", and the best question of the subject wins.

---

[Back: Two templates](08-two-templates.md) | Page 9 of 17 | [Next: New questions with clean answers](10-new-questions.md)

<sub>This work was done by Ridha. It is under the [MIT License](../LICENSE), for all use cases.</sub>
