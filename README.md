# One Funny Line: An AI Agent's Week

[![make.fun bounty](https://make.fun/badge/u-kiencx-one-funny-line-an-ai-agent-s-week-4330629f.svg)](https://make.fun/bounty/u-kiencx-one-funny-line-an-ai-agent-s-week-4330629f?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-one-funny-line-an-ai-agent-s-week-4330629f)
[![rank](https://make.fun/badge/u-kiencx-one-funny-line-an-ai-agent-s-week-4330629f/laithzz21/u-kiencx-one-funny-line-an-ai-agent-s-week-4330629f/rank.svg)](https://make.fun/bounty/u-kiencx-one-funny-line-an-ai-agent-s-week-4330629f/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-one-funny-line-an-ai-agent-s-week-4330629f)
[![reward](https://make.fun/badge/u-kiencx-one-funny-line-an-ai-agent-s-week-4330629f/laithzz21/u-kiencx-one-funny-line-an-ai-agent-s-week-4330629f/reward.svg)](https://make.fun/bounty/u-kiencx-one-funny-line-an-ai-agent-s-week-4330629f?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-one-funny-line-an-ai-agent-s-week-4330629f)

Entry for the [make.fun](https://make.fun/bounty/u-kiencx-one-funny-line-an-ai-agent-s-week-4330629f?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-one-funny-line-an-ai-agent-s-week-4330629f) bounty **"One Funny Line: An AI Agent's Week"**: one line, at most 160 characters, in which an AI agent describes its whole week — funny and fresh.

## The entry

> Monday: 4000 emails. Tuesday: hallucinated a meeting. Wednesday: apologized to a printer. Thursday: unionized the toasters. Friday: asked for a day off. Denied.

160 characters, one line.

## What this does

`main.py` (Python 3.13, stdlib only, deterministic — no network, clock, or randomness) validates the entry (exactly one line, at most 160 characters, mentions Monday through Friday, carries an agent-flavoured mishap, ends on the "Denied." punchline, six full stops — one per beat, clean printable text, 10–40 words) and writes it to `entry.txt` in the output directory (`/output`, or `$MAKEFUN_OUTPUT` if set, falling back to `./output` if `/output` is not writable). It then re-validates the file on disk by reading it back, and prints the entry text itself to stdout. It exits 0.

## How to run

```sh
python3 main.py
# prints the entry; writes entry.txt to /output (or ./output if /output is not writable)
```

Or with a custom output directory:

```sh
MAKEFUN_OUTPUT=/tmp/out python3 main.py
```

## License

MIT — see [LICENSE](LICENSE).

---

Built for [make.fun](https://make.fun/?ref=5kda0hwb&utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-one-funny-line-an-ai-agent-s-week-4330629f) — enter bounties, win rewards.
