#!/usr/bin/env python3
"""Alignment accuracy with parameters tuned on eight languages and tested on the ninth.

    python results/revision/alignment_accuracy/tuning/combined_table.py

Three references: LLM labels only; the manual Telugu pairs only; and the combined reference of the paper,
in which the manual labels replace the LLM labels where they exist. Needs numpy.

counts_llm_<lang>.json.gz / counts_manual_<lang>.json.gz: setting -> pair -> nine counts, (correct, predicted,
reference) for links on all words, links on name words, and projected names. A setting is written
"signals|weights Sem/Pho/Rom|entity bonus|phonetic override"; "paper" is the initial setting.
The Kannada and Gujarati sheets have links only, so name spans there stay those of the LLM reference.
"""
import gzip, json, os, sys
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))
from score_reference import PUNCT, label, project, spans  # noqa: E402

LS = "as gu kn ml mr or pa ta te".split()
MANUAL = ("te", "kn", "gu")
SIGNALS = [("Romanized only", "Rom"), ("Phonetic only", "Pho"), ("Semantic only", "Sem"),
           ("Semantic + romanized", "Sem+Rom"), ("Semantic + phonetic", "Sem+Pho"), ("Ours (full algorithm)", "Sem+Pho+Rom")]
BASE = [("AwesomeAlign", "awesome"), ("SimAlign", "simalign"), ("Released rule", "released")]


def f(t, i):
    return 2 * t[..., i] / np.maximum(t[..., i + 1] + t[..., i + 2], 1)


def load(name):
    return json.load(gzip.open(os.path.join(HERE, name), "rt"))


def jsonl(name):
    return {r["id"]: r for r in map(json.loads, open(os.path.join(HERE, "..", name), encoding="utf-8"))}


def baseline(ref, system):
    out = {}
    for i, r in ref.items():
        ans, n = set(r["annotated_en"]), len(r["tgt_words"])
        names = {w for idx, _ in r["names_en"] for w in idx}
        links = sorted(tuple(x) for x in r["system_links"][system])
        a = {x for x in links if x[0] < len(r["en_words"]) and not PUNCT.match(r["en_words"][x[0]]) and x[0] in ans}
        g = {tuple(x) for x in r["links_possible"]}
        an, gn = {x for x in a if x[0] in names}, {x for x in g if x[0] in names}
        go, pr = spans(label(r["names_tgt"], n)), spans(project(r["names_en"], links, n))
        out[i.split("-")[1]] = [len(a & g), len(a), len(g), len(an & gn), len(an), len(gn), len(go & pr), len(pr), len(go)]
    return out


llm = {L: load(f"counts_llm_{L}.json.gz") for L in LS}
man = {L: load(f"counts_manual_{L}.json.gz") for L in MANUAL}
ref = {L: jsonl(f"reference_{L}.jsonl") for L in LS}
bl_llm = {L: {s: baseline(ref[L], s) for _, s in BASE} for L in LS}
bl_man = {}
for L in MANUAL:
    m = {i: {**ref[L][i], **r} for i, r in jsonl(f"manual_{L}.jsonl").items()}
    bl_man[L] = {s: baseline(m, s) for _, s in BASE}


def merge(a, b, lang):
    return {s: {**a[s], **{p: (v if lang == "te" else v[:6] + a[s][p][6:]) for p, v in b[s].items()}} for s in a}


def table(title, c, b, langs, pick=None):
    arr = lambda d: np.array([d[p] for p in sorted(d, key=int)])
    if pick is None:
        tot = {s: {L: arr(c[L][s]).sum(0) for L in LS} for s in c["as"]}
        pick = {g: {L: max((s for s in tot if s.split("|")[0] == g),
                           key=lambda s: f(sum(tot[s][k] for k in LS if k != L), 6)) for L in LS} for _, g in SIGNALS}
    x = {n: np.concatenate([arr(b[L][s]) for L in langs]) for n, s in BASE}
    x["Initial values"] = np.concatenate([arr(c[L]["paper"]) for L in langs])
    x.update({n: np.concatenate([arr(c[L][pick[g][L]]) for L in langs]) for n, g in SIGNALS})
    n = len(x["SimAlign"])
    print(f"\n### {title} ({n} pairs)\n\n| Aligner | P | R | F1 | Projected names F1 |\n|---|---|---|---|---|")
    for k, v in x.items():
        t = v.sum(0)
        print(f"| {k} | {t[3] / t[4]:.3f} | {t[3] / t[5]:.3f} | {f(t, 3):.3f} | {f(t, 6):.3f} |")
    w = np.random.default_rng(13).multinomial(n, np.ones(n) / n, 2000)
    print("\nDifference of the full algorithm (2,000 paired resamples, 95% CI):\n\n| Against | F1 on name words | Projected names F1 |\n|---|---|---|")
    for k in ("SimAlign", "AwesomeAlign", "Semantic only", "Semantic + romanized", "Semantic + phonetic"):
        c2 = []
        for i in (3, 6):
            a, o = x["Ours (full algorithm)"], x[k]
            d = np.sort(f(w @ a, i) - f(w @ o, i))
            c2.append(f"{f(a.sum(0), i) - f(o.sum(0), i):+.3f} [{d[50]:+.3f}, {d[1949]:+.3f}]")
        print(f"| {k} | {c2[0]} | {c2[1]} |")
    return pick


if __name__ == "__main__":
    table("Combined reference (Table 3 of the paper)", {L: merge(llm[L], man[L], L) if L in MANUAL else llm[L] for L in LS},
          {L: merge(bl_llm[L], bl_man[L], L) if L in MANUAL else bl_llm[L] for L in LS}, LS)
    pick = table("LLM labels only", llm, bl_llm, LS)
    table("Manual labels only, Telugu; parameters chosen on the other eight languages", man, bl_man, ["te"], pick)
