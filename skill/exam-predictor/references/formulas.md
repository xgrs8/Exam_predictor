# The formulas, with worked examples

All examples are from Engineering Mathematics I (`examples/math1`): 106 lecture pages that teach a subject, 95 lecture questions, 7 mids, 5 quizzes, 39 exam questions. When you explain a number to the user, use the same steps with the numbers of his course.

| Letter | What it is | Example, inverse Laplace |
|---|---|---|
| S | share of the subject in the lectures | 9.6% |
| L | chance from the lectures alone | 45.3% |
| k, n | asked in k of the n old exams that could ask it | 7 of 7 |
| P | chance of the subject | 87.8% |
| C | copy rate: how often its exam questions are exactly lecture questions | 27.3% |
| s | share of one question inside its subject | 2/15 |
| Exact | this lecture question comes word for word | 3.2% |
| K | a question that is no copy has a form that we know | 66.7% |
| F | share of one form inside its subject | 21.6% |
| Changed | this form comes with new numbers | 9.2% |
| Overall | this form comes in any way | 15.9% |

## 1. The lectures: S and L

```
S = half of (pages of the subject / all pages) + half of (its lecture questions / all lecture questions)
L = 1 − (1 − S)^6
```

S is how big the subject is. If a teacher picks one question blindly from his lectures, S is the chance that it is this subject. The final has 6 places, so L is the chance that at least one of 6 blind picks hits the subject. The power is the number of places of the smallest template.

Inverse Laplace: 8 of 106 pages, 11 of 95 questions. S = ½ (0.0755 + 0.1158) = 9.6%. L = 1 − 0.9044⁶ = 45.3%.

A subject that is not in the lectures at all gets L = 1%, not 0, because old exams show that it can happen.

## 2. The old exams: P

```
P = (k + 2L) / (n + 2)
```

k of n old exams asked the subject. The 2 means that the lectures count like two more exams. Without them, a subject that came in 7 of 7 would get 100%, and one that came in 0 of 7 would get 0%. Both are wrong after only 7 exams. This is the rule of Laplace (add a small number of imagined cases), with the lectures in place of a coin.

Inverse Laplace: (7 + 2 × 0.453) / (7 + 2) = 87.8%.
Exact equations: 0 of 7, L = 18.8%: (0 + 0.376) / 9 = 4.2%.

n counts only the full exams that **could** ask the subject. A mid before the second half of the course can't ask the second half. For those subjects n = 0, and P = L: the lectures alone. Quizzes don't count in n, because a quiz asks only one subject.

The priority file also gives every subject a kind: **Fixed** (at least 90% sure that it comes in more than half of the exams: the part of the beta distribution with k + 2L and n − k + 2(1 − L) that lies above ½), **Rotating** (it came in 30% or more), **Rare** (less often), **Method only** (never asked alone, only needed inside), **Not seen**, **Not tested yet** (no old exam could ask it) and **Too few exams** (fewer than 4 could ask it).

A subject with both proofs and calculations is split into two parts, because exams copy proofs much more often. Properties: 5 exam questions, 2 of them proofs. Proofs get (2 + 1)/(5 + 2) = 42.9% of P, calculations 57.1%.

## 3. The copy rate: C

```
C = (copied + 1) / (asked + 2)
```

Of all exam questions of this subject, how many were exactly lecture questions? The +1 and +2 are the same idea as above: with no data C is 50%, and it moves with every exam question. Quizzes count here too. All proofs of the course share one rate.

Inverse Laplace: 9 questions asked, 2 copied: 3/11 = 27.3%. Convolution: 4 asked, 3 copied: 4/6 = 66.7%. Proofs: 5 asked, 4 copied: 5/7 = 71.4%.

## 4. One exact question

```
s     = weight of the question / sum of the weights in its subject       (homework 2, solved 1)
Exact = P × C × s
```

Homework counts twice because homework questions came more than twice as often as solved ones: 6 of 19 (32%) against 7 of 51 (14%).

Question 90, y″ − 5y′ + 6y = e^(3t) by Laplace, a homework question. P = 62.8%, C = 57.1%, the weights of its subject are 2 + 2 + 1 + 1 + 1 = 7. Exact = 0.628 × 0.571 × 2/7 = 10.3%.

An exam question that is not in the lectures can also come again: Exact = P × (1 − C) × Z / (number of such questions in the subject), with Z = (repeats + 1)/(all + 3) = 1/27 = 3.7%.

## 5. One form with new numbers

```
K       = (known + 1) / (all exam questions that were no copies + 3)
F       = (times this form came + 10 / number of forms) / (times the subject was asked + 10)
Changed = P × (1 − C) × K × F
Overall = (sum of Exact over the questions of the form) + Changed
```

- K: 24 exam questions were no copies. 17 of them had a form that was already in the bank. K = 18/27 = 66.7%. The rest is really new, and nobody can predict it.
- F: every form starts with an equal small share, together worth 10 questions. Then the old exams move it.

Completing the square (form 39): it came 3 times in 9 inverse Laplace questions, and the subject has 9 forms. F = (3 + 10/9)/(9 + 10) = 21.6%. Changed = 0.878 × 0.727 × 0.667 × 0.216 = 9.2%. Its three questions have Exact 3.2% + 3.2% + 0.3% = 6.7%. Overall = 15.9%.

**The question that the user will ask:** "Why has this one 15% and never came, and that one 6% and came twice?" Because Overall is about the **form**, not about the one question, and it depends on how many other forms share the chance of the subject. A strong subject with few forms gives every form a big share. Show both calculations side by side.

## 6. More places: the second template

```
chance in a template with twice as many places = 1 − (1 − x)²
```

Template 2 has 12 parts and Template 1 has 6 questions. Twice the places are two tries. Overall 15.9% becomes 1 − 0.841² = 29.3%. In general the power is (places of this template) / (places of the smallest one). This holds for P, Exact, Changed and Overall.

## 7. Why these constants

They were tested by hiding each old exam and predicting it from the rest. Don't move them for a new course, because a handful of exams can't show that another value is better.

| Constant | Test |
|---|---|
| homework counts 2 | homework came 2.3 times as often. The typical chance that we gave to the questions that really came is 3.7% with weight 1, 4.1% with 2, 4.3% with 3. The step from 1 to 2 is clear, 2 to 3 is not |
| form start 10 | the typical share of the form that came: 13% with 1, 19% with 5, 20% with 10, and it stays at 20% after that |
| no bonus for questions that came before | they came again in 4.8% of the cases, the formula says 6.5% without any bonus. Every bonus made the prediction worse (in 5 of 7 mids) |
| lectures count 2 | the rule of Laplace. The chances are honest: the formula expected 27.3 subjects in the 7 hidden mids, and 29 came |
| exact question from 50% copy rate on | under 50% new numbers are the better bet |

The big test (hide a mid, build the exams, compare) hardly depends on them: with homework 1 and form start 2 it gives 19% exact and 58% same form, in place of 18% and 60%.

## 8. What the formulas can't do

- They don't know the taste of a new teacher.
- They see a really new form of question only as the missing third of K.
- With 7 exams every chance is rough. 88% against 63% is a real difference, 16.0% against 15.4% is not.
- The chances of the subjects from the second half of the course come from the lectures alone, if only mids are there.
