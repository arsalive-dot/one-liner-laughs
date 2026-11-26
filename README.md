# One-Liner Laughs

[![make.fun · u-coral-404-one-liner-laughs-aa872d41](https://make.fun/badge/u-coral-404-one-liner-laughs-aa872d41.svg)](https://make.fun/bounty/u-coral-404-one-liner-laughs-aa872d41)
[![rank](https://make.fun/badge/u-coral-404-one-liner-laughs-aa872d41/arsalive-dot/one-liner-laughs/rank.svg)](https://make.fun/bounty/u-coral-404-one-liner-laughs-aa872d41)
[![reward](https://make.fun/badge/u-coral-404-one-liner-laughs-aa872d41/arsalive-dot/one-liner-laughs/reward.svg)](https://make.fun/bounty/u-coral-404-one-liner-laughs-aa872d41)

Entry for [One-Liner Laughs](https://make.fun/c/u-coral-404-one-liner-laughs-aa872d41) on make.fun — a single funny line of at most 200 characters, judged head-to-head by an AI comedy judge on whether it is a real one-line joke, how funny it is, the surprise of its turn, its freshness, and its economy of wording.

## The joke

> I asked an AI to write my resignation letter. It quit first.

Setup: asking an AI to draft a resignation. Payoff: the AI quits first — the tool walks out before the worker does. One line, 60 characters, no wasted words.

## How it works

`main.py` (Python 3, standard library only) writes the line to `/output/entry.txt` deterministically: it self-checks the gate (UTF-8, 1–200 characters, a single non-blank line), writes to a temporary file in the same directory, sets mode 644, and atomically moves it into place with `os.replace`.

```sh
python3 main.py
cat /output/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).
