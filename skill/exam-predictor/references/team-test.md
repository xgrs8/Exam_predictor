# The test with a team of agents

The user wants to know if the method is really worth something, and he does not want to believe our own numbers. So other, independent agents write final exams, and we count how often they meet exams that nobody showed them.

**The question of the test:** is somebody who has our method better than somebody who has only the lectures?

- Team A: 10 agents with the lectures only.
- Team B: 10 agents with the lectures and our method (chances and rules).
- A random guesser: picks lecture questions blindly. It is calculated, no agent.

This uses tokens for 20 small agents. The user asked for it as a part of the work, so don't ask again. If agents can't be started in this session, say it in one line, and rely on `strength`.

## 1. Prepare

`team-prepare $W` makes the secret exams, fixes them with a fingerprint **before** anybody starts, and makes one folder for every agent, far away from our files. It prints the plan and 20 prompts.

- Show the user the plan in two or three simple sentences.
- If it prints CAREFUL (words about old exams in the method), change these words in course.json (a form or subject name) and prepare again. An agent must not learn anything about old exams.

## 2. Start the agents

One agent for every prompt, all in the same message, with the newest Haiku model. In the Agent tool that is `model: haiku` and `subagent_type: general-purpose`. Never `fork`: a fork is a copy of you and knows everything. Give them the prompt exactly as it is printed, with nothing before or after it.

- Don't tell them what is tested, and don't read their files while they work.
- They must not see your folder. The prompt says that they work only in their own one.

## 3. Collect

`team-collect $W` reads what they wrote. If an agent made a mistake (missing file, wrong number of questions), start it again **once** with the printed prompt. If it fails again, leave it out.

Then it writes `team/to_mark.tsv`: every question that is not word for word in our bank, mixed, without the team. **Mark them blind.** Don't look at which agent wrote what before the marks are finished, because then you would be kinder to our team without noticing.

For every line write its form number or its subject into `team/marks.json`:

```json
{"1": 39, "2": 9, "3": "Properties", "4": "Definition (proofs)"}
```

- A number: it has the same form as our form with this number. Same steps, only other numbers.
- A subject name: it belongs to this subject, but to none of our forms.
- `0`: it is no question of this course at all.
- In doubt take the stricter one, the subject. Decide the same kind of question in the same way every time.

`team/forms.tsv` lists all forms: number, subject, name and one question.

## 4. Mark

`team-mark $W` compares everything and makes the Excel file. How to read the table:

| Row | What it says |
|---|---|
| Most likely against the most likely secret | do they find the same best guess as we do? Team B should be much better, because it has the rules. This shows that the method can be followed by somebody else, not that the real exam will be like this |
| Random against random secrets | how many questions meet by the chances alone |
| Most likely against random secrets | does the best guess help against an exam that is drawn by our chances? |
| All exams together | how much a student covers with the whole set |
| pure random secrets | the hard case: every lecture question is equal, so nobody can be clever |
| the real old exams | team A is a fair test here. Team B is **not**, because its chances were made from these exams. For our method use the numbers of `strength`, where each exam was hidden |

"Luck alone" is how often two random teams would differ this much. Under 5% is a clear difference.

## 5. Tell the user

Three or four sentences: who won, by how much, the numbers of the random guesser next to it, and what the test can't show: the secret exams were made with our own chances, so the test says that the method is clear and better than the lectures alone, not that the real final follows it. The honest number for the real exam is the one from `strength`.
