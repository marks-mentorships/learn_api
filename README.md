# Learn APIs

An interactive course in your terminal. You read a short lesson, do an exercise and check it.

## Before you start

You need [uv](https://docs.astral.sh/uv/) and a terminal. New to the terminal? Start with [learn_terminal](https://github.com/marks-mentorships/learn_terminal).

## Start

```bash
git clone https://github.com/marks-mentorships/learn_api.git ~/learn_api
cd ~/learn_api
uv sync
uv run api-learn
```

## Keys and commands

In the course: `l` opens the lesson, `n` moves on, `v` checks your exercise, `h` shows a hint.

| Command | What it does |
|---|---|
| `uv run api-learn list` | shows every item and your progress |
| `uv run api-learn --go 2` | jumps to an item |
| `uv run api-learn quiz` | asks the quiz questions |
| `uv run api-learn reset` | deletes your work and starts again |

## For authors

Read [CLAUDE.md](CLAUDE.md). The course runs on [learn_engine](https://github.com/marks-mentorships/learn_engine).

## License

[MIT](LICENSE)
