# learn_api: authoring guide

An interactive, rustlings-style CLI course (`api-learn`): use an API, then design one. It runs on **Mac** (zsh) and on **Windows through WSL** (Ubuntu, bash). Learners have finished [learn_terminal](https://github.com/marks-mentorships/learn_terminal). Do not teach `cd`, `ls` or how to install `uv` again.

The course teaches ideas, not a programming language. Learners write curl commands, JSON and a list of endpoints. They never write Python. Calling an API from Python belongs to `learn_python` and `learn_ingestion`.

The course runs on the shared engine (`learn_engine`). This repo holds the content, the practice server, `verifier/` and a short `cli/`. The clone lives at `~/learn_api`. Words are defined in [GLOSSARY.md](GLOSSARY.md).

## The Socratic rules

The method comes from Jane Street's `socratic-tutor` skill (see the README). Every page, hint and check follows it.

1. **Ask before you explain.** A new idea starts with a question in a quote block (`> **Question:** ...`). The learner guesses, runs a command, and compares.
2. **No answer next to its question.** The answer is folded away behind **Compare**. The text below a closed fold must not give it away either: put a heading between them. The same goes for the title of a section, and for a drawing.
3. **A wrong answer gets a smaller question**, never the solution. This holds for checks and for hints 1 and 2. Hint 3 is a worked example with other data: another listing, another booking.
4. **One question at a time.** A check is one test that stops at the first problem.
5. **Argue against the right idea now and then.** "Linh got a 404 and says that the API is down. Is that right?"
6. **Old topics come back.** From Stage 1 on, a lesson opens with `## From memory`, and a quiz has two questions about earlier stages. Write new questions; do not repeat old ones.
7. **The final has no lesson next to it.** It mixes all skills, and only it gives the fifth point on the skill map.

## Stages

| Stage | Skill | The learner makes |
|---|---|---|
| 0 | Requests and answers | a placement test, a first request, guessed status codes |
| 1 | The address | a filtered search, all pages of a list |
| 2 | Headers and keys | a request with a key from a variable |
| 3 | The body | valid JSON, a booking, a repair from an error message |
| 4 | Postman | a search and a booking with buttons |
| 5 | Servers and endpoints | two new endpoints that answer |
| 6 | The four calls | a changed booking, a look at what happens when a call is sent twice |
| 7 | Design an API | a repaired design, planned errors, the reviews API |
| 8 | The final | a request to an unknown API, the same from Postman, a design from one message |

## Files for one item

| What | Path |
|---|---|
| Lesson page | `lessons/stageN/<id>.md` and its built `.html`. One page may serve several exercises |
| Exercise file | `exercises/stageN/<id>.sh` for curl, `.txt` for answers, JSON and endpoint lists |
| Original | `originals/stageN/<id>.<ext>`: byte for byte the same as the exercise file |
| Solution | `solutions/stageN/<id>.<ext>`: the smoke test copies it over the exercise |
| Check | `checks/stageN/test_<id>.py`, one test function |
| Hints | `hints/stageN/<id>.md`: exactly 3 `## Hint N` sections |
| Quiz | `quiz/stageN.yaml`, attached to the stage's last item |
| Drawing | `drawings/src/stageN/<lesson id>/NN_name.js`, rendered to `images/stageN/<lesson id>/NN_name.png` |

Every item is listed in `curriculum.yaml`. An `id` never changes: `progress.txt` stores it. `verifier: practice` runs the check. `proves:` on a final exercise names the skills it shows; `cli/skill_map.py` reads it.

## The practice server

`practice/server.py` reads a list of endpoints and answers like a real API. `practice/data.json` holds the data. It lives in memory, so a restart brings the first data back.

| Command | API | Address |
|---|---|---|
| `api-learn serve` | the homestay, from `practice/homestay.txt` | `http://127.0.0.1:8400` |
| `api-learn serve my_list.txt` | the learner's own design | `http://127.0.0.1:8401` |
| `api-learn serve cleaning` | the cleaning company, for the final | `http://127.0.0.1:8402` |

- One line of a list is one endpoint: `METHOD PATH STATUS`, then `key` and body fields such as `nights:number`. The kinds are `text`, `number` and `date`.
- Every request goes to `workspace/<api>.jsonl`, so a check can see what Postman sent. Checks never use the ports 8400 to 8402.
- Fixed numbers that lessons quote: 12 listings, 5 cities, 57 bookings, 20 rows per page. The next booking id is 58.
- Do not change the data or an error message without running `tests/test_lessons.py`.

## Writing style

- Short, plain sentences. Active voice. One idea per sentence. Bold a term the first time you define it.
- Show the command, then say what each part does.
- Where Mac and WSL differ, write both, as `**Mac:** ...` and `**WSL:** ...` lines.
- No `# comment` after a command in a `bash` block: zsh passes it to the command.
- Put quotes around every address that holds a `?`.
- No filler words, no hype, no em dashes. No pronouns for An, Tuan, Linh and the guests: use the name.
- The cast: **An** is the analyst, and the learner does An's work. **Tuan** is the engineer who builds the API. **Linh** is the founder who asks.
- Do not use the data of an exercise in its lesson. The lesson uses other listings and bookings.

**Lesson page:** `# Title`, `## From memory`, short `##` sections, one drawing, `## Common mistakes`, and a last line: `Press \`n\` and do the exercise.` or `Press \`n\` to move on.`

A question and its answer look like this:

```
> **Question:** Is the API down?

(a command, when there is something to try)

<details markdown="1">
<summary>Compare</summary>

The output, the answer and a short reason.

</details>
```

Definitions and rules stay visible, under a heading of their own, so that a learner finds them again. Only a question that the page answers later has no fold.

The import of the learn site (`tools/sync-lessons.mjs` in `learn-data`) has a list of allowed tags, `TAGS`. Add `details` and `summary` to it before this course goes on the site.

**Exercise file:** `Exercise: ...`, one or two lines of context, `Before you start:` with a question, `Task:`, `Try it:` and `Check it:`.

## Real outputs

A `text` block shows what the `bash` block before it prints. Do not type it. Leave it empty and let the tool fill it:

```bash
uv run python -m tests.test_lessons lessons/stageN/<id>.md
uv run python build_lessons.py lessons/stageN/<id>.md
```

A block without a language is not compared. Use it for the server's own window, and for output that differs per computer.

## Checks

- Every exercise fails on its untouched scaffold and passes with its solution.
- Check what reached the server, not how the command is written. `run_script()` in `checks/helpers.py` sends every curl call to a test server, whatever address the script holds.
- Add typical wrong answers to `ANSWERS` in `tests/test_engine_smoke.py`, each with words from the question it must get back. Add right answers in an unusual form too.
- A message is at most 200 characters and ends with its question. The engine cuts the rest.

## Quizzes

`multiple_choice` with options `a` to `d`, an `explanation`, and a `related_item`.

- Ask about a situation, not about a definition.
- The correct option must not be the longest one. Spread the correct answers across a, b, c and d.
- The engine shuffles options. In an explanation write "option b"; never "the first option" or "all of the above".

## Drawings

Ink on white, handwriting, one violet highlight on the point, at most one blue accent. Real data, no logos. [drawings/README.md](drawings/README.md) lists the helpers. Open every picture and check for cut-off text, overlaps and wrong data.

## Tests

```bash
uv run pytest -q tests/test_practice.py tests/test_lessons.py    # the server, the outputs in the lessons
uv run pytest -q tests/test_engine_smoke.py                      # solutions pass, scaffolds and typical mistakes fail
uv run api-learn lint                                            # curriculum, files and quizzes agree
```

## Rules for agents working in parallel

- Touch only your own stage's files. Do not edit `curriculum.yaml`, `cli/`, `practice/`, `checks/helpers.py` or `tests/`. If something there is wrong, say so in your report.
- Do not commit or push unless your task says so.
- Link only to public repos.
