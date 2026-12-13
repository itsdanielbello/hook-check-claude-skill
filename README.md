# /hook-check: score and fix your hooks

A Claude Code skill. Give it a hook and it scores it on 5 checks, then writes 3 stronger rewrites and scores those too, all inside Claude Code.

## Install

Copy this folder to `.claude/skills/hook-check/` in your project (or in your user-level `.claude/skills/` to use it everywhere). You need Python 3 for the scorer; nothing else to install.

## Use

In Claude Code, type:

```
/hook-check Our new course is really great and we think you will love it
```

### Example result (example only, not real output)

```
Check      Score  Reason
Specific   low    no concrete detail
Curiosity  low    no open loop
Reader     high   speaks to "you"
Short      high   one breath
Clean      low    filler opener

Weakest: Specific, Curiosity, Clean.

Rewrites (example):
1. The one thing you skip in week one that quietly kills the rest
2. You paste your hook in. Claude tells you which of 5 checks it fails
3. Why your first line loses people before they read the second
```

In the proposer's 8 Dec dry run, a weak hook scored 76 to 80 after rewrite.

## What's inside

- `SKILL.md`: the `/hook-check` skill
- `scripts/score_hook.py`: the scorer (standard library only)
- `scripts/jake-schincariol-license.txt`: the MIT licence of the scorer this is adapted from
- `LICENSE`: MIT, Daniel Bello

Any scores shown in examples are marked example. The scorer is a rule-based heuristic, not a prediction of performance.

## Credit

The scoring checks are adapted from Jake Schincariol's MIT-licensed hook scorer. His licence text is included in `scripts/jake-schincariol-license.txt`. The wording of the checks and the code in this folder are a rewrite, so any flaws are mine, not his.

## Sources

- Jake Schincariol's MIT-licensed hook scorer (the source of the 5-check approach).
- Claude Code skills: a folder with a `SKILL.md` placed in `.claude/skills/<name>/`.

## Licence

MIT, copyright Daniel Bello. See `LICENSE`.
