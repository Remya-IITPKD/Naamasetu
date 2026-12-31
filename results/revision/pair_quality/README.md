# Sentence-pair quality by similarity threshold

**The names and pair relations used here were annotated by an LLM (Claude Opus 5.5).** The later manual verification covered the word links only. 450 random corpus pairs, 50 per language.

*English names kept*: English names with a counterpart in the Indic sentence. *Label P/R*: exact precision and recall of the projected labels, full pipeline. `cut 0.80` keeps pairs with similarity of at least 0.80.

| Slice | Pairs | Same % | Partly % | Unrelated % | English names kept % | Label P % | Label R % | Corpus size |
|---|---|---|---|---|---|---|---|---|
| bin 0.70-0.75 | 173 | 50.9 | 26.0 | 23.1 | 72.4 | 20.6 | 29.7 | – |
| bin 0.75-0.80 | 142 | 59.9 | 26.8 | 13.4 | 78.5 | 21.5 | 32.4 | – |
| bin 0.80-0.85 | 83 | 73.5 | 20.5 | 6.0 | 87.1 | 32.4 | 44.0 | – |
| bin 0.85-0.90 | 35 | 88.6 | 8.6 | 2.9 | 95.7 | 33.3 | 51.1 | – |
| bin 0.90-1.00 | 17 | 100.0 | 0.0 | 0.0 | 100.0 | 34.5 | 41.7 | – |
| cut 0.70 | 450 | 62.7 | 22.9 | 14.4 | 79.5 | 24.4 | 35.3 | 1,316,118 |
| cut 0.75 | 277 | 70.0 | 20.9 | 9.0 | 84.0 | 26.8 | 38.7 | – |
| cut 0.80 | 135 | 80.7 | 14.8 | 4.4 | 90.6 | 32.8 | 45.4 | 494,686 |
| cut 0.85 | 52 | 92.3 | 5.8 | 1.9 | 97.2 | 33.7 | 47.9 | – |
| cut 0.90 | 17 | 100.0 | 0.0 | 0.0 | 100.0 | 34.5 | 41.7 | 83,327 |
| relation same | 282 | 100.0 | 0.0 | 0.0 | 95.6 | 29.5 | 40.4 | – |
| relation partly | 103 | 0.0 | 100.0 | 0.0 | 60.3 | 20.6 | 29.9 | – |
| relation unrelated | 65 | 0.0 | 0.0 | 100.0 | 37.4 | 8.7 | 16.2 | – |
| lang as | 50 | 40.0 | 42.0 | 18.0 | 67.6 | 21.3 | 35.8 | – |
| lang gu | 50 | 50.0 | 30.0 | 20.0 | 68.1 | 26.8 | 35.3 | – |
| lang kn | 50 | 62.0 | 16.0 | 22.0 | 80.6 | 29.3 | 43.5 | – |
| lang ml | 50 | 62.0 | 30.0 | 8.0 | 78.1 | 40.3 | 47.5 | – |
| lang mr | 50 | 60.0 | 24.0 | 16.0 | 78.2 | 21.7 | 31.6 | – |
| lang or | 50 | 66.0 | 18.0 | 16.0 | 84.3 | 5.2 | 6.5 | – |
| lang pa | 50 | 98.0 | 2.0 | 0.0 | 98.9 | 32.1 | 47.2 | – |
| lang ta | 50 | 52.0 | 22.0 | 26.0 | 62.5 | 11.6 | 26.9 | – |
| lang te | 50 | 74.0 | 22.0 | 4.0 | 92.7 | 34.5 | 41.5 | – |

Pairs at 0.80 or above against pairs below 0.80 (bootstrap over pairs, 95% CI): names kept +15.4 points [+7.9, +22.0], label precision +11.8 points [+4.9, +19.2].

Every released pair has its similarity in the field `cosine_similarity` (`data/parallel/`), so a stricter threshold can be applied without rerunning Stage 1. `pairs.csv` has the counts per pair; `id` refers to `../alignment_accuracy/reference_<lang>.jsonl`.

English tagger alone, against the reference English names (900 pairs): exact precision 0.459, recall 0.547.
