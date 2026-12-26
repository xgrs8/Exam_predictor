# What the user gets

Everything is in `$W/out`. The names start with the short name of the course.

| File | What is inside | From |
|---|---|---|
| `<short> questions by subject.xlsx` | how many solved, homework and exam questions every subject has, with totals | `tables` |
| `<short> priority subjects.xlsx` | the chance of every subject in every template, share of the lectures, how often it was asked, what to expect. A second sheet shows which exam asked what | `tables` |
| `<short> question bank.xlsx` | all different questions with form, copies so far, and the Overall, Exact and Changed chance for every template | `tables` |
| `<short> recipes.xlsx` | for every form: the recipe in one sentence, an old question and a new one with its answer | `recipes` |
| `<short> practice exams.pdf` | the exam papers: most likely and random for every template | `answers` |
| `<short> practice exam answers.pdf` | the worked answers, with the chance of every question | `answers` |
| `<short> team test.xlsx` | the test with the agents and the hidden old exams | `team-mark` |
| `<short> 3D graph.html` | the whole calculation as a graph to turn and click | `graph` |

The Excel files calculate with real formulas, so the user can change a number and see what happens. There are no notes under the tables. He asked to remove them.

## While you work

Send the files as soon as they are finished, in this order: the first three Excel files together, then the recipes, then the two PDFs, then the team test, then the graph. One plain sentence with each. If the session has a tool to publish pages, publish the graph too.

## The final message

Short. The user reads it on a phone, perhaps. Example for Math 1:

> Finished. The most likely exam (Template 1):
>
> | Question | Subject | | Chance |
> |---|---|---|---|
> | Q1 | Integrating factor | new numbers | 15.4% |
> | Q2 | Inverse Laplace | new numbers | 15.9% |
> | Q3 | Convolution | exact, no. 84 | 16.0% |
> | ... | | | |
>
> **How good is it?** I hid each of your 7 mids once. 18% of the real questions were in our exams exactly the same, 60% with the same form and other numbers. A random guesser gets 12% and 35%.
>
> Files: ...
>
> I used the usual format of your final (6 questions, answer 5), because you didn't give me another one. One number in the second photo was hard to read: I took a 5.

Rules for it:

- The chance next to an exact question is its Exact chance, next to a new one the Overall chance of its form. Say which.
- Give the percentages of `strength` only together with the random guesser.
- Say what is missing. No old exams, only two mids, an unreadable page, a skipped test: one line each.
- Don't say that you are sure, and don't promise a grade. The most useful sentence for a student is which forms to learn first: the top of the bank, in our order.
- One next step, if there is a real one: a new exam copy makes the numbers better, so ask him to send it if he gets one.

## When a new exam arrives later

Add it to `exams` and put it into `came` (new entries for new questions), then run `check`, `predict`, `tables`, `recipes`, `exams`, `answers`, `strength` and `graph` again. The team test stays valid as it is, so repeat it only if he asks. Tell him what changed: which subjects moved, and whether the most likely exam is still the same.
