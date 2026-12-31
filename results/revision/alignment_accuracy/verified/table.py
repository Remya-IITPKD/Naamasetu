#!/usr/bin/env python3
"""Table 3 measures on the manually verified links: python results/revision/alignment_accuracy/verified/table.py (needs numpy)."""
import gzip, json, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "tuning"))
import combined_table as ct  # noqa: E402

counts, base = {}, {}
for L in ct.LS:
    counts[L] = json.load(gzip.open(os.path.join(HERE, f"counts_verified_{L}.json.gz"), "rt"))
    rows = map(json.loads, open(os.path.join(HERE, f"verified_{L}.jsonl"), encoding="utf-8"))
    ref = {r["id"]: {**ct.ref[L][r["id"]], **r} for r in rows}
    base[L] = {s: ct.baseline(ref, s) for _, s in ct.BASE}

if __name__ == "__main__":
    ct.table("Verified links", counts, base, ct.LS)
