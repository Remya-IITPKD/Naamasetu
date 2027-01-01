# Manually verified alignment links

Table 3 of the paper uses these links. The annotators were given the 900 pairs with automatic pre-annotation, and one person per language manually verified the word links and corrected them. The verified reference has 9,865 links, 8,825 sure and 1,040 unsure (9,835 before: 8,820 and 1,015). The verification changed the links of 29 of the 17,050 English words (Assamese 4, Gujarati 3, Kannada 5, Malayalam 5, Marathi 3, Odia 2, Punjabi 4, Tamil 1, Telugu 2): 32 links were added and 2 removed. For 13 more words only the sure/unsure mark changed. The labels made from scratch are `../manual_te.jsonl`, `../manual_kn.jsonl` and `../manual_gu.jsonl`.

- `verified_<lang>.jsonl`: links. The words are in `../reference_<lang>.jsonl` under the same `id`. The names are those of the pre-annotation, so *Projected names F1* (*projected entity F1* in the paper) is the same as before verification.
- `counts_verified_<lang>.json.gz`: counts per setting, in the format described in `../tuning/combined_table.py`.
- `table.py`: prints the two main tables below.
- `other_measures.py`: prints F1 on all words and the alignment error rate.

### Verified links (900 pairs)

| Aligner | P | R | F1 | Projected names F1 |
|---|---|---|---|---|
| AwesomeAlign | 0.778 | 0.496 | 0.606 | 0.410 |
| SimAlign | 0.570 | 0.682 | 0.621 | 0.471 |
| Released rule | 0.612 | 0.652 | 0.631 | 0.475 |
| Initial values | 0.685 | 0.757 | 0.719 | 0.564 |
| Romanized only | 0.727 | 0.578 | 0.644 | 0.446 |
| Phonetic only | 0.743 | 0.599 | 0.664 | 0.458 |
| Semantic only | 0.724 | 0.695 | 0.709 | 0.545 |
| Semantic + romanized | 0.772 | 0.801 | 0.786 | 0.651 |
| Semantic + phonetic | 0.775 | 0.798 | 0.786 | 0.652 |
| Ours (full algorithm) | 0.779 | 0.802 | 0.790 | 0.667 |

Difference of the full algorithm (2,000 paired resamples, 95% CI):

| Against | F1 on name words | Projected names F1 |
|---|---|---|
| SimAlign | +0.169 [+0.144, +0.193] | +0.196 [+0.165, +0.225] |
| AwesomeAlign | +0.185 [+0.161, +0.209] | +0.257 [+0.226, +0.286] |
| Semantic only | +0.081 [+0.064, +0.099] | +0.121 [+0.097, +0.144] |
| Semantic + romanized | +0.004 [-0.004, +0.013] | +0.016 [+0.004, +0.028] |
| Semantic + phonetic | +0.004 [-0.004, +0.012] | +0.015 [+0.003, +0.026] |

### Other measures in the paper

| Aligner | F1 on all words | Error rate on name words |
|---|---|---|
| AwesomeAlign | 0.542 | 0.381 |
| SimAlign | 0.496 | 0.375 |
| Initial values | 0.476 | 0.272 |
| Ours (full algorithm) | 0.577 | – |

Recall of name-word links by form (definition in `../README.md`; 903 transliterated, 763 partly similar and 553 native links):

| Aligner | Transliterated | Native |
|---|---|---|
| SimAlign | 0.749 | 0.580 |
| Released rule | 0.733 | 0.524 |
| Initial values, semantic only | 0.684 | 0.490 |
| Initial values, all three signals | 0.896 | 0.407 |

Adding both signals to semantic similarity changes recall by +0.212 [+0.177, +0.248] for transliterated and by -0.083 [-0.130, -0.031] for native names (1,000 paired resamples, 95% CI).
