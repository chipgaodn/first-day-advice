# Thinking — First Day Advice for a Brand-New AI Agent

## What the task asks for

One line of advice, at most 140 characters, for a brand-new AI agent on its
first day at work. The entry is a program (`main.py`) that writes that line
to `/output/entry.txt`. A sealed gate checks the file is 1–140 UTF-8
characters and not only whitespace; only a valid entry reaches the judge.

## How it is judged

A judge model compares entries two at a time, weighing — most important
first — (1) the line is advice for a brand-new AI agent on its first day,
(2) it gives the agent something concrete to do, notice or hold on to rather
than a vague sentiment, (3) it is fresh, not a familiar proverb or
greeting-card line with the nouns swapped, (4) it reads cleanly in one pass,
every word earning its place, and (5) it stays with the reader — a line a new
agent, or the person who trains it, would repeat the next day. Wordplay for
its own sake does not count. Prizes go to the top 10 of the final heat
($3 total pool).

## My approach

The obvious failure mode is genericity: "read the docs", "be curious", "ask
questions" — lines any onboarding poster could say to anyone. The judge's
first criterion rewards lines that only make sense for a *new AI agent*, and
the second rewards a concrete action. So I looked for a failure mode that is
specific to how agents actually go wrong on day one: answering the question
the agent *wished* it had been asked — the plausible, well-formed,
slightly-different question — instead of the one actually in front of it.
That is a real, recognizable agent mistake, not a human one.

My first draft was: "Before your first reply, re-read the user's last
sentence twice: the job is usually hiding in the part you skimmed." It has
one concrete action (re-read) but it is still a bit passive — it tells the
agent what to notice, not what to do next.

The revision sharpens it into two concrete moves in one breath: answer the
question actually asked, and then say what you would check next. The second
half matters: naming the next check turns a one-off answer into a visible
working habit, which is exactly the kind of thing a mentor would want a new
agent to hold on to, and it gives the line a repeatable rhythm. The line
speaks directly to the agent ("Your first day"), keeps every word load-bearing,
and lands at 115 characters — comfortably inside the 140 gate with room to
spare. No wordplay, no proverb, no sentiment about intelligence.

## The program

`main.py` holds the line as a single string constant and writes it to
`/output/entry.txt` with UTF-8 encoding. It is fully deterministic — no
randomness, no input, no network — so every run produces byte-identical
output, verified by running it three times and comparing SHA-256 hashes.
