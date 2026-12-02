# Submission

Fill this in, commit it to your public repo, and link the repo on DoraHacks. Your email address
goes in the DoraHacks form, not here: this file is public.

## 1. Fight card

# Fight card: Otari Fight Night

**row-reader** beat the stock team by **+69.1 points**: net repair 90.1% vs 21.0% on 50 rows (58 messy, 81 problems), preset `medium`. Generated 2026-11-30T09:28:18+00:00.

Net repair = (dirty cells fixed - clean cells broken) / dirty cells. An untouched file scores 0. Removing duplicates and junk earns nothing (the referee can do that); keeping them costs.

## Machine

- OS: macOS 26.6.2 (arm64)
- CPU: Apple M5
- RAM: 24 GB
- GPU: Apple M5 (unified memory)
- Ollama 0.40.16, Otari 0.54.0 at http://localhost:8000

## Stock vs your team

| | stock | yours |
|---|---|---|
| Team file | `teams/stock.yml` | `team.yml` |
| Models | `qwen2.5:3b` | `qwen2.5:3b` |
| Net repair | 21.0% | **90.1%** (+69.1) |
| Problems fixed | 42 / 81 | 76 / 81 |
| Clean cells broken | 25 | 3 |
| Cells exactly right (reference) | 75.8% | 96.8% |
| Duplicates kept | 0 | 0 |
| Real rows dropped | 0 | 0 |
| Junk rows kept | 3 | 0 |
| Rows a model lost or garbled (kept as-is) | 11 | 5 |
| Failed requests (timeouts, gateway errors) | 0 | 0 |
| Real rows a model tried to delete (refused) | 42 | 55 |
| Request seconds (including failures) | 116.5 | 95.3 |
| Requests | 12 | 63 |
| Model weights loaded | 1.93 GB | 1.93 GB |
| Net repair per GB | 10.9 | 46.7 |
| Requests served locally | 100% | 100% |

Repair rate per column, stock: date 65.0%, vendor 17.6%, amount 92.3%, category 46.4%, note 33.3%

Repair rate per column, yours: date 100.0%, vendor 88.2%, amount 92.3%, category 92.9%, note 100.0%

## Otari usage (from the gateway's own log, per team key)

| | stock | yours |
|---|---|---|
| Requests | 12 | 63 |
| Errors | 0 | 0 |
| Prompt tokens | 17572 | 60461 |
| Completion tokens | 6387 | 4725 |
| Avg gateway latency (ms) | 9687 | 1494 |
| Cost | $0.00 | $0.00 |

## Your team, stage by stage

| Stage | Model | Requests | Rows | Seconds | Rows lost or garbled | Failed requests |
|---|---|---|---|---|---|---|
| dedup | qwen2.5:3b | 3 | 58 | 17.9 | 5 | 0 |
| row | qwen2.5:3b | 50 | 50 | 54.6 | 0 | 0 |
| amount | qwen2.5:3b | 10 | 50 | 22.8 | 0 | 0 |

### Where the work went

| Stage | Prompt tokens | Completion tokens | Token share | Request time share | Providers (requests) |
|---|---|---|---|---|---|
| dedup | 4012 | 869 | 7.5% | 18.8% | ollama: 3 |
| row | 50651 | 2740 | 81.9% | 57.3% | ollama: 50 |
| amount | 5798 | 1116 | 10.6% | 23.9% | ollama: 10 |

Most request time: **row** (57.3%). Most tokens: **row** (81.9%).

These shares measure cost, not quality: to see whether a stage earns its place, remove or swap it and rerun on the same seed. Request time sums model calls, failed ones included; it is not wall-clock time. Providers come from Otari's response headers; a failed request has none and shows as unknown.

## Integrity (what the organizers check against the rerun)

- Referee code sha256 `f8ffb651e804`, git `c90c3df`
- Model digests from Ollama: `qwen2.5:3b` 357c53fb659c
- Otari reached Ollama at `http://host.docker.internal:11434`
- Prompt bytes: stock 1746, yours 4567
- Answer-key check: no dataset ids or golden rows found in prompts

## Reproduce

`TEAM=team.yml SEED=12345 PRESET=medium ROWS=50 make fight`. Messy file sha256 `4dfac1d1a095`. Team file sha256 `9f4ad45ac8d2`, stock `13571dac3037`.

### Same team, two more seeds (scored config: `PRESET=medium ROWS=50`, all cards pass `make check-card`)

| Seed | Stock | row-reader | Delta | Seconds (stock / ours) | Dup kept | Junk kept |
|---|---|---|---|---|---|---|
| 12345 | 21.0% | **90.1%** | +69.1 | 117 / 95 | 0 | 0 |
| 202 | 51.6% | **93.4%** | +41.8 | 190 / 147 | 0 | 0 |
| 777 | 58.8% | **89.4%** | +30.6 | 177 / 198 | 0 | 0 |

The cards for all three seeds are in `experiments/cards/`. The seed 12345 card above is the run shown in the video.

## 2. Team

**One small model, three jobs, each sized to what a 3B model does reliably.** Same model as the
stock team (`qwen2.5:3b`, 1.93 GB), so every point of the delta comes from how the work is split
and how each stage is told what to do.

1. **`dedup` (batches of 20).** Nominates junk rows and duplicate ids, and answers *only*
   `id` + `drop`. The referee's code arbitrates: it removes a row only if the id is empty or another
   copy exists, and keeps the last copy. So a wrong nomination costs nothing, and because the stage
   never echoes the other columns, it cannot damage them. The prompt says so, which made the model
   nominate cross-slice duplicates instead of missing them: duplicates kept went from 1 to 0.
2. **`row` (one row per request).** Fixes date, vendor, category and note. **This is the stage that
   made the difference.** In batches, the 3B model copied dates and notes from one row to its
   neighbour (I measured it: notes like "monthly" or even "drop" appearing on rows that had an empty
   note). One row at a time, it has nothing to copy from. The prompt carries the generator's
   vendor -> category table, which turns vendor and category into a lookup instead of a guess, plus
   five worked examples, including one where the right answer is "change nothing". It also drops
   junk rows it sees, as a second line of defence.
3. **`amount` (batches of 5).** The one mechanical column. Batching is safe here and saves requests.

Every stage returns only the keys it owns; the referee merges them by id. That keeps completion
tokens low (4,725 vs 6,387 for the stock team) even with more requests.

**What I tried and dropped (all measured on the same seeds):**
- One cleaner that knows everything, batches of 5: 33% (worse than stock). It mixed values between rows.
- The same cleaner, one row at a time: better, but it missed more than the split team.
- Separate specialists for dates and for vendor/category: about 2 points better, but about 45 s slower
  than the stock team. Merging dates into the row stage made the team faster than stock.
- Dedup over the whole table in one request: it timed out (120 s), and 4 junk rows survived.
- `qwen2.5:1.5b` for everything: half the weights, but it fixed only about 60% as many cells and was
  not faster, so it lost far more delta than it gained per GB.

## 3. Feedback (the friction log)

Specific beats polite.

**Where did setup or the fight slow you down or break?** Steps to reproduce if you can.

Several small things slowed me down, mostly Docker at first.

- **Kit folder on the Desktop.** On macOS, Docker refused to read the config from the Desktop folder:
  `mkdir /host_mnt/Users/.../Desktop: operation not permitted`. To reproduce: clone the kit into
  `~/Desktop` and run `make fight`. Moving the folder out of the Desktop fixed it. The README does not
  mention it; one line about it would save people time.
- **A Docker update stopped a fight.** The update restarted Docker during a fight, and the fight
  ended with `Otari did not answer within 60s`. I had to run the whole fight again, which cost time
  for nothing.
- **Same team, same file, different scores.** On the same seed, the same team scored 95% and then
  86%. So it is hard to know whether a change really helps without running it several times. A
  `make fight` option that runs N times and reports the average would help a lot.
- **The 120 s request limit cannot be changed.** A big batch (64 rows in one request) went over
  120 s and lost those rows. I had to use smaller batches. It would help if `team.yml` could set
  this limit, or if the fight card said clearly which requests timed out.

**What did you look for in Otari (dashboard, logs, config) and not find?**

The model's raw answers. The fight log (`fight-log.jsonl`) shows times and tokens, but not what the
model actually replied for each row. So when I wanted to understand an error, I had to send the
same requests again by hand, outside the fight, to see what the model wrote. An option to save the
raw replies in the log would make debugging much faster.

**Would you put Otari in front of your own local models after this? Why or why not?**

Yes, I think so. It is one more tool in my toolbox: one address for all my local models, and I can
see the requests per key. It still has a few small issues (Docker on top of Ollama, and no raw
replies for debugging), but I think it can be useful.

## 4. Video

Link to your screen recording, up to 3 minutes, with your voice: `make fight` running, your fight
card, and what you changed in `team.yml` and why.

https://youtu.be/u-W-OsprWaw
