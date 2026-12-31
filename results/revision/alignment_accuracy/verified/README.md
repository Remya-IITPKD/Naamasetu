# Manually verified alignment links

The 900 pairs were pre-annotated by an LLM (Claude Opus 5.5), and the links were then verified manually, one person per language. The verification changed the links of 29 of the 17,050 English words (Assamese 4, Gujarati 3, Kannada 5, Malayalam 5, Marathi 3, Odia 2, Punjabi 4, Tamil 1, Telugu 2) and some Sure/Unsure marks. Because the checkers started from the LLM labels, this is not an independent manual annotation. The labels made from scratch are `../manual_te.jsonl`, `../manual_kn.jsonl` and `../manual_gu.jsonl`. Table 3 of the paper uses the LLM labels from before verification.

- `verified_<lang>.jsonl`: links. The words are in `../reference_<lang>.jsonl` under the same `id`. The sheets had no names, so the names are those of the LLM reference and *Projected names F1* does not reflect the verification.
- `counts_verified_<lang>.json.gz`: counts per setting, in the format described in `../tuning/combined_table.py`.
- `table.py`: prints the tables below.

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
