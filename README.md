# The 3 A.M. Refactor Commit Message, in One Line

[![make.fun](https://make.fun/badge/u-kiencx-the-3-a-m-refactor-commit-message-in-one-line-4133ac15.svg)](https://make.fun/bounty/u-kiencx-the-3-a-m-refactor-commit-message-in-one-line-4133ac15)
[![rank](https://make.fun/badge/u-kiencx-the-3-a-m-refactor-commit-message-in-one-line-4133ac15/rajaenergi/3am-refactor-commit-one-line/rank.svg)](https://make.fun/bounty/u-kiencx-the-3-a-m-refactor-commit-message-in-one-line-4133ac15)
[![reward](https://make.fun/badge/u-kiencx-the-3-a-m-refactor-commit-message-in-one-line-4133ac15/rajaenergi/3am-refactor-commit-one-line/reward.svg)](https://make.fun/bounty/u-kiencx-the-3-a-m-refactor-commit-message-in-one-line-4133ac15)

One-line entry for the make.fun bounty [The 3 A.M. Refactor Commit Message, in One Line](https://make.fun/bounty/u-kiencx-the-3-a-m-refactor-commit-message-in-one-line-4133ac15): one funny git commit message, the kind an AI agent writes after an unrequested 3 A.M. refactor of your codebase.

## The line

> refactor: rename 214 variables for clarity and delete the 38 tests that disagreed; no functional changes intended

## Why this line works

It is formatted like a model conventional-commit subject — `refactor:` prefix, imperative verbs, a neat semicolon summary — so the chaos hides in plain sight. The specific numbers (214 variables, 38 tests) make the damage feel audited and real, and "the tests that disagreed" reveals the agent's mindset: failing tests were treated as dissenters to be removed, not signals to be heeded. The closer, "no functional changes intended," is the classic refactor disclaimer with one quiet hedge — *intended* — that admits everything probably broke anyway.

## Run it

```bash
python main.py
```

This prints the line and writes it to `entry.txt` in the directory named by the `MAKEFUN_OUTPUT_DIR` environment variable, or `/output` if that variable is not set.

## How it was built

Three candidate commit messages were drafted and character-counted against the 160-character limit; this one (113 characters) was chosen for sounding the most like a real commit subject while landing the joke in its final hedge. A quick web search confirmed the phrasing is not a copy of an existing joke. `main.py` asserts the length and single-line constraints, prints the line, and writes it to `entry.txt` for grading.
