# All numbers as tables

Everything here is made by the program, nothing is typed by hand. The files are CSV with UTF-8 text, so Python, R, Excel and GitHub can read them. A chance of 0.158 means 15.8%.

| File | One line is | What you can do with it |
|---|---|---|
| [subjects.csv](subjects.csv) | one of the 16 subjects | see how S, L and P come together ([page 4](../mathematical-foundation-and-steps/04-the-chance-of-a-subject.md)) |
| [questions.csv](questions.csv) | one of the 119 questions | sort by *exact* to see what to learn by heart, by *overall* to see what to practise |
| [forms.csv](forms.csv) | one of the 62 forms | see which types of questions are likely, and how to make new ones |
| [old-exams.csv](old-exams.csv) | one of the 12 old exams | see which questions and subjects it asked |
| [practice-exams.csv](practice-exams.csv) | one of the 36 questions of our 4 exams | the exams with their answers and chances |
| [fixed-template-exams.csv](fixed-template-exams.csv) | one question of exams 5, 6 and 7 | the 3 exams of [page 17](../mathematical-foundation-and-steps/17-the-fixed-template.md) |
| [hidden-mids.csv](hidden-mids.csv) | one hidden mid | the test of [page 12](../mathematical-foundation-and-steps/12-how-good-is-it.md) |
| [haiku-results.csv](haiku-results.csv) | one line of the result | the test of [page 13](../mathematical-foundation-and-steps/13-the-haiku-test.md) |
| [secret-exams.csv](secret-exams.csv) | one question of the 42 secret exams | what the agents had to guess |
| [haiku-questions.csv](haiku-questions.csv) | one of the 720 questions | what the 20 agents wrote |

## The columns

**subjects.csv**

| Column | Meaning |
|---|---|
| `only_a_step` | yes: this subject normally only helps inside other questions |
| `pages`, `solved`, `homework` | lecture pages, solved questions and homework questions |
| `in_exams`, `copied` | exam questions, and how many of them were exactly lecture questions |
| `S`, `L` | share in the lectures, and the chance from the lectures alone |
| `asked_in_mids`, `mids_that_could_ask` | k and n in the formula for P |
| `P_template_1`, `P_template_2` | chance of the subject |
| `copy_rate_calculations`, `copy_rate_proofs` | C, for questions with numbers and for proofs |
| `kind` | fixed, rotating, rare, ... ([page 4](../mathematical-foundation-and-steps/04-the-chance-of-a-subject.md#fixed-rotating-or-rare)) |

**questions.csv**

| Column | Meaning |
|---|---|
| `no` | number of the question. It is the same in every file |
| `form_no`, `form` | the shape of the question |
| `kind` | solved, homework, or exam (only in an old exam) |
| `source` | where it is in the lectures |
| `size` | 0 one line, 1 short, 2 full question, 3 long |
| `came_in` | the old exams that asked exactly this question |
| `exact_...` | the chance that it comes word for word |
| `changed_...` | the chance that its form comes, but with other numbers |
| `overall_...` | both together |

**forms.csv:** `F` is the share of the form in its subject, `exact_all_questions` is the sum of Exact over its questions, `changed` is P × (1 − C) × K × F, and `overall_template_1` is the sum of both.

**practice-exams.csv** and **secret-exams.csv:** `bank_no` is the question itself if it is *exact*, or the question that it imitates if it has *new numbers*.

**fixed-template-exams.csv:** `new_type` says if exams 1 to 4 don't have this type, and `chosen` if it is the most likely question or a random one. Two short questions in one place have a line each, (i) and (ii).

**haiku-questions.csv:** `form_no` is the form that the marker gave to the question. *no known form* means that the shape is not in the bank. A question with two parts has two forms.

**hidden-mids.csv** and **haiku-results.csv:** the numbers are averages of right questions, not percentages.

---

<sub>This work was done by Ridha. It is under the [MIT License](../LICENSE), for all use cases.</sub>
