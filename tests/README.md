# The experiments

[experiments.py](experiments.py) shows where the numbers inside the formulas come from. Every experiment hides one old exam, predicts from the rest, and looks at what really came.

```bash
python tests/experiments.py          # needs nothing but Python, less than a second
python tests/experiments.py slow     # also experiment 6, half a minute, needs numpy and sympy
```

| Experiment | Question |
|---|---|
| 1 | Does the teacher take homework more often than solved examples? |
| 2 | How strong should the small start of a form be? |
| 3 | Does a question that came once come again more often? |
| 4 | One copy rate for each subject, or one for everything? |
| 5 | If we say 60%, does it happen about 60 times out of 100? |
| 6 | Does the result of [page 12](../learn/12-how-good-is-it.md) depend on the constants that we chose? |

This is what it prints:

```text
1. Homework or solved?
   homework  6 of 19 came = 31.6%
   solved    7 of 51 came = 13.7%
   typical chance that we gave to the exact questions that came:
      weight 1: 3.7%   weight 1.5: 4.0%   weight 2: 4.1%   weight 3: 4.3%
2. The small start of a form
   typical share that we gave to the form that came (16 questions):
      start 1: 13.1%   start 2: 15.8%   start 5: 18.6%   start 10: 19.8%   start 20: 20.3%   start 1000: 20.2%
3. Do questions come again?
   came before       84 chances, 4 came = 4.8%, the formula said 6.5%
   never came before 406 chances, 7 came = 1.7%, the formula said 1.8%
   a bonus for questions that came before (change of the score, below 0 is worse):
      bonus 0.25: -0.39, better in 2 of 7 mids
      bonus 0.5: -0.76, better in 2 of 7 mids
      bonus 1.0: -1.46, better in 2 of 7 mids
      bonus 2.0: -2.68, better in 2 of 7 mids
4. The copy rate (average squared error, lower is better)
   one rate for every subject, all proofs together (ours)     0.241  (38 questions)
   one rate for proofs, one for calculations                  0.227  (38 questions)
   one rate for everything                                    0.248  (38 questions)
5. Are the subject chances honest?
   chances from 0.0% to 10.0%: said 5.9% on average, came 1 of 15 = 6.7%
   chances from 10.0% to 30.0%: said 21.6% on average, came 5 of 11 = 45.5%
   chances from 30.0% to 50.0%: said 40.5% on average, came 7 of 20 = 35.0%
   chances from 50.0% to 70.0%: said 56.5% on average, came 9 of 15 = 60.0%
   chances from 70.0% to 100.0%: said 82.8% on average, came 7 of 9 = 77.8%
   all: said 27.3 subjects, came 29
6. The big test with other constants
   our constants                            exactly the same 17.8%, same form 59.7%
   homework_weight = 1                      exactly the same 18.7%, same form 58.8%
   homework_weight = 1, form_start = 2      exactly the same 18.8%, same form 57.7%
   homework_weight = 3                      exactly the same 17.8%, same form 59.7%
   form_start = 20                          exactly the same 17.8%, same form 59.6%
```

What we learned from it is on [page 14](../learn/14-what-we-found.md).
