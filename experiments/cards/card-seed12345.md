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
