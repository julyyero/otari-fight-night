"""Prompt lab: send one batch of messy rows to a local Ollama model the way the referee does,
print the raw reply and a per-cell diff against the golden rows. Not part of the scored fight."""

import csv
import json
import sys
import urllib.request

PROMPT, MODEL, BATCH, START = sys.argv[1], sys.argv[2], int(sys.argv[3]), int(sys.argv[4]) if len(sys.argv) > 4 else 0

sample = list(csv.DictReader(open("data/sample.csv")))
cols = list(sample[0].keys())
sample_text = "\n".join([",".join(cols)] + [",".join(r[c] for c in cols) for r in sample])
system = open(PROMPT).read().replace("{sample}", sample_text).strip()
messy = list(csv.DictReader(open("data/messy.csv")))
golden = {r["id"]: r for r in csv.DictReader(open("data/golden.csv"))}
rows = messy[START:START + BATCH]
user = ("Rows:\n" + json.dumps(rows, ensure_ascii=False) + "\n\nReturn the corrected rows as a JSON array of objects "
        'with the same keys and every value as a string. A junk row or a duplicate that should be removed gets "drop": true.')
body = {"model": MODEL, "messages": [{"role": "system", "content": system}, {"role": "user", "content": user}],
        "stream": False, "options": {"temperature": 0.1, "num_predict": 120 * len(rows) + 200}}
req = urllib.request.Request("http://localhost:11434/api/chat", json.dumps(body).encode(), {"Content-Type": "application/json"})
reply = json.loads(urllib.request.urlopen(req).read())["message"]["content"]
print(reply)
print("-" * 60)
try:
    start = reply.rfind("[{") if "[{" in reply else reply.find("[")
    out = json.loads(reply[start:reply.rfind("]") + 1])
except Exception as e:
    print("UNPARSEABLE", e)
    sys.exit()
by = {r.get("id", ""): r for r in out}
for r in rows:
    g, o = golden.get(r["id"]), by.get(r["id"])
    if not g or not o:
        continue
    for c in ["date", "vendor", "amount", "category", "note"]:
        if o.get(c) != g[c]:
            print(f"{r['id']} {c:8} messy={r[c]!r:28} out={o.get(c)!r:28} gold={g[c]!r}")
