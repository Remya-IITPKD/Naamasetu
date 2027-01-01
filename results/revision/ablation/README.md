# Components and parameters of Algorithm 1

**The reference.** The annotators were given the 900 pairs with automatic pre-annotation, and one person per language manually verified the word links and corrected them. These tables use the pre-annotation from before the verification (verified links: `../alignment_accuracy/verified/`). Reference and aligner implementation: `../alignment_accuracy/` and `scripts/02_project_labels.py`. Algorithm 1 did not build the released corpus.

**Findings.** Phonetic or romanized similarity improves SimAlign-style matching clearly, and using both is not better than using one. The entity bonus lowers projected span F1 with every combination of signals. The phonetic override helps only without a phonetic or romanized signal in the weighted sum. These tables use the initial parameter values, and no parameter was tuned here. With tuned parameters, all three signals together are the best: see `../alignment_accuracy/tuning/`.

## All combinations
900 pairs, nine languages. *Sem* without bonus and override is SimAlign-style matching (mutual argmax plus Itermax) on layer-8 mBERT similarity. Differences are against that row, paired bootstrap, 2,000 resamples. The setting used in the paper is the last row.

| Signals | Bonus | Override | Name P | Name R | Name F1 | All-word F1 | Projected span F1 | Difference | 95% CI |
|---|---|---|---|---|---|---|---|---|---|
| Sem | - | - | 0.669 | 0.629 | 0.648 | 0.536 | 0.498 | – | – |
| Sem | - | yes | 0.724 | 0.698 | 0.711 | 0.558 | 0.545 | +0.047 | [+0.032, +0.063] |
| Sem | yes | - | 0.582 | 0.610 | 0.596 | 0.504 | 0.445 | -0.053 | [-0.071, -0.036] |
| Sem | yes | yes | 0.644 | 0.691 | 0.666 | 0.540 | 0.496 | -0.002 | [-0.023, +0.020] |
| Sem+Pho | - | - | 0.755 | 0.782 | 0.768 | 0.506 | 0.625 | +0.127 | [+0.099, +0.154] |
| Sem+Pho | - | yes | 0.748 | 0.773 | 0.760 | 0.504 | 0.617 | +0.119 | [+0.091, +0.146] |
| Sem+Pho | yes | - | 0.697 | 0.773 | 0.733 | 0.506 | 0.584 | +0.086 | [+0.055, +0.116] |
| Sem+Pho | yes | yes | 0.693 | 0.768 | 0.729 | 0.502 | 0.579 | +0.081 | [+0.050, +0.111] |
| Sem+Rom | - | - | 0.764 | 0.791 | 0.777 | 0.542 | 0.639 | +0.141 | [+0.114, +0.167] |
| Sem+Rom | - | yes | 0.762 | 0.787 | 0.774 | 0.541 | 0.634 | +0.136 | [+0.109, +0.163] |
| Sem+Rom | yes | - | 0.713 | 0.783 | 0.746 | 0.534 | 0.600 | +0.102 | [+0.072, +0.132] |
| Sem+Rom | yes | yes | 0.711 | 0.782 | 0.745 | 0.533 | 0.595 | +0.097 | [+0.067, +0.126] |
| Sem+Pho+Rom | - | - | 0.737 | 0.760 | 0.748 | 0.479 | 0.596 | +0.098 | [+0.068, +0.126] |
| Sem+Pho+Rom | - | yes | 0.732 | 0.754 | 0.742 | 0.477 | 0.588 | +0.090 | [+0.060, +0.119] |
| Sem+Pho+Rom | yes | - | 0.688 | 0.763 | 0.723 | 0.479 | 0.568 | +0.070 | [+0.037, +0.100] |
| Sem+Pho+Rom | yes | yes | 0.685 | 0.760 | 0.721 | 0.476 | 0.564 | +0.066 | [+0.033, +0.096] |

## Effect of the bonus and of the override, other parts fixed

| Signals | Change | Projected span F1 difference | 95% CI |
|---|---|---|---|
| Sem | add bonus (no override) | -0.053 | [-0.071, -0.036] |
| Sem | add override (no bonus) | +0.047 | [+0.032, +0.063] |
| Sem+Pho | add bonus (no override) | -0.041 | [-0.056, -0.026] |
| Sem+Pho | add override (no bonus) | -0.008 | [-0.014, -0.003] |
| Sem+Rom | add bonus (no override) | -0.039 | [-0.054, -0.024] |
| Sem+Rom | add override (no bonus) | -0.005 | [-0.013, +0.001] |
| Sem+Pho+Rom | add bonus (no override) | -0.028 | [-0.042, -0.014] |
| Sem+Pho+Rom | add override (no bonus) | -0.008 | [-0.014, -0.002] |

## One parameter changed at a time


| Setting | name P | name R | name F1 | all-word F1 | projected span F1 | delta span F1 | p |
|---|---|---|---|---|---|---|---|
| paper setting (0.6/0.2/0.2, θ 0.8, τ 0.4, K 2, bonus 0.15) | 0.685 | 0.760 | 0.721 | 0.476 | 0.564 |  |  |
| weights Sem/Pho/Rom 1/0/0 | 0.644 | 0.691 | 0.666 | 0.540 | 0.496 | -0.067 | 0.000 |
| weights Sem/Pho/Rom 0.8/0.1/0.1 | 0.719 | 0.795 | 0.755 | 0.553 | 0.614 | +0.050 | 0.000 |
| weights Sem/Pho/Rom 0.7/0.15/0.15 | 0.707 | 0.781 | 0.742 | 0.517 | 0.588 | +0.025 | 0.000 |
| weights Sem/Pho/Rom 0.5/0.25/0.25 | 0.665 | 0.736 | 0.699 | 0.427 | 0.535 | -0.029 | 0.000 |
| weights Sem/Pho/Rom 0.4/0.3/0.3 | 0.667 | 0.725 | 0.695 | 0.397 | 0.526 | -0.037 | 0.000 |
| weights Sem/Pho/Rom 0.2/0.4/0.4 | 0.676 | 0.662 | 0.669 | 0.360 | 0.478 | -0.086 | 0.000 |
| weights Sem/Pho/Rom 0/0.5/0.5 | 0.708 | 0.631 | 0.667 | 0.352 | 0.473 | -0.091 | 0.000 |
| weights Sem/Pho/Rom 0.6/0.4/0 | 0.665 | 0.742 | 0.702 | 0.451 | 0.544 | -0.020 | 0.006 |
| weights Sem/Pho/Rom 0.6/0/0.4 | 0.678 | 0.747 | 0.711 | 0.470 | 0.553 | -0.011 | 0.123 |
| phonetic override θ = 0.6 | 0.674 | 0.746 | 0.708 | 0.466 | 0.542 | -0.021 | 0.000 |
| phonetic override θ = 0.7 | 0.681 | 0.756 | 0.717 | 0.474 | 0.554 | -0.010 | 0.011 |
| phonetic override θ = 0.9 | 0.685 | 0.760 | 0.720 | 0.477 | 0.564 | +0.001 | 0.787 |
| phonetic override θ = off | 0.688 | 0.763 | 0.723 | 0.479 | 0.568 | +0.004 | 0.101 |
| link cut τ = 0 | 0.685 | 0.760 | 0.721 | 0.476 | 0.564 | +0.000 | 1.000 |
| link cut τ = 0.5 | 0.686 | 0.753 | 0.718 | 0.452 | 0.561 | -0.002 | 0.217 |
| link cut τ = 0.6 | 0.713 | 0.702 | 0.708 | 0.410 | 0.527 | -0.037 | 0.000 |
| link cut τ = 0.7 | 0.766 | 0.627 | 0.690 | 0.360 | 0.501 | -0.063 | 0.000 |
| link cut τ = 0.8 | 0.777 | 0.491 | 0.602 | 0.303 | 0.394 | -0.170 | 0.000 |
| link cut τ = 0.9 | 0.800 | 0.377 | 0.513 | 0.227 | 0.309 | -0.254 | 0.000 |
| Itermax K = 0 | 0.791 | 0.672 | 0.727 | 0.388 | 0.536 | -0.028 | 0.008 |
| Itermax K = 1 | 0.714 | 0.746 | 0.730 | 0.466 | 0.569 | +0.005 | 0.221 |
| Itermax K = 3 | 0.668 | 0.761 | 0.711 | 0.466 | 0.559 | -0.005 | 0.026 |
| no bonus | 0.732 | 0.754 | 0.742 | 0.477 | 0.588 | +0.024 | 0.001 |
| no bonus, no override | 0.737 | 0.760 | 0.748 | 0.479 | 0.596 | +0.032 | 0.000 |
| Sem only, no bonus, no override | 0.669 | 0.629 | 0.648 | 0.536 | 0.498 | -0.066 | 0.000 |

`counts_<lang>.json` hold the counts per sentence pair; `ablation_table.py` rebuilds the first two tables from them.
