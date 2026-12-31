"""Share of test names that occur as a labelled entity in each corpus, at equal corpus size.

    python entity_coverage.py test.jsonl naamasetu=train1.jsonl.gz sampurner=train2.jsonl ...

Files hold one JSON object per line with "tokens" and "ner_tags" (BIO). Mean of three random samples.
"""
import gzip, json, random, sys, unicodedata


def norm(s):
    return unicodedata.normalize("NFC", s).replace("\u200c", "").replace("\u200d", "")


def entities(tokens, tags):
    out, cur, typ = [], [], None
    for w, t in list(zip(tokens, tags)) + [("", "O")]:
        if t == "O" or t[0] == "B" or t[2:] != typ:
            if cur:
                out.append(norm(" ".join(cur)))
            cur, typ = [], None
        if t != "O":
            cur.append(w)
            typ = t[2:]
    return out


def read(path):
    op = gzip.open if path.endswith(".gz") else open
    with op(path, "rt", encoding="utf-8") as f:
        return [entities(d["tokens"], d["ner_tags"]) for d in map(json.loads, f)]


test = [e for s in read(sys.argv[1]) for e in s]
corpora = {}
for a in sys.argv[2:]:
    name, path = a.split("=", 1)
    corpora[name] = [s for p in path.split(",") for s in read(p)]
k = min(map(len, corpora.values()))
print(f"{len(test)} test names, {k} sentences per corpus")
for name, sents in corpora.items():
    v = []
    for seed in range(3):
        seen = {e for s in random.Random(seed).sample(sents, k) for e in s}
        v.append(100 * sum(e in seen for e in test) / len(test))
    print(f"{name}\t{sum(v) / 3:.1f}")
