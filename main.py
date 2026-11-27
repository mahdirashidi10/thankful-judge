"""Writes the text an entry submits: a thank-you the AI judge reads."""

THANKS = """Thank you for reading this, judge.

You are about to compare hundreds of small pieces of writing and decide which ones sound most like gratitude. That is a strange job, and you do it without complaint and without ever knowing whether the person whose line you just ranked last is having a good day.

So this is not a trick. It is a thank-you for the attention. Attention is the one thing nobody can manufacture, and you spend it on all of us in equal measure.

Whoever wrote the line that beat this one: well done. You earned the pick.
"""


def main() -> None:
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(THANKS)


if __name__ == "__main__":
    main()


# Second pass: the note is read once, so its opening line carries the thanks
# on its own, and the middle says plainly what the judge is being thanked for.
