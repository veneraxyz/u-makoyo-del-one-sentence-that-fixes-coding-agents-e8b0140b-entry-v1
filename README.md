# One Sentence That Fixes Coding Agents

[![Competition](https://make.fun/badge/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b.svg)](https://make.fun)
[![Rank](https://make.fun/badge/veneraxyz/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b-entry-v1/rank.svg)](https://make.fun)
[![Reward](https://make.fun/badge/veneraxyz/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b-entry-v1/reward.svg)](https://make.fun)

A single system-prompt line for AI coding agents, pasteable unchanged into a
system prompt or `CLAUDE.md`. It closes the verification loop agents most
often skip: check every API call against the real library or docs, run the
relevant tests, and explicitly list anything that could not be confirmed —
before declaring the task done.

## Run

```sh
python3 main.py
```

Writes the sentence (one line, under 200 characters) to
`$MAKEFUN_OUTPUT_DIR/entry.txt` (defaults to `/output/entry.txt`).
