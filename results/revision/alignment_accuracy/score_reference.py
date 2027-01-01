#!/usr/bin/env python3
"""Score aligners and projected labels against the reference files in this folder.

    python results/revision/alignment_accuracy/score_reference.py

Prints name-word P/R/F1/AER, all-word F1, projected span F1 (reference English names carried through
the links) and the quality of the full pipeline (spaCy tags + released links). Standard library only.
"""
import glob, json, os, re

HERE = os.path.dirname(os.path.abspath(__file__))
PUNCT = re.compile(r"^\W+$")


def spans(labels):
    out, i = set(), 0
    while i < len(labels):
        if labels[i] is None:
            i += 1
            continue
        j = i
        while j + 1 < len(labels) and labels[j + 1] == labels[i]:
            j += 1
        out.add((i, j, labels[i]))
        i = j + 1
    return out


def label(names, n):
    out = [None] * n
    for idx, t in names:
        for i in idx:
            if i < n:
                out[i] = t
    return out


def project(names, links, n):
    out = [None] * n
    for idx, t in names:
        for e, j in links:
            if e in idx and j < n and out[j] is None:
                out[j] = t
    return out


def spacy_names(tags):
    out, cur = [], None
    for i, t in enumerate(tags):
        if t[0] == "B" or (t[0] == "I" and (cur is None or cur[1] != t[2:])):
            cur = ([i], t[2:])
            out.append(cur)
        elif t[0] == "I":
            cur[0].append(i)
        else:
            cur = None
    return out


def f1(p, r):
    return 2 * p * r / (p + r) if p + r else 0.0


def main():
    rows = [json.loads(l) for f in sorted(glob.glob(os.path.join(HERE, "reference_*.jsonl"))) for l in open(f, encoding="utf-8")]
    print(f"{len(rows)} sentence pairs. Pre-annotation only. With the manual labels: tuning/combined_table.py.\n")
    print("| Aligner | Name P | R | F1 | AER | All-word F1 | Projected span F1 |\n|---|---|---|---|---|---|---|")
    for s in rows[0]["system_links"]:
        c, sp = {"names": [0] * 5, "all": [0] * 5}, [0, 0, 0]
        for r in rows:
            ans, names = set(r["annotated_en"]), {i for idx, _ in r["names_en"] for i in idx}
            A = {tuple(x) for x in r["system_links"][s] if x[0] < len(r["en_words"]) and not PUNCT.match(r["en_words"][x[0]]) and x[0] in ans}
            G, S = {tuple(x) for x in r["links_possible"]}, {tuple(x) for x in r["links_sure"]}
            for k, ok in (("all", lambda x: True), ("names", lambda x: x[0] in names)):
                a, g, u = ({x for x in z if ok(x)} for z in (A, G, S))
                for i, v in enumerate((len(a & g), len(a & u), len(a), len(u), len(g))):
                    c[k][i] += v
            n = len(r["tgt_words"])
            gold, pred = spans(label(r["names_tgt"], n)), spans(project(r["names_en"], r["system_links"][s], n))
            for i, v in enumerate((len(gold & pred), len(pred), len(gold))):
                sp[i] += v
        tp, ts, np_, ns, ng = c["names"]
        p, q = tp / np_, tp / ng
        fa = f1(c["all"][0] / c["all"][2], c["all"][0] / c["all"][4])
        print(f"| {s} | {p:.3f} | {q:.3f} | {f1(p, q):.3f} | {1 - (tp + ts) / (np_ + ns):.3f} | {fa:.3f} | {2 * sp[0] / (sp[1] + sp[2]):.3f} |")

    print("\nFull pipeline (spaCy tags + released links), exact span and type:")
    for name, ok in (("all pairs", lambda r: True), ("random pairs", lambda r: r["sample"] == "random")):
        t = [0, 0, 0]
        for r in filter(ok, rows):
            n = len(r["tgt_words"])
            gold, pred = spans(label(r["names_tgt"], n)), spans(project(spacy_names(r["en_tags_spacy"]), r["system_links"]["released"], n))
            for i, v in enumerate((len(gold & pred), len(pred), len(gold))):
                t[i] += v
        p, q = t[0] / t[1], t[0] / t[2]
        print(f"  {name}: P {p:.3f}  R {q:.3f}  F1 {f1(p, q):.3f}")


if __name__ == "__main__":
    main()
