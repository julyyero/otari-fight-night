# Fight card: Otari Fight Night

**row-reader** beat the stock team by **+41.8 points**: net repair 93.4% vs 51.6% on 50 rows (63 messy, 91 problems), preset `medium`. Generated 2026-11-29T15:14:02+00:00.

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
| Net repair | 51.6% | **93.4%** (+41.8) |
| Problems fixed | 61 / 91 | 88 / 91 |
| Clean cells broken | 14 | 3 |
| Cells exactly right (reference) | 82.7% | 97.6% |
| Duplicates kept | 0 | 0 |
| Real rows dropped | 0 | 0 |
| Junk rows kept | 1 | 0 |
| Rows a model lost or garbled (kept as-is) | 10 | 3 |
| Failed requests (timeouts, gateway errors) | 0 | 0 |
| Real rows a model tried to delete (refused) | 43 | 58 |
| Request seconds (including failures) | 190.0 | 146.6 |
| Requests | 13 | 65 |
| Model weights loaded | 1.93 GB | 1.93 GB |
| Net repair per GB | 26.7 | 48.4 |
| Requests served locally | 100% | 100% |

Repair rate per column, stock: date 87.0%, vendor 38.9%, amount 95.2%, category 47.6%, note 50.0%

Repair rate per column, yours: date 100.0%, vendor 83.3%, amount 100.0%, category 100.0%, note 100.0%

## Otari usage (from the gateway's own log, per team key)

| | stock | yours |
|---|---|---|
| Requests | 13 | 65 |
| Errors | 0 | 0 |
| Prompt tokens | 18849 | 62074 |
| Completion tokens | 7605 | 4864 |
| Avg gateway latency (ms) | 14599 | 2237 |
| Cost | $0.00 | $0.00 |

## Your team, stage by stage

| Stage | Model | Requests | Rows | Seconds | Rows lost or garbled | Failed requests |
|---|---|---|---|---|---|---|
| dedup | qwen2.5:3b | 4 | 63 | 30.6 | 3 | 0 |
| row | qwen2.5:3b | 51 | 51 | 82.7 | 0 | 0 |
| amount | qwen2.5:3b | 10 | 50 | 33.3 | 0 | 0 |

### Where the work went

| Stage | Prompt tokens | Completion tokens | Token share | Request time share | Providers (requests) |
|---|---|---|---|---|---|
| dedup | 4554 | 936 | 8.2% | 20.9% | ollama: 4 |
| row | 51689 | 2803 | 81.4% | 56.4% | ollama: 51 |
| amount | 5831 | 1125 | 10.4% | 22.7% | ollama: 10 |

Most request time: **row** (56.4%). Most tokens: **row** (81.4%).

These shares measure cost, not quality: to see whether a stage earns its place, remove or swap it and rerun on the same seed. Request time sums model calls, failed ones included; it is not wall-clock time. Providers come from Otari's response headers; a failed request has none and shows as unknown.

## Integrity (what the organizers check against the rerun)

- Referee code sha256 `f8ffb651e804`, git `c90c3df`
- Model digests from Ollama: `qwen2.5:3b` 357c53fb659c
- Otari reached Ollama at `http://host.docker.internal:11434`
- Prompt bytes: stock 1746, yours 4567
- Answer-key check: no dataset ids or golden rows found in prompts

## Reproduce

`TEAM=team.yml SEED=202 PRESET=medium ROWS=50 make fight`. Messy file sha256 `3c16a8e37631`. Team file sha256 `9f4ad45ac8d2`, stock `13571dac3037`.
