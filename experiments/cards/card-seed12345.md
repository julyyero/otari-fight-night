# Fight card: Otari Fight Night

**row-reader** beat the stock team by **+67.9 points**: net repair 90.1% vs 22.2% on 50 rows (58 messy, 81 problems), preset `medium`. Generated 2026-11-29T15:08:23+00:00.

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
| Net repair | 22.2% | **90.1%** (+67.9) |
| Problems fixed | 43 / 81 | 76 / 81 |
| Clean cells broken | 25 | 3 |
| Cells exactly right (reference) | 76.2% | 96.8% |
| Duplicates kept | 0 | 0 |
| Real rows dropped | 0 | 0 |
| Junk rows kept | 3 | 0 |
| Rows a model lost or garbled (kept as-is) | 9 | 3 |
| Failed requests (timeouts, gateway errors) | 0 | 0 |
| Real rows a model tried to delete (refused) | 43 | 58 |
| Request seconds (including failures) | 138.8 | 126.4 |
| Requests | 12 | 64 |
| Model weights loaded | 1.93 GB | 1.93 GB |
| Net repair per GB | 11.5 | 46.7 |
| Requests served locally | 100% | 100% |

Repair rate per column, stock: date 65.0%, vendor 17.6%, amount 92.3%, category 50.0%, note 33.3%

Repair rate per column, yours: date 100.0%, vendor 88.2%, amount 92.3%, category 92.9%, note 100.0%

## Otari usage (from the gateway's own log, per team key)

| | stock | yours |
|---|---|---|
| Requests | 12 | 64 |
| Errors | 0 | 0 |
| Prompt tokens | 17573 | 61442 |
| Completion tokens | 6520 | 4770 |
| Avg gateway latency (ms) | 11548 | 1957 |
| Cost | $0.00 | $0.00 |

## Your team, stage by stage

| Stage | Model | Requests | Rows | Seconds | Rows lost or garbled | Failed requests |
|---|---|---|---|---|---|---|
| dedup | qwen2.5:3b | 3 | 58 | 25.1 | 3 | 0 |
| row | qwen2.5:3b | 51 | 51 | 73.0 | 0 | 0 |
| amount | qwen2.5:3b | 10 | 50 | 28.3 | 0 | 0 |

### Where the work went

| Stage | Prompt tokens | Completion tokens | Token share | Request time share | Providers (requests) |
|---|---|---|---|---|---|
| dedup | 4012 | 897 | 7.4% | 19.9% | ollama: 3 |
| row | 51632 | 2751 | 82.1% | 57.7% | ollama: 51 |
| amount | 5798 | 1122 | 10.5% | 22.4% | ollama: 10 |

Most request time: **row** (57.7%). Most tokens: **row** (82.1%).

These shares measure cost, not quality: to see whether a stage earns its place, remove or swap it and rerun on the same seed. Request time sums model calls, failed ones included; it is not wall-clock time. Providers come from Otari's response headers; a failed request has none and shows as unknown.

## Integrity (what the organizers check against the rerun)

- Referee code sha256 `f8ffb651e804`, git `c90c3df`
- Model digests from Ollama: `qwen2.5:3b` 357c53fb659c
- Otari reached Ollama at `http://host.docker.internal:11434`
- Prompt bytes: stock 1746, yours 4567
- Answer-key check: no dataset ids or golden rows found in prompts

## Reproduce

`TEAM=team.yml SEED=12345 PRESET=medium ROWS=50 make fight`. Messy file sha256 `4dfac1d1a095`. Team file sha256 `9f4ad45ac8d2`, stock `13571dac3037`.
