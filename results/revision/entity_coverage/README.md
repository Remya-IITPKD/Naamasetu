# Entity coverage compared with other automatically built corpora

Share (%) of name mentions in human-annotated test sets that occur as a labelled entity in each corpus. Exact string match after Unicode normalisation, any type. SampurNER and APTFiNER are translated from English. CLASSER projects labels over a parallel corpus.

**What this shows.** The corpora differ in topic as well as in how they were built, so this measures coverage. It does not show that translation distorts names.

## Same number of sentences (mean of three random samples)

| Test set | Language | Sentences | NAAMASETU | SampurNER | APTFiNER | CLASSER |
|---|---|---|---|---|---|---|
| Naamapadam | Assamese | 705 | 0.0 | 0.0 | 0.0 | 0.0 |
| Naamapadam | Gujarati | 43,972 | 44.7 | 21.3 | – | – |
| Naamapadam | Kannada | 48,911 | 42.3 | 24.7 | – | – |
| Naamapadam | Malayalam | 91,743 | 36.9 | 21.6 | – | – |
| Naamapadam | Marathi | 47,791 | 43.1 | 18.8 | 14.1 | 11.0 |
| Naamapadam | Odia | 11,122 | 32.0 | 7.9 | – | – |
| Naamapadam | Punjabi | 81,409 | 59.3 | 35.5 | – | – |
| Naamapadam | Tamil | 58,330 | 38.8 | 16.7 | 12.4 | – |
| Naamapadam | Telugu | 65,477 | 48.1 | 21.4 | 17.0 | – |
| AsNER | Assamese | 705 | 0.8 | 0.9 | 0.0 | 0.5 |
| MahaNER | Marathi | 47,791 | 37.9 | 15.6 | 11.7 | 8.3 |

The Assamese Naamapadam test set has only 24 names, and the Assamese samples have 705 sentences, so Assamese shows no usable difference.

## Same number of entity mentions (Naamapadam test, one sample)

| Language | Mentions | NAAMASETU | SampurNER | APTFiNER | CLASSER |
|---|---|---|---|---|---|
| Gujarati | 114,359 | 44.7 | 23.4 | – | – |
| Kannada | 101,602 | 42.3 | 26.1 | – | – |
| Malayalam | 136,426 | 35.9 | 21.6 | – | – |
| Marathi | 102,617 | 43.1 | 19.4 | 16.0 | 15.9 |
| Odia | 31,727 | 32.0 | 9.4 | – | – |
| Punjabi | 161,774 | 58.4 | 36.8 | – | – |
| Tamil | 63,692 | 32.2 | 14.5 | 12.4 | – |
| Telugu | 69,573 | 40.7 | 20.6 | 17.0 | – |

`entity_coverage.py` computes the first table from JSONL files with `tokens` and `ner_tags`. The other corpora and test sets are not redistributed here; their labels were mapped to PER, LOC and ORG.
