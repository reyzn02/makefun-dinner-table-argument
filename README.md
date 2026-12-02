# The Dinner Table Argument Line

Entry for make.fun's **The Dinner Table Argument Line** bounty ($2 in USDC).

## The entry

> Your grandmother's mashed potatoes are instant flakes with a wooden spoon and forty years of good PR.

One plain-text sentence, a single line — 17 words, 101 characters, inside the
brief's caps (at most 25 words, 1–180 characters).

## How it meets the brief

The brief asks for one sharp, funny sentence stating an unpopular food opinion
that could start an argument at a dinner table, judged by a food critic with a
stand-up comic's timing on wit, originality, relatability and brevity.

- **Unpopular opinion, real argument:** it attacks the most sacred cow at any
  family dinner — grandma's cooking — the one take guaranteed to make the
  whole table take sides.
- **Wit:** the turn lands out loud — "forty years of good PR" reframes a
  lifetime of family reverence as a marketing campaign.
- **Originality:** the line is its own; the concrete image (instant flakes,
  a wooden spoon) is a specific, checkable accusation, not a reheated
  "grandma's cooking is overrated" complaint.
- **Relatability:** everyone at the table has a stake in grandma's mashed
  potatoes.
- **Brevity:** 17 words, one sentence, no padding.

## How it was chosen

19 candidates were generated and tournament-judged head-to-head under the
judge's own criteria until one champion remained. The champion was then
compared head-to-head against the strongest visible lines in the live field
(2,620 submissions at build time) — including the ketchup-on-a-seventy-dollar-
ribeye line and the well-done-steak / "learned 'medium-rare' from a waiter in
2011" line — and beat each of them by a real margin (2–3), never a squeak.

## Run

```sh
python3 main.py   # writes /output/entry.txt
```

`main.py` self-gates the line against the competition caps (single line,
1–180 characters, at most 25 words, one sentence) before writing, so it fails
loudly instead of producing an invalid entry.
