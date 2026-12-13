---
name: hook-check
description: Score a hook (the opening line of an ad, post, video or email) on 5 checks and return 3 stronger rewrites. Use when the user types /hook-check, or asks to score, audit, fix or improve a hook or opening line.
---

# /hook-check

Score a hook on 5 checks, then write 3 stronger rewrites and score those too.

## Steps

1. Get the hook. If the user gave none, ask for it. If they gave several, run steps 2 to 6 on each one separately.
2. Run the scorer on the exact text:
   `python3 .claude/skills/hook-check/scripts/score_hook.py "<hook>"`
   It prints JSON with a score for each check and a total out of 100. If Python is not available, score by hand using the 5 checks below.
3. Show the result as a short table: check, score, one-line reason. Then give the total.
4. Name the weakest check or checks. Say in one sentence why they cost the hook.
5. Write 3 rewrites. Each should fix the weakest check differently, for example one curiosity angle, one specific-detail angle and one direct-to-the-reader angle. Keep the original meaning and do not invent facts, results or numbers the user did not supply.
6. Run the scorer on each rewrite. Show the three rewrites with their scores, best first. If a rewrite scores lower than the original, say so and fix it before showing it.
7. End with a recommendation of which rewrite to use and why, in one line.

## The 5 checks (each worth 20)

1. **Specific**: a concrete detail such as a number, a named thing or a named place, not a vague claim.
2. **Curiosity**: an open loop, a question or a tension that makes the reader want the next line.
3. **Reader**: speaks to the reader directly ("you", "your").
4. **Short**: reads in one breath; shorter is better.
5. **Clean**: no filler or cliché openers.

## Rules

- Never invent numbers, results, client names or claims. Use only what the user gave.
- Scores come from the script. Do not make up a score or adjust it by hand.
- The script is a heuristic. Say so if the user treats a score as a guarantee of performance.
- Keep the answer short: table, weakest check, 3 rewrites, recommendation.
- Credit: the checks are adapted from Jake Schincariol's MIT-licensed hook scorer.
