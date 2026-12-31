# Tuned aligner (Table 3 of the paper) and combined reference

For every combination of signals, the weights, the entity bonus and the phonetic override are chosen by projected-name F1 on eight languages and tested on the ninth. The chosen setting of the full algorithm is 0.85 semantic, with 0.05 and 0.10 for the other two signals, no bonus and no override.

**Reference.** Table 3 of the paper uses the labels of an LLM (Claude Opus 5.5) for all 900 pairs. In the combined reference, manual labels replace them for 124 pairs: all 100 Telugu pairs, parts of 16 Kannada pairs and parts of 8 Gujarati pairs (2,094 English words, one annotator per language). The links of the LLM labels were later verified manually (`../verified/`); the tables here use them as they were before verification. The manual Telugu pairs alone give the same ranking of our aligner above SimAlign and AwesomeAlign.

**Agreement of the two sets of labels on Telugu:** links F1 0.836, English names F1 0.768, Telugu names F1 0.810, pair relation Cohen's kappa 0.688.

The released corpus was built with the *released rule*, not with the full algorithm.

`combined_table.py` prints the tables below from the files in this folder and in `../`.

## Combined reference (900 pairs)

| Aligner | P | R | F1 | Projected names F1 |
|---|---|---|---|---|
| AwesomeAlign | 0.776 | 0.498 | 0.607 | 0.411 |
| SimAlign | 0.571 | 0.685 | 0.623 | 0.478 |
| Released rule | 0.613 | 0.654 | 0.633 | 0.477 |
| Initial values | 0.688 | 0.757 | 0.721 | 0.564 |
| Romanized only | 0.728 | 0.580 | 0.646 | 0.456 |
| Phonetic only | 0.739 | 0.601 | 0.663 | 0.471 |
| Semantic only | 0.725 | 0.698 | 0.711 | 0.548 |
| Semantic + romanized | 0.774 | 0.799 | 0.786 | 0.649 |
| Semantic + phonetic | 0.773 | 0.796 | 0.784 | 0.652 |
| Ours (full algorithm) | 0.777 | 0.802 | 0.789 | 0.666 |

Difference of the full algorithm (2,000 paired resamples, 95% CI):

| Against | F1 on name words | Projected names F1 |
|---|---|---|
| SimAlign | +0.167 [+0.141, +0.191] | +0.188 [+0.157, +0.218] |
| AwesomeAlign | +0.183 [+0.159, +0.206] | +0.255 [+0.226, +0.285] |
| Semantic only | +0.078 [+0.061, +0.096] | +0.119 [+0.095, +0.141] |
| Semantic + romanized | +0.003 [-0.005, +0.011] | +0.017 [+0.005, +0.030] |
| Semantic + phonetic | +0.005 [-0.003, +0.013] | +0.014 [+0.002, +0.026] |

## LLM labels only (Table 3 of the paper) (900 pairs)

| Aligner | P | R | F1 | Projected names F1 |
|---|---|---|---|---|
| AwesomeAlign | 0.778 | 0.498 | 0.607 | 0.410 |
| SimAlign | 0.569 | 0.684 | 0.622 | 0.471 |
| Released rule | 0.612 | 0.654 | 0.632 | 0.475 |
| Initial values | 0.685 | 0.760 | 0.721 | 0.564 |
| Romanized only | 0.727 | 0.580 | 0.645 | 0.446 |
| Phonetic only | 0.743 | 0.601 | 0.664 | 0.458 |
| Semantic only | 0.724 | 0.698 | 0.711 | 0.545 |
| Semantic + romanized | 0.772 | 0.804 | 0.788 | 0.651 |
| Semantic + phonetic | 0.775 | 0.801 | 0.788 | 0.652 |
| Ours (full algorithm) | 0.779 | 0.805 | 0.792 | 0.667 |

Difference of the full algorithm (2,000 paired resamples, 95% CI):

| Against | F1 on name words | Projected names F1 |
|---|---|---|
| SimAlign | +0.170 [+0.145, +0.194] | +0.196 [+0.165, +0.225] |
| AwesomeAlign | +0.185 [+0.161, +0.209] | +0.257 [+0.226, +0.286] |
| Semantic only | +0.081 [+0.064, +0.099] | +0.121 [+0.097, +0.144] |
| Semantic + romanized | +0.004 [-0.004, +0.013] | +0.016 [+0.004, +0.028] |
| Semantic + phonetic | +0.004 [-0.004, +0.012] | +0.015 [+0.003, +0.026] |

## Manual labels only, Telugu; parameters chosen on the other eight languages (100 pairs)

| Aligner | P | R | F1 | Projected names F1 |
|---|---|---|---|---|
| AwesomeAlign | 0.790 | 0.521 | 0.628 | 0.408 |
| SimAlign | 0.616 | 0.768 | 0.684 | 0.572 |
| Released rule | 0.684 | 0.704 | 0.694 | 0.557 |
| Initial values | 0.756 | 0.778 | 0.767 | 0.631 |
| Romanized only | 0.876 | 0.633 | 0.735 | 0.584 |
| Phonetic only | 0.866 | 0.646 | 0.740 | 0.587 |
| Semantic only | 0.788 | 0.778 | 0.783 | 0.668 |
| Semantic + romanized | 0.860 | 0.849 | 0.854 | 0.760 |
| Semantic + phonetic | 0.829 | 0.826 | 0.828 | 0.751 |
| Ours (full algorithm) | 0.852 | 0.849 | 0.850 | 0.766 |

Difference of the full algorithm (2,000 paired resamples, 95% CI):

| Against | F1 on name words | Projected names F1 |
|---|---|---|
| SimAlign | +0.166 [+0.103, +0.229] | +0.194 [+0.106, +0.288] |
| AwesomeAlign | +0.222 [+0.166, +0.284] | +0.358 [+0.272, +0.444] |
| Semantic only | +0.067 [+0.031, +0.108] | +0.098 [+0.041, +0.157] |
| Semantic + romanized | -0.004 [-0.026, +0.021] | +0.006 [-0.037, +0.053] |
| Semantic + phonetic | +0.023 [+0.003, +0.048] | +0.015 [-0.020, +0.050] |

## Entity bonus (LLM labels only)

| Setting | Bonus λ | F1 on name words | Projected names F1 |
|---|---|---|---|
| weights tuned | 0 | 0.792 | 0.667 |
| weights tuned | 0.05 | 0.769 | 0.640 |
| weights tuned | 0.15 | 0.757 | 0.623 |
| initial weights 0.6/0.2/0.2, override 0.8 | 0 | 0.742 | 0.588 |
| initial weights 0.6/0.2/0.2, override 0.8 | 0.05 | 0.725 | 0.568 |
| initial weights 0.6/0.2/0.2, override 0.8 | 0.15 | 0.721 | 0.564 |
