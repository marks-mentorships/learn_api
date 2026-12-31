# Learn APIs

An interactive course in your terminal. First you use an API: you send requests with curl and with Postman, and you read what comes back. Then you change sides and design one.

The course asks before it explains. You guess, you try it, and you compare. When an answer is wrong, you get a smaller question, not the solution.

## Who it is for

You have never sent a request, or you have copied one and hoped. You can use a terminal. If not, start with [learn_terminal](https://github.com/marks-mentorships/learn_terminal). You do not need to know a programming language.

## What you will be able to do

- Say what a request is, and name its parts: method, address, headers, body
- Read a status code and know whose turn it is
- Filter a list, and collect all its pages
- Send a key without showing it to the whole world
- Write a JSON body, and repair it with the help of the error
- Send the same requests from Postman
- Explain what a server and an endpoint are, and what GET, POST, PUT and DELETE do
- Turn a message from a colleague into the design of an API

## What you need

- **Mac**, or **Windows with WSL** (Ubuntu)
- **git** and **curl**. A Mac has both. On Ubuntu: `sudo apt install git curl`
- A text editor, such as VS Code
- **uv**. Check with `uv --version`. If it is missing:

```bash
curl -LsSf https://astral.sh/uv/install.sh | sh
```

Then close the terminal and open it again.

Stage 4 and one final exercise need [Postman](https://www.postman.com/downloads/). It is free, and you do not need an account. You can skip these exercises.

## Start

```bash
cd ~
git clone https://github.com/marks-mentorships/learn_api.git
cd learn_api
uv sync
source .venv/bin/activate
api-learn
```

Next time, only this:

```bash
cd ~/learn_api
source .venv/bin/activate
api-learn
```

The course remembers where you stopped. `api-learn doctor` checks that your computer has what the course needs.

## How it works

You use three terminal tabs: one for the course, one for the practice API, one for your own commands. The first lesson shows how.

To use a key, type it and press **Enter**.

| Key | Action |
| --- | --- |
| `l` | Open the lesson |
| `v` | Check your work |
| `h` | Show three hints. Read one at a time |
| `n` / `p` | Next / previous item |
| `s` | Skip this exercise |
| `x` | Put the exercise file back to its start |
| `c` | Open the whole curriculum in your browser |
| `q` | Quit |

| Command | What it does |
| --- | --- |
| `api-learn serve` | Starts the practice API. Add `cleaning`, or the file with your own design |
| `api-learn map` | Shows your skill map, from 0 to 5 for every skill |
| `api-learn list` | Shows every item and your progress |
| `api-learn --go four_calls` | Jumps to an item |
| `api-learn quiz` | Asks the quiz questions |
| `api-learn reset` | Asks first. Then it deletes your progress and puts every exercise file back |

Everything runs on your own computer. The practice API keeps its data in memory, so a restart repairs all that you break.

## Curriculum

9 stages, 11 lessons and 24 exercises, with a short quiz after each stage.

| Stage | Topic | You make |
| --- | --- | --- |
| 0 | Requests and answers | Your first request. A guess for six status codes |
| 1 | The address | A search with two filters. A list with all its pages |
| 2 | Headers and keys | A request with a key that is not in the file |
| 3 | The body | Valid JSON, and a new booking |
| 4 | Postman | The same requests, with buttons |
| 5 | Servers and endpoints | Two new endpoints that answer |
| 6 | The four calls | A changed booking. A test of what happens when a call is sent twice |
| 7 | Design an API | A design for guest reviews, which answers your requests |
| 8 | The final | An API you have never seen, and a design from one message |

## A live tutor

Do you use [Claude Code](https://claude.com/claude-code)? Start `claude` in this folder and type `/api-tutor`. It asks one question at a time, and it checks the requests that your practice API received.

## For authors

Read [CLAUDE.md](CLAUDE.md). The course runs on [learn_engine](https://github.com/marks-mentorships/learn_engine).

## Credits and license

The method comes from [socratic-tutor](https://github.com/janestreet/agent_skills/tree/master/socratic-tutor), a skill by Jane Street: a test before the first lesson, a skill map from 0 to 5, one question at a time, and old topics that come back. The live tutor is an adapted version of it, under [their MIT license](.claude/skills/api-tutor/LICENSE.md).

The course itself is under the [MIT license](LICENSE).
