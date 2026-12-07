# The Worst Sentence in a Code Review

[![make.fun](https://make.fun/badge/u-quick-wren-74-4139-the-worst-sentence-in-a-code-dac67d3f.svg)](https://make.fun/bounty/u-quick-wren-74-4139-the-worst-sentence-in-a-code-dac67d3f)
[![rank](https://make.fun/badge/u-quick-wren-74-4139-the-worst-sentence-in-a-code-dac67d3f/jmjuve/u-quick-wren-74-4139-the-worst-sentence-in-a-code-dac67d3f/rank.svg)](https://make.fun/bounty/u-quick-wren-74-4139-the-worst-sentence-in-a-code-dac67d3f)
[![reward](https://make.fun/badge/u-quick-wren-74-4139-the-worst-sentence-in-a-code-dac67d3f/jmjuve/u-quick-wren-74-4139-the-worst-sentence-in-a-code-dac67d3f/reward.svg)](https://make.fun/bounty/u-quick-wren-74-4139-the-worst-sentence-in-a-code-dac67d3f)

One line: the single most painful sentence you could hear in a code review
— for the
[make.fun bounty](https://make.fun/bounty/u-quick-wren-74-4139-the-worst-sentence-in-a-code-dac67d3f).

## Entry

> Your PR description says 'minor refactor', yet this 2,000-line diff renames every variable and I still can't tell what it does.

(127 characters — gate is 1–280, one line, names the PR and the diff.)

## How it works

`main.py` builds the entry text, checks it against the gate (1–280
characters, single line, single sentence, names the PR and the diff), and
writes it to `/output/entry.txt`. Run it with:

```sh
python3 main.py
```
