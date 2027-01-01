#!/usr/bin/env python3
"""F1 on all words and alignment error rate on name words, on the manually verified links.

    python results/revision/alignment_accuracy/verified/other_measures.py        (needs numpy)
"""
import contextlib, io, json, os

import table as t

ct = t.ct


def total(get):
    return sum(ct.np.array(list(get(L).values())).sum(0) for L in ct.LS)


def error_rate(system):
    hit = sure_hit = n_links = n_sure = 0
    for L in ct.LS:
        for v in map(json.loads, open(os.path.join(t.HERE, f"verified_{L}.jsonl"), encoding="utf-8")):
            r = {**ct.ref[L][v["id"]], **v}
            names = {w for idx, _ in r["names_en"] for w in idx} & set(r["annotated_en"])
            a = {tuple(x) for x in r["system_links"][system] if x[0] in names and not ct.PUNCT.match(r["en_words"][x[0]])}
            p = {tuple(x) for x in r["links_possible"] if x[0] in names}
            s = {tuple(x) for x in r["links_sure"] if x[0] in names}
            hit, sure_hit, n_links, n_sure = hit + len(a & p), sure_hit + len(a & s), n_links + len(a), n_sure + len(s)
    return 1 - (hit + sure_hit) / (n_links + n_sure)


if __name__ == "__main__":
    with contextlib.redirect_stdout(io.StringIO()):
        pick = ct.table("", t.counts, t.base, ct.LS)
    rows = [("AwesomeAlign", total(lambda L: t.base[L]["awesome"]), "awesome"),
            ("SimAlign", total(lambda L: t.base[L]["simalign"]), "simalign"),
            ("Initial values", total(lambda L: t.counts[L]["paper"]), "alg1_sem_pho_rom"),
            ("Ours (full algorithm)", total(lambda L: t.counts[L][pick["Sem+Pho+Rom"][L]]), None)]
    print("| Aligner | F1 on all words | Error rate on name words |\n|---|---|---|")
    for name, c, system in rows:
        print(f"| {name} | {ct.f(c, 0):.3f} | {format(error_rate(system), '.3f') if system else '–'} |")
