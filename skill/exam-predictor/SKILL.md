---
name: exam-predictor
description: Predicts a final exam with maths, from the lectures and the old exams, and does the whole job alone from start to finish. It reads every page and photo, counts and classifies all questions, gives every subject, form and question a chance, and delivers Excel files (questions by subject, priorities, question bank, recipes for new numbers), the most likely exam and a random exam for every template with worked answers as PDF, an honest test of how good the prediction is (every old exam hidden once, and a team of independent Haiku agents), and an interactive 3D graph. Use it whenever someone gives lectures, slides, sheets or notes together with old exams, mids or quizzes, or asks what will come in the final, which subjects or questions are the most important, for the probability of an exam question, a question bank, or practice exams made from old exams, even if they only write "here are my lectures and exams" and even if they don't say the word predict.
---

# Exam predictor

The user gives the lectures and the old exams of one course. You give back the chances of every subject and question, the most likely final exam, a random one, the answers, and a fair test of how much all of this is worth. The maths is fixed and tested. Your part is what a script can't do: read, count, classify, write recipes and solve.

**Work alone until everything is finished.** The user chose this skill so that he only has to hand over the files. Don't ask what to do next, don't offer options and don't wait for a yes between the steps. Ask only if a whole half of the material is missing (no lectures, or no way to know the questions of the lectures). If there are no old exams, go on: the lectures alone still give chances, and you say so.

**Be exact.** Every number in the end comes from counting questions, so one missed example or one wrong classification changes the chances. Look at every page. When something is unreadable, write down what you read and tell the user at the end, instead of guessing silently.

## Start

```bash
S=<folder of this skill>/scripts/run.py
pip install --break-system-packages -q latex2mathml sympy openpyxl numpy scipy pillow playwright
python $S selftest        # the example course must give its saved numbers again
W=~/exam-<short course name>      # the work folder: everything of this course stays here
```

The scripts also use programs that this kind of workspace normally has: pdftotext and pdftoppm (pages), LibreOffice (values in the Excel files), pdflatex (PDFs) and Chrome (check of the graph). If one is missing, install it, or tell the user which file could not be made.

Then tell the user in one or two sentences what he will get, and start. If the session has a task list, put the ten steps below into it, so that he can see the progress while he does something else. If a work folder already exists, run `python $S status $W` first: it says what is done and what comes next. All state is in files, so you can stop and go on at any step.

## The steps

Do them in this order, because each one needs the files of the one before. After each step that makes finished files (in `$W/out`), send them to the user with one plain sentence.

| | You do | Then run | It makes |
|---|---|---|---|
| 1 | | `pages $W <all files>` | readable pictures of every page |
| 2 | look at every picture, write `course.json` | `check $W` | the count, and every answer tested |
| 3 | | `predict $W`, `tables $W` | the chances and three Excel files |
| 4 | write `recipes.py` | `recipes $W` | the recipe file, thousands of new questions tested |
| 5 | | `exams $W` | the most likely and the random exam for every template |
| 6 | write `answers.json` | `answers $W` | the exam PDF and the answer PDF |
| 7 | | `strength $W` | how good it is, in percent |
| 8 | start the team of agents, mark their questions | `team-prepare $W`, `team-collect $W`, `team-mark $W` | the test with secret exams |
| 9 | | `graph $W` | the 3D graph |
| 10 | look at everything once, then report | `status $W` | |

(`python $S <step> $W`. A step prints `PROBLEM:` for what has to be fixed and `note:` for what you should know.)

### 1 and 2. Read and write course.json

Read `references/course-file.md` before you start. It has the rules for counting and the file format, and they matter more than anything else here.

Look at every sheet that `pages` made, lectures first, then exams. Write down the questions while you read, lecture by lecture, not from memory at the end. The most important rules:

- **Rank questions that are asked directly.** If partial fractions are only a step inside an inverse Laplace question, the question belongs to inverse Laplace. The step goes into `used` of that exam.
- **Every question counts once in the bank**, and `came` lists all exams that asked it. An exam question that is word for word a lecture question is the lecture question.
- **Solved or homework:** solved means the lecture shows the steps. A final answer alone is still homework.
- **A form** is a shape: the same question with other numbers. The method and the kind of answer stay the same. Each proof or definition is its own form and gets `"fixed": true`.
- **Subjects and their order** come from the lectures, with the names that the lectures use. Keep the same names and the same order in every file and message. The user compares files side by side.
- **A subject that only helps inside other questions** gets `"step": true`. It has a chance, but no place of its own in the exam.

If nobody told you the format of the final, leave `final` out. Then the two usual templates of this user's college are used (6 questions, answer 5, 10 marks each; or the same with A and B, 5 marks each). Say this in one line at the end.

`check` works out every answer again. Fix every `PROBLEM`. A "wrong answer" is often a reading mistake in the question, so look at the page again before you change the answer.

### 3. Chances

`predict` prints the chances. Compare them with common sense: does the subject that came in every old exam stand on top? Is a subject with many pages and no chance really never asked? If something looks odd, the usual reason is a mistake in course.json, not in the formula. `references/formulas.md` explains every formula with a worked example. Read it before you explain a number to the user.

Don't change the formulas or their constants. They were tested by hiding old exams, and the reasons are in that file.

### 4. Recipes

Most exam questions are known forms with new numbers. A recipe makes such a question **backwards from a clean answer**, so that it can be solved by hand in an exam. Read `references/recipes.md`, then write one short function for every form that is not a proof. For topics like differential equations, Laplace, partial fractions or integrals, copy the functions from `examples/math1/recipes.py`.

A recipe never brings a new topic, a new method or a new type of question. It only does what the lectures and old exams already do.

### 5. Exams

The script builds two exams for every template: the most likely one, where every place takes the top chance, and a random one, drawn by the chances with other forms. The rules are in `references/exam-rules.md`. The mids and quizzes don't decide how many questions each main group gets, because a mid is not a final: the lectures decide that (and old finals, if there are any).

Look at the exams: is every question complete, does its size fit its marks, does it look like this teacher's questions? If a new question looks strange, fix its recipe and run `recipes` and `exams` again. A PROBLEM about empty places nearly always means that a form has no recipe yet.

### 6. Answers

Read `references/answers.md`. Solve every question **the way the lectures solve it**: the same method, the same order of steps, the same names (for example C.F. and P.I.). A student has to recognise his own lecture. `answers` tests every line that a machine can read. Look at the finished PDF pages before you send them.

### 7. Strength

The script hides every old exam once, predicts it from everything else and counts how many of its questions were there. This is the number to give when the user asks how good it is. Always give it together with the random guesser and the likely range. With fewer than 3 full exams there is no honest percentage, and you say that.

### 8. The team

Independent agents that know nothing about our work write their own final exams, half of them with the lectures only, half with our method. Secret exams were fixed before they started. The user asked for this test as a normal part of the work, so do it without asking: 20 agents of the newest Haiku model, all started at once. `references/team-test.md` has the exact way. If this session has no tool to start agents, skip it and say so in one line.

### 9. The 3D graph

One HTML file, without any library: every number on the way from the lectures to the most likely exam. Look at the picture that the check saved. If the user can publish pages here, publish it as well. `python <skill>/scripts/film.py $W preview.webp` makes a moving preview for a README, if somebody wants to put the project on GitHub. Send no other graphs unless he asks for them.

### 10. The end

Run `status`. Everything must be done. Open the Excel files and PDFs once and look at them. Then write a short final message, see `references/outputs.md`:

1. the most likely exam as a small table (question, subject, exact or new numbers, chance),
2. how good it is, in percent, next to a random guesser,
3. the files,
4. anything that was unreadable, assumed or skipped, in one line each.

## How to talk to this user

- Simple English, short sentences, short tables. No special words of statistics without an explanation of a few words. Answer in the language he writes in.
- Explain a formula with real numbers from his course, step by step.
- No notes or explanations under the tables in the Excel files. He removes them.
- Separate Excel files for separate jobs, not one file with everything.
- Never say that a question *will* come. It is a chance. The most likely exam is one exam out of many, and most of its questions will be different in the real one.
- If he says something unclear about a change, it is not a yes. Leave the numbers as they are and ask one short question.

## Honesty

- Use only old exams. If a file looks like the real coming exam (a date in the future, "not to be handed out"), don't use it, and say why.
- Never invent a source, an exam or a page number. A question that you made is marked as new.
- The skill was tested on one complete real course (Engineering Mathematics I) and one small made-up one (statistics, questions in words). In another field the counting and the chances work the same way, but the machine checks understand less, so check more by hand and say so.
- The PDFs print Latin letters, Greek letters and the usual maths and engineering signs, but no Arabic text. For a course in Arabic the Excel files work, and you make the exam and answer papers as documents from `exams.json` and `answers.json`.
- When a test gives a bad number, report the bad number.

## Files of this skill

- `references/course-file.md` how to read, count and classify, and the format of course.json (before step 2)
- `references/formulas.md` every formula with worked examples, and why the constants are what they are (before you explain a number)
- `references/exam-rules.md` how the exams are built (before step 5)
- `references/recipes.md` how to write recipes (before step 4)
- `references/answers.md` how to write the answers (before step 6)
- `references/team-test.md` the test with agents (before step 8)
- `references/outputs.md` what each finished file holds and the final message (before step 10)
- `examples/math1/` a complete course: Engineering Mathematics I, with 119 questions, 51 recipes and 36 worked answers. Look at a few lines of it when a format is not clear.
- `scripts/` the code. `run.py` is the only one that you call.
