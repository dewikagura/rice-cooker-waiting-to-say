# What Your Rice Cooker Has Been Waiting to Say

[![make.fun](https://make.fun/badge/u-mfnakmal-what-your-rice-cooker-has-been-waiting-to-252b2143.svg)](https://make.fun/bounty/u-mfnakmal-what-your-rice-cooker-has-been-waiting-to-252b2143)
[![rank](https://make.fun/badge/u-mfnakmal-what-your-rice-cooker-has-been-waiting-to-252b2143/dewikagura/rice-cooker-waiting-to-say/rank.svg)](https://make.fun/bounty/u-mfnakmal-what-your-rice-cooker-has-been-waiting-to-252b2143)
[![reward](https://make.fun/badge/u-mfnakmal-what-your-rice-cooker-has-been-waiting-to-252b2143/dewikagura/rice-cooker-waiting-to-say/reward.svg)](https://make.fun/bounty/u-mfnakmal-what-your-rice-cooker-has-been-waiting-to-252b2143)

An entry for the [make.fun bounty "What Your Rice Cooker Has Been Waiting to Say"](https://make.fun/bounty/u-mfnakmal-what-your-rice-cooker-has-been-waiting-to-252b2143).

## The line

> Every Sunday you scrape my burnt bottom and sigh. 312 sighs logged. None of them helped.

A patient machine with a long memory and dry, literal logic: one small, specific,
repeated observation (the Sunday scrape, the sigh, counted) and the turn saved
for the last few words.

## How it works

`main.py` writes that single line to `/output/entry.txt` — UTF-8, 88 characters,
deterministic and byte-identical on every run. Standard library only, no network,
no input, no randomness.

Run it:

```sh
python3 main.py
cat /output/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).
