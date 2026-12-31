# This course asks first

Most courses explain, and then they ask. This one turns it around. You get a question, you guess, you try it, and then you read why.

It looks like this:

> **Question:** How can a wrong guess help you more than reading the right answer?

Think for ten seconds. Then click on **Compare**.

<details markdown="1">
<summary>Compare</summary>

A guess shows what you believe. When the computer answers something else, you notice it, and you remember the reason. When it answers what you expected, you know that you can trust the idea.

A reader who gets the answer first sees neither of the two. So the most useful sentence in this course is: "I expected something else."

![An guesses that there are 50 listings, asks the server, gets a total of 12, and wonders why](../../images/stage0/welcome/01_guess_try_compare.png)

</details>

## How a lesson works

1. **Guess.** A question has a grey line on its left. Answer it in your head, or on paper.
2. **Try.** Is there a command below the question? Run it.
3. **Compare.** Click on **Compare**. It shows what should come back, and why.

Do not click before you have a guess. Nobody checks that but you.

## How an exercise works

Open the exercise file in your editor. Read the task at the top, write your answer, and save. Then press `v` in the course window.

- When something is wrong, the check asks you a question. It is smaller than the first one. Answer it, and try again.
- `h` shows three hints. The first two are questions too. The third one solves a similar case. Read one at a time.
- `s` skips an exercise. You can come back later.

## Three tabs

You need three tabs in your terminal.

| Tab | What runs there |
| --- | --- |
| 1 | The course: `api-learn` |
| 2 | The practice API: `api-learn serve`. You start it in the next lesson |
| 3 | Your own commands |

This is how you open a new tab:

**Mac:** press **Cmd + T**.

**WSL:** press **Ctrl + Shift + D** in Windows Terminal.

Every new tab starts without the course. Type these two lines in it first:

```bash
cd ~/learn_api
source .venv/bin/activate
```

## Who is who

You work for a small homestay company. It has 12 places to sleep in five cities.

- **An** is the analyst. You do An's work.
- **Tuan** is the engineer. Tuan builds the booking app and its API.
- **Linh** is the founder. Linh asks the questions.

Everything runs on your own computer. Nothing you send here leaves it, and nothing you break is real.

## Where do you start?

The next item is a test with five questions. Nobody has explained anything yet. That is the point: your answers show where you should start.

The course keeps a **skill map**, from 0 to 5 for every skill. See it with this command:

```bash
api-learn map
```

```
Skill map: APIs                         overall  ░░░░░░░░░░  0%
--------------------------------------------------------------------
Requests and answers        ░░░░░░░░░░  0/5  <- you are here
The address                 ░░░░░░░░░░  0/5
Headers and keys            ░░░░░░░░░░  0/5
The body                    ░░░░░░░░░░  0/5
Postman                     ░░░░░░░░░░  0/5
Servers and endpoints       ░░░░░░░░░░  0/5
The four calls              ░░░░░░░░░░  0/5
Design an API               ░░░░░░░░░░  0/5
--------------------------------------------------------------------
A stage gives up to 4. The fifth point comes from the final, with no lesson next to it.
```

The first five skills are about using an API. The last three are about designing one.

## A live tutor, if you want one

Do you use Claude Code? Start it in this folder and type `/api-tutor`. It asks you one question at a time, waits for your answer, and looks at what your practice API received. You do not need it for the course.

## Common mistakes

- You click on **Compare** before you have a guess. Then the page is only a text, and you forget it by Friday.
- You read all three hints at once. Stop after the first one, and try again.
- You type `api-learn` in a new tab and see `command not found`. Type the two lines from "Three tabs" first.

Press `n` and do the exercise.
