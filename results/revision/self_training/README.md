# Controls: text, labels or any extra corpus?

XLM-R, word-level F1, all of Naamapadam in every model. Mean of seeds 42, 43 and 44. Paired bootstrap, 2,000 resamples, 95% confidence interval: `*` significantly better, `†` significantly worse, no mark = not significant. No correction for multiple comparisons.

- *Self-trained*: the Naamasetu text with labels from a Naamapadam-trained model instead of projected labels.
- *Continued pretraining*: masked-language-model training on the Naamasetu text, then training on Naamapadam.
- *SampurNER added*: the same number of SampurNER sentences instead of Naamasetu.

| Language | Naamapadam only | Naamasetu added | Self-trained | Naamasetu − self-trained | Continued pretraining | SampurNER added | Naamasetu − SampurNER |
|---|---|---|---|---|---|---|---|
| Malayalam | 86.50 | 85.01 | 85.50 | -0.49 [-1.25, +0.23] | 85.78 | – | – |
| Assamese | 72.84 | 73.17 | 71.83 | +1.34 [-2.56, +5.39] | 73.22 | 75.54 | -2.36 [-6.41, +0.95] |
| Marathi | 87.46 | 85.85 | 86.73 | -0.88† [-1.61, -0.22] | 86.43 | 87.26 | -1.40† [-2.25, -0.62] |
| Odia | 54.60 | 53.66 | 54.52 | -0.86 [-2.18, +0.52] | 53.31 | 55.05 | -1.40† [-2.77, -0.08] |
| Gujarati | 84.38 | 84.06 | 84.41 | -0.35 [-0.92, +0.24] | 84.30 | 84.25 | -0.19 [-0.85, +0.47] |
| Kannada | 86.24 | 85.78 | 87.20 | -1.42† [-2.22, -0.59] | 87.75 | 87.54 | -1.77† [-2.54, -1.03] |
| Punjabi | 81.96 | 81.70 | 81.88 | -0.18 [-0.90, +0.57] | 81.50 | 81.72 | -0.02 [-0.83, +0.76] |
| Telugu | 88.79 | 87.42 | 88.29 | -0.86 [-2.30, +0.48] | 88.23 | – | – |
| Tamil | 78.23 | 78.83 | 78.24 | +0.59 [-0.52, +1.69] | 78.87 | – | – |

– = not run. `word_level_controls.jsonl` has all comparisons, including fine-tuning on AsNER and MahaNER (`xfer_*`) and class-wise F1 (`class`). In `w` and `s`, the pair is (first model, second model) in the order of the name in `k`.
