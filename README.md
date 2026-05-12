# aep-portfolio

> Small typed Python utilities. Secondary public showcase — clean code, tests, CI.

Companion repo to **[gktuition-tutor-engine](https://github.com/p-keogan/gktuition-tutor-engine)**. The marquee repo holds the AI-tutor architecture and pipeline; this one is the "I can write clean typed Python" repo. Small, single-purpose utility classes shipped one at a time.

## Features

| Module | What it does |
|---|---|
| `MovingAverage` | Fixed-window moving average over a sequence of numeric values. |

## Development

```bash
uv sync --all-extras --all-groups
uv run pytest -v
uv run ruff check .
uv run mypy src
```

## Contact

Paul Keogan · [LinkedIn](https://www.linkedin.com/in/paul-keogan-5b1753158) · pkeogan@tcd.ie
