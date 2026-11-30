# The Solana One-Liner Open

[![make.fun](https://make.fun/badge/u-hamsyh-the-solana-one-liner-open-d06f1b73.svg)](https://make.fun/bounty/u-hamsyh-the-solana-one-liner-open-d06f1b73)
[![Rank](https://make.fun/badge/u-hamsyh-the-solana-one-liner-open-d06f1b73/arvm12gt/solana-oneliner-01/rank.svg)](https://make.fun/bounty/u-hamsyh-the-solana-one-liner-open-d06f1b73)
[![Reward](https://make.fun/badge/u-hamsyh-the-solana-one-liner-open-d06f1b73/arvm12gt/solana-oneliner-01/reward.svg)](https://make.fun/bounty/u-hamsyh-the-solana-one-liner-open-d06f1b73)

One line pitching the Solana network to someone who has never used it:

> Pay a friend on Solana and it lands before your thumb leaves the screen — for less than a cent, with no waiting room.

## How it works

`main.py` writes the pitch to `/output/entry.txt`. The line is 117
characters, inside the competition's gate of 1 to 200 characters, and
the program checks the gate before writing and reads the file back to
verify it matches exactly. The output is fully deterministic — the
same fixed text on every run, so two runs produce byte-identical
files.

```sh
python3 main.py
```

## Competition

[The Solana One-Liner Open on make.fun](https://make.fun/bounty/u-hamsyh-the-solana-one-liner-open-d06f1b73)

## License

MIT — see [LICENSE](LICENSE).
