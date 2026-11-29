"""Prompt lab: run one specialist prompt over the whole messy file in batches, against local Ollama,
and score only the columns it owns: dirty cells fixed, dirty cells missed, clean cells broken.
Usage: uv run python experiments/bench.py PROMPT MODEL BATCH col1,col2 [--show]
Not part of the scored fight; the fight always goes through Otari."""

import csv
import json
import re
import sys
import time
import urllib.request

PROMPT, MODEL, BATCH, COLS = sys.argv[1], sys.argv[2], int(sys.argv[3]), sys.argv[4].split(",")
SHOW = "--show" in sys.argv
import os
DATA = os.environ.get("BENCH_DATA", "data")

sample = list(csv.DictReader(open("data/sample.csv")))
cols = list(sample[0].keys())
sample_text = "\n".join([",".join(cols)] + [",".join(r[c] for c in cols) for r in sample])
system = open(PROMPT).read().replace("{sample}", sample_text).strip()
messy = [r for r in csv.DictReader(open(DATA + "/messy.csv")) if r["id"]]
golden = {r["id"]: r for r in csv.DictReader(open(DATA + "/golden.csv"))}

fixed = missed = broken = unparsed = 0
t0 = time.perf_counter()
for i in range(0, len(messy), BATCH):
    rows = messy[i:i + BATCH]
    user = ("Rows:\n" + json.dumps(rows, ensure_ascii=False) + "\n\nReturn the corrected rows as a JSON array of objects "
            'with the same keys and every value as a string. A junk row or a duplicate that should be removed gets "drop": true.')
    body = {"model": MODEL, "messages": [{"role": "system", "content": system}, {"role": "user", "content": user}],
            "stream": False, "options": {"temperature": 0.1, "num_predict": 120 * len(rows) + 200}}
    req = urllib.request.Request("http://localhost:11434/api/chat", json.dumps(body).encode(), {"Content-Type": "application/json"})
    reply = json.loads(urllib.request.urlopen(req).read())["message"]["content"]
    m = re.findall(r"\[\s*\{.*?\}\s*\]", reply, re.S)
    try:
        out = json.loads(m[-1]) if m else []
    except json.JSONDecodeError:
        out = []
    by = {}
    for o in out:
        if isinstance(o, dict):
            by.setdefault(str(o.get("id", "")).strip(), o)
    for r in rows:
        g, o = golden[r["id"]], by.get(r["id"])
        if o is None:
            unparsed += 1
            o = {}
        for c in COLS:
            val = o.get(c, r[c])
            dirty = r[c] != g[c]
            if dirty and val == g[c]:
                fixed += 1
            elif dirty:
                missed += 1
                SHOW and print(f"MISS  {r['id']} {c:8} messy={r[c]!r:28} out={val!r:28} gold={g[c]!r}")
            elif val != g[c]:
                broken += 1
                SHOW and print(f"BREAK {r['id']} {c:8} messy={r[c]!r:28} out={val!r:28} gold={g[c]!r}")
print(f"{PROMPT} {MODEL} batch={BATCH}: fixed={fixed} missed={missed} broken={broken} unparsed_rows={unparsed} "
      f"net={fixed - broken} in {time.perf_counter() - t0:.0f}s")
