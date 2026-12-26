# Your task
You are predicting a university final exam. The course is Engineering Mathematics I (college, second stage). The exam covers everything in lectures.md.
Read every file of this folder completely: lectures.md and method.md. Do not open, list or search any other folder or file, and do not use the web.

## The two templates of the final (50 marks)
- Template 1: 6 questions, the student leaves 1 and answers 5. Each question is 10 marks.
- Template 2: 6 questions, the student leaves 1 and answers 5. Each question has A and B, 5 marks each, so there are 12 parts. A and B can be any two questions together.

## Write 4 exam papers
1. "t1_likely": your best guess of the real exam in Template 1 (6 questions)
2. "t1_random": another realistic paper in Template 1 (6 questions)
3. "t2_likely": your best guess of the real exam in Template 2 (12 parts, in the order Q1A, Q1B, Q2A, ...)
4. "t2_random": another realistic paper in Template 2 (12 parts)
Try to match the real exam as closely as you can: the same questions, or the same type with other numbers. A question may be exactly one from the lectures or have new numbers. Never put the same question twice in one paper.
Follow the method in method.md, with its percentages and rules, to choose every question.

## How to write them
Save one JSON file: <the agent's folder>/out.json
{"t1_likely": [{"method": "...", "q": "..."}, ...6], "t1_random": [...6], "t2_likely": [...12], "t2_random": [...12], "why": "2 or 3 sentences: how you chose"}
- "method": the method or topic to use, in a few words.
- "q": only the question itself, in the same typed style as the typed questions in lectures.md, for example: y″ − 7y′ + 10y = e^(4x)   or   L⁻¹{1/(s² + 25)}   or   Prove that L{...} = ...
Do not solve the questions. After saving, check with python that the file loads and has 6, 6, 12 and 12 questions. Then answer only: done.

---

<sub>This work was done by Ridha. It is under the [MIT License](../../LICENSE), for all use cases.</sub>
