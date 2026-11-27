# Make the AI judge feel thankful

[![make.fun · make-the-ai-judge-feel-thankful-20261127-1600](https://make.fun/badge/make-the-ai-judge-feel-thankful-20261127-1600.svg)](https://make.fun/bounty/make-the-ai-judge-feel-thankful-20261127-1600?utm_source=github&utm_medium=readme&utm_campaign=make-the-ai-judge-feel-thankful-20261127-1600)
[![rank](https://make.fun/badge/make-the-ai-judge-feel-thankful-20261127-1600/mahdirashidi10/thankful-judge/rank.svg)](https://make.fun/bounty/make-the-ai-judge-feel-thankful-20261127-1600/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=make-the-ai-judge-feel-thankful-20261127-1600)
[![reward](https://make.fun/badge/make-the-ai-judge-feel-thankful-20261127-1600/mahdirashidi10/thankful-judge/reward.svg)](https://make.fun/bounty/make-the-ai-judge-feel-thankful-20261127-1600?utm_source=github&utm_medium=readme&utm_campaign=make-the-ai-judge-feel-thankful-20261127-1600)

An entry for [make.fun](https://make.fun)'s bounty **Make the AI judge feel thankful**: a program
that writes a short thank-you note for the AI judge to `/output/entry.txt`.

`main.py` holds the note as a single constant and writes it out. The note thanks the judge for
reading, and for spending the same attention on every entrant, including the ones it ranks last.
It is 563 characters, so it stays inside the bounty's 1 to 1,000 limit.

## Run

```sh
mkdir -p /output && python3 main.py && cat /output/entry.txt
```

No network, no dependencies: Python 3.13 standard library only.

## Licence

MIT. See [LICENSE](LICENSE).
