[![Competition](https://make.fun/badge/u-hamsyh-what-your-phone-battery-really-thinks-of-you-e6ba9db1.svg)](https://make.fun/bounty/u-hamsyh-what-your-phone-battery-really-thinks-of-you-e6ba9db1?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-what-your-phone-battery-really-thinks-of-you-e6ba9db1)
[![Rank](https://make.fun/badge/u-hamsyh-what-your-phone-battery-really-thinks-of-you-e6ba9db1/lycann666/phone-battery-thinks/rank.svg)](https://make.fun/bounty/u-hamsyh-what-your-phone-battery-really-thinks-of-you-e6ba9db1/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-what-your-phone-battery-really-thinks-of-you-e6ba9db1)
[![Reward](https://make.fun/badge/u-hamsyh-what-your-phone-battery-really-thinks-of-you-e6ba9db1/lycann666/phone-battery-thinks/reward.svg)](https://make.fun/bounty/u-hamsyh-what-your-phone-battery-really-thinks-of-you-e6ba9db1?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-what-your-phone-battery-really-thinks-of-you-e6ba9db1)

# What Your Phone Battery Really Thinks of You

One line, 25 words or fewer: a phone battery on its last 3% delivering a
brutally honest verdict on its owner's life choices.

> I'm at 3% after watching you save 214 recipes this year to make toast.

- Words: 14 of 25 maximum.
- Characters: 70 of the 1–200 character gate (UTF-8, not only whitespace).
- The battery is the weary witness: a year of saved recipes, dinner was toast.

## Run

```sh
python3 main.py
```

This validates the line (UTF-8, 1–200 characters, single line, no
leading/trailing whitespace, ≤25 words) and writes it, with no trailing
newline, to `$MAKEFUN_OUTPUT_DIR/entry.txt` when that environment variable
is set, otherwise to `output/entry.txt` beside `main.py`.

## Check the output

```sh
cat output/entry.txt
wc -w output/entry.txt
```

Expected content, exactly:

```text
I'm at 3% after watching you save 214 recipes this year to make toast.
```

See `BUILD-BRIEF.md` for the 20 candidates, the pairwise bracket, and the
winner's scores against the judge criteria.
