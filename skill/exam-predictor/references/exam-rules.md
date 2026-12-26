# How the practice exams are built

`exams` does all of this. Read it to explain the exams, and to judge if a result makes sense.

## The two exams of every template

- **Most likely:** every place takes the top chance. It is the single best guess. It is not a promise: one exam alone meets about 1 of 6 real questions (one part) or 1 of 3 (two parts).
- **Random:** every place is drawn by the chances, with other forms than the most likely exams. It prepares the student for the other exams that could come. Together, all exams cover much more than one.

The draw has a fixed seed (1), so the same data always gives the same exams. `python run.py exams $W 2` gives another random set. The user sees which is which: the papers carry MOST LIKELY or RANDOM DRAW.

## 1. How many places each main group gets

The share of a main group is the sum of S over its subjects, and all shares together are 100%. Step subjects are left out.

Math 1: First order 27.0%, Laplace 48.9%, Second order 24.0%.

| | First order | Laplace | Second order |
|---|---|---|---|
| Template 1, 6 places | 1.62 | 2.94 | 1.44 |
| gets | 1 | 3 | 1, and 1 open place |
| Template 2, 12 places | 3.25 | 5.87 | 2.88 |
| gets | 3 | 6 | 3 |

Every group gets the whole number first, then the largest rests get the places that are left. If the last place is a close race (the rests are within 0.25), it stays open, and the chances decide who gets it.

**The mids don't decide this.** The user said it clearly: a mid is not the same as a final. A mid asks only the first half of the course, so its shape says nothing about the final. Old **finals** do count: (sum of the shapes of the old finals + 2 × the lecture shape) / (number of finals + 2). This part was never needed in Math 1, because there were no finals, so look at it with care.

If the user knows the shape of the final ("always one from the first chapter"), his word is better than this calculation. Then give the rule in `final` or choose by hand, and say so.

## 2. Which subject gets a place

The subject with the top chance in this template. If a subject is already in the exam, a second question of it counts only with chance = (tries × P²) / 2, where tries is 1 for the smallest template and 2 for the one with twice as many places. So a strong subject can come twice, and nothing comes three times.

Example: inverse Laplace has 87.8%. A second question of it counts 0.878²/2 = 38.6% in Template 1. That is less than convolution (48.1%), so convolution gets the place.

## 3. Which question

- **Copy rate 50% or more:** the exact lecture question with the highest Exact chance.
- **Copy rate under 50%:** the form with the highest Overall chance, with new numbers from its recipe.
- Equal chances: the size that fits the marks better, then a draw. The user is told when two questions were equal.
- A form never comes twice in one exam, and the two most likely exams share no exact question.
- Full marks need size 2 or more, half marks size 1 or more. One-line questions never get a place.
- A new question must look like a question of the bank (same shape, other numbers), must not be in the bank, and must not be one that was already shown in the recipe file.

## 4. The random exams

They are drawn again until two things are true for the whole set: no subject with a chance over 20% is missing, and every lecture question that came in two or more old exams is somewhere in the set. Otherwise the student could miss something important by bad luck.

In the templates with A and B, the parts are mixed, because any two parts can stand together.

## 5. Small courses

A template with 12 places needs many forms. If the course has too few, the rules get softer, one after the other, and only for the places that are still empty: first another main group may take the place, then forms of the other exams may come again with new numbers, then a subject may come more than twice, and at last a form may come twice. `exams` tells you when that happened. If a place is still empty, it prints a PROBLEM, and the reason is nearly always a missing recipe.

## 6. Look at the result

- Is every question complete, with its conditions?
- Can it be solved by hand, with clean numbers, in the time of an exam?
- Do two questions of one exam test the same thing in other words? Then one form is really two names for one, so fix course.json.
- Is there anything that is not in the lectures? That must not happen. The user asked twice about it: no new topic, no new method, no new type of question.
