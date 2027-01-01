# Component ablation of Algorithm 1: signals, entity bonus, phonetic override (pre-annotated reference, before manual verification)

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
