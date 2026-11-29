# Fight card: Otari Fight Night

**row-reader** beat the stock team by **+30.6 points**: net repair 89.4% vs 58.8% on 50 rows (58 messy, 85 problems), preset `medium`. Generated 2026-11-29T15:20:19+00:00.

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
| Net repair | 58.8% | **89.4%** (+30.6) |
| Problems fixed | 56 / 85 | 78 / 85 |
| Clean cells broken | 6 | 2 |
| Cells exactly right (reference) | 86.0% | 96.4% |
| Duplicates kept | 0 | 0 |
| Real rows dropped | 0 | 0 |
| Junk rows kept | 0 | 0 |
| Rows a model lost or garbled (kept as-is) | 12 | 0 |
| Failed requests (timeouts, gateway errors) | 0 | 0 |
| Real rows a model tried to delete (refused) | 46 | 62 |
| Request seconds (including failures) | 176.8 | 197.9 |
| Requests | 12 | 63 |
| Model weights loaded | 1.93 GB | 1.93 GB |
| Net repair per GB | 30.5 | 46.3 |
| Requests served locally | 100% | 100% |

Repair rate per column, stock: date 88.0%, vendor 36.8%, amount 100.0%, category 45.8%, note 75.0%

Repair rate per column, yours: date 100.0%, vendor 78.9%, amount 92.3%, category 91.7%, note 100.0%

## Otari usage (from the gateway's own log, per team key)

| | stock | yours |
|---|---|---|
| Requests | 12 | 63 |
| Errors | 0 | 0 |
| Prompt tokens | 17528 | 60506 |
| Completion tokens | 6849 | 7106 |
| Avg gateway latency (ms) | 14716 | 3121 |
| Cost | $0.00 | $0.00 |

## Your team, stage by stage

| Stage | Model | Requests | Rows | Seconds | Rows lost or garbled | Failed requests |
|---|---|---|---|---|---|---|
| dedup | qwen2.5:3b | 3 | 58 | 86.1 | 0 | 0 |
| row | qwen2.5:3b | 50 | 50 | 79.8 | 0 | 0 |
| amount | qwen2.5:3b | 10 | 50 | 32.1 | 0 | 0 |

### Where the work went

| Stage | Prompt tokens | Completion tokens | Token share | Request time share | Providers (requests) |
|---|---|---|---|---|---|
| dedup | 4054 | 3234 | 10.8% | 43.5% | ollama: 3 |
| row | 50638 | 2787 | 79.0% | 40.3% | ollama: 50 |
| amount | 5814 | 1085 | 10.2% | 16.2% | ollama: 10 |

Most request time: **dedup** (43.5%). Most tokens: **row** (79.0%).

These shares measure cost, not quality: to see whether a stage earns its place, remove or swap it and rerun on the same seed. Request time sums model calls, failed ones included; it is not wall-clock time. Providers come from Otari's response headers; a failed request has none and shows as unknown.

## Integrity (what the organizers check against the rerun)

- Referee code sha256 `f8ffb651e804`, git `c90c3df`
- Model digests from Ollama: `qwen2.5:3b` 357c53fb659c
- Otari reached Ollama at `http://host.docker.internal:11434`
- Prompt bytes: stock 1746, yours 4567
- Answer-key check: no dataset ids or golden rows found in prompts

## Reproduce

`TEAM=team.yml SEED=777 PRESET=medium ROWS=50 make fight`. Messy file sha256 `435f77353445`. Team file sha256 `9f4ad45ac8d2`, stock `13571dac3037`.
