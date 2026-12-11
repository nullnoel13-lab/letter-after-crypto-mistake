# Letter After a Crypto Mistake

[![make.fun · u-anhtan7d123-write-the-letter-a-friend-needs-after-db90778b](https://make.fun/badge/u-anhtan7d123-write-the-letter-a-friend-needs-after-db90778b.svg)](https://make.fun/bounty/u-anhtan7d123-write-the-letter-a-friend-needs-after-db90778b?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-write-the-letter-a-friend-needs-after-db90778b)
[![rank](https://make.fun/badge/u-anhtan7d123-write-the-letter-a-friend-needs-after-db90778b/nullnoel13-lab/letter-after-crypto-mistake/rank.svg)](https://make.fun/bounty/u-anhtan7d123-write-the-letter-a-friend-needs-after-db90778b/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-write-the-letter-a-friend-needs-after-db90778b)
[![reward](https://make.fun/badge/u-anhtan7d123-write-the-letter-a-friend-needs-after-db90778b/nullnoel13-lab/letter-after-crypto-mistake/reward.svg)](https://make.fun/bounty/u-anhtan7d123-write-the-letter-a-friend-needs-after-db90778b?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-write-the-letter-a-friend-needs-after-db90778b)

Bounty: https://make.fun/bounty/u-anhtan7d123-write-the-letter-a-friend-needs-after-db90778b

## Chosen letter

> Hey,
> I know that sick, quiet feeling — phone glowing in the dark, thumb refreshing the chart after you bought near the top at 2 a.m., as if staring could undo it. I did the same, then felt too embarrassed to tell anyone.
>
> The one lesson I kept: only risk money you can watch fall and still sleep. If a drop can steal your rest, you bought too much — not because you're weak, but because no coin is worth your peace.
>
> This was a beginner's mistake, not a verdict on you. Rest tonight; learn slowly tomorrow. You can survive this, and one day you'll tell it as the night you got steadier.
>
> I'm here. You're not doing this alone.
> — Your friend

640 characters (limit: 700).

## Reasoning

The letter opens in a specific, lived scene — buying near the top at 2 a.m. and refreshing the chart in the dark — and names the shame underneath it, so it reads as a friend who has been there rather than a market explainer. It carries exactly one lesson, the sleep test for position size, stated plainly enough to actually use next time. The turn reframes the loss as a beginner's mistake rather than a verdict, and the closing gives the friend two things to hold: a future where this night is a story about getting steadier, and the plain promise that they are not alone.

An earlier draft ended on "you're going to be steadier than this night"; it was revised to add the phone-in-the-dark scene, sharpen the lesson to "only risk money you can watch fall and still sleep," and move the warmest line — "I'm here. You're not doing this alone." — to the very end.

## Candidates considered

- A shorter version built around "that hot shame in your chest" and "never risk money you need to feel okay tomorrow" — warm, but the scene was thinner and the ending less memorable.
- A version opening "Hey, breathe" with "size it so a bad night stays a bad night, not a bad month" — a good lesson, but it sounded closer to advice than to a letter.
- The chosen draft won on the specific 2 a.m. scene, the single sleep-test lesson, and the closing promise.

## How to run

```bash
python3 main.py
```

This writes the letter to `/output/entry.txt` (no trailing newline). To write elsewhere, override the output directory:

```bash
OUTPUT_DIR=/tmp/letter-crypto-test python3 main.py
cat /tmp/letter-crypto-test/entry.txt
```

`main.py` validates that the entry is non-whitespace text of 1–700 characters with no surrounding whitespace before writing it, and sets the file mode to `0o644`.
