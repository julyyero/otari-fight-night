"""Make private benchmark sets with the kit's own generator (same code path as the referee)."""
import random, sys
from pathlib import Path
from fightnight.corrupt import COLUMNS, corrupt, make_golden, write_csv
for seed in map(int, sys.argv[1:]):
    golden = make_golden(50, random.Random(seed))
    messy = corrupt(golden, random.Random(seed + 1), "medium")
    d = Path(f"experiments/sets/{seed}"); d.mkdir(parents=True, exist_ok=True)
    write_csv(d / "golden.csv", golden, COLUMNS); write_csv(d / "messy.csv", messy, COLUMNS)
    print(seed, len(messy), "messy rows")
