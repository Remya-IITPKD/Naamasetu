# Word-level F1 (the NER measure of the paper)

Micro F1 over words after B- and I- are merged and `O` is left out (`test_type_f1` in `scripts/06_evaluate.py`). Mean of seeds 42, 43 and 44. Paired bootstrap, 2,000 resamples, 95% confidence interval: `*` significantly better, `†` significantly worse, no mark = not significant. No correction for multiple comparisons.

**Summary.** Naamasetu helps when little Naamapadam data is available: with 500 sentences it raises the average from 65.24 to 70.26 (mBERT) and from 70.80 to 74.32 (XLM-R). With all of Naamapadam it does not help on average: mBERT stays at 75.76 and XLM-R falls from 80.11 to 79.50.

| File | Contents |
|---|---|
| `scores.jsonl` | every comparison. `kind`: `full` (all of Naamapadam), `small` (`n` Naamapadam sentences), `ood` (other test sets), `single` (models trained on one corpus; `ns`: `nsv1` = Naamasetu, with the rebuilt files for Assamese and Marathi; `nsp` = Assamese with the scrambled word order of the older file). `a` = comparison model, `b` = model with Naamasetu |
| `one_corpus_heldout.jsonl` | models trained on one corpus, tested on held-out Naamasetu text |
| `full_data_per_seed.csv` | word-level F1 of every seed with all of Naamapadam |

The files also hold exact-match F1 (`span_f1_*`).

## 500 Naamapadam sentences

*Augmented*: trained on Naamasetu first, then on the Naamapadam sentences.

| Language | mBERT, Naamapadam only | mBERT, augmented | Difference | XLM-R, Naamapadam only | XLM-R, augmented | Difference |
|---|---|---|---|---|---|---|
| Malayalam | 77.50 | 80.45 | +2.95* [+1.82, +4.12] | 84.07 | 85.05 | +0.99 [-0.40, +2.34] |
| Assamese | 36.75 | 52.74 | +15.99* [+5.72, +23.16] | 33.86 | 56.85 | +23.00* [+6.12, +36.01] |
| Marathi | 80.84 | 82.13 | +1.29* [+0.39, +2.15] | 84.44 | 86.24 | +1.80* [+0.82, +2.80] |
| Odia | 21.53 | 26.92 | +5.39* [+3.00, +8.09] | 28.21 | 30.64 | +2.43* [+0.28, +4.68] |
| Gujarati | 74.30 | 78.54 | +4.24* [+2.97, +5.53] | 82.41 | 83.04 | +0.62 [-0.54, +1.73] |
| Kannada | 77.12 | 80.91 | +3.79* [+2.45, +5.23] | 83.20 | 84.40 | +1.19* [+0.09, +2.28] |
| Punjabi | 71.28 | 74.18 | +2.90* [+1.76, +4.11] | 77.09 | 78.72 | +1.63* [+0.52, +2.84] |
| Telugu | 78.74 | 83.51 | +4.77* [+3.18, +6.31] | 86.66 | 86.90 | +0.24 [-1.57, +2.45] |
| Tamil | 69.09 | 72.95 | +3.87* [+2.09, +5.69] | 77.28 | 77.04 | -0.24 [-1.76, +1.40] |
| **Average** | 65.24 | 70.26 | +5.02 | 70.80 | 74.32 | +3.52 |

## 1,000 Naamapadam sentences

| Language | mBERT, Naamapadam only | mBERT, augmented | Difference | XLM-R, Naamapadam only | XLM-R, augmented | Difference |
|---|---|---|---|---|---|---|
| Malayalam | 80.26 | 81.45 | +1.19* [+0.20, +2.22] | 85.12 | 85.71 | +0.59 [-0.46, +1.66] |
| Assamese | 43.81 | 46.06 | +2.25 [-3.41, +9.89] | 49.78 | 60.12 | +10.34* [+6.21, +16.31] |
| Marathi | 82.43 | 83.76 | +1.33* [+0.56, +2.15] | 85.76 | 86.88 | +1.12* [+0.33, +1.96] |
| Odia | 23.70 | 25.09 | +1.39 [-0.43, +3.35] | 32.03 | 34.96 | +2.93* [+0.43, +5.45] |
| Gujarati | 77.38 | 79.08 | +1.70* [+0.68, +2.75] | 83.39 | 83.07 | -0.32 [-1.43, +0.78] |
| Kannada | 78.16 | 81.32 | +3.16* [+1.93, +4.52] | 83.51 | 84.66 | +1.16* [+0.02, +2.30] |
| Punjabi | 72.71 | 76.11 | +3.40* [+2.29, +4.52] | 78.61 | 79.18 | +0.57 [-0.30, +1.44] |
| Telugu | 79.97 | 83.34 | +3.38* [+0.97, +6.79] | 86.81 | 86.61 | -0.20 [-1.54, +1.27] |
| Tamil | 69.36 | 74.23 | +4.88* [+3.05, +6.73] | 77.95 | 77.45 | -0.49 [-2.01, +1.03] |
| **Average** | 67.53 | 70.05 | +2.52 | 73.66 | 75.40 | +1.74 |

## All of Naamapadam

*Augmented*: trained on both corpora together. Assamese and Marathi use the rebuilt files (`data/revision/`).

| Language | mBERT, Naamapadam only | mBERT, augmented | Difference | XLM-R, Naamapadam only | XLM-R, augmented | Difference |
|---|---|---|---|---|---|---|
| Malayalam | 85.53 | 84.25 | -1.28† [-2.18, -0.47] | 86.50 | 85.01 | -1.49† [-2.35, -0.66] |
| Assamese | 65.38 | 67.55 | +2.17 [-6.18, +13.98] | 72.84 | 73.17 | +0.33 [-5.99, +4.02] |
| Marathi | 85.29 | 85.76 | +0.47 [-0.05, +1.03] | 87.46 | 85.85 | -1.61† [-2.47, -0.86] |
| Odia | 28.36 | 29.29 | +0.92* [+0.11, +1.68] | 54.60 | 53.66 | -0.94 [-2.18, +0.32] |
| Gujarati | 83.80 | 83.67 | -0.13 [-0.80, +0.50] | 84.38 | 84.06 | -0.32 [-0.92, +0.37] |
| Kannada | 86.29 | 85.47 | -0.82 [-1.68, +0.02] | 86.24 | 85.78 | -0.47 [-1.19, +0.25] |
| Punjabi | 81.41 | 81.82 | +0.41 [-0.19, +1.00] | 81.96 | 81.70 | -0.26 [-0.90, +0.40] |
| Telugu | 88.25 | 86.65 | -1.60† [-2.74, -0.62] | 88.79 | 87.42 | -1.37† [-2.60, -0.29] |
| Tamil | 77.56 | 77.33 | -0.22 [-1.38, +0.91] | 78.23 | 78.83 | +0.60 [-0.46, +1.68] |
| **Average** | 75.76 | 75.76 | 0.00 | 80.11 | 79.50 | -0.61 |

Pooled over all nine test sets (XLM-R, three seeds): 82.33 with Naamapadam only and 81.65 with Naamasetu added, a difference of -0.69† [-1.00, -0.38].

XLM-R with 5,000 and 10,000 sentences is in `scores.jsonl` (average differences +0.48, -0.34).

## Trained on one corpus, tested on held-out Naamasetu text

XLM-R, at most 50,000 training sentences. The test labels come from our own pipeline, which favours our model. Results on other test sets, where other corpora are often better, are in `scores.jsonl` (`kind` = `single`).

| Language | Naamasetu | SampurNER | APTFiNER | CLASSER | WikiAnn | AsNER | MahaNER |
|---|---|---|---|---|---|---|---|
| Malayalam | 59.31 | 45.23† | – | – | 47.31† | – | – |
| Assamese | 45.52 | 20.55† | 22.17† | 18.44† | – | 19.16† | – |
| Marathi | 61.91 | 37.71† | 48.55† | 37.86† | 46.79† | – | 50.15† |
| Odia | 31.32 | 22.30† | – | – | – | – | – |
| Gujarati | 51.82 | 36.70† | – | – | – | – | – |
| Kannada | 61.65 | 44.56† | – | – | – | – | – |
| Punjabi | 63.52 | 53.67† | – | – | – | – | – |
| Telugu | 64.06 | 48.43† | 47.72† | – | 47.84† | – | – |
| Tamil | 56.52 | 41.78† | 43.84† | – | 41.03† | – | – |

`†` significantly lower than Naamasetu.

## Other test sets, no further training

XLM-R with all of Naamapadam, without and with Naamasetu.

| Test set | Language | Naamapadam only | Augmented | Difference |
|---|---|---|---|---|
| sampurner | Malayalam | 70.23 | 65.91 | -4.32† [-4.68, -3.97] |
| wikiann | Malayalam | 69.40 | 69.04 | -0.37 [-1.56, +0.85] |
| aptfiner | Assamese | 46.65 | 48.54 | +1.88* [+0.34, +3.55] |
| asner | Assamese | 56.83 | 60.44 | +3.61* [+2.64, +4.64] |
| classer | Assamese | 46.15 | 47.70 | +1.55* [+1.15, +1.94] |
| sampurner | Assamese | 50.42 | 50.37 | -0.05 [-0.32, +0.20] |
| wikiann | Assamese | 51.44 | 49.60 | -1.84 [-4.10, +0.39] |
| aptfiner | Marathi | 73.77 | 70.29 | -3.48† [-4.79, -2.12] |
| classer | Marathi | 82.14 | 78.41 | -3.73† [-3.87, -3.58] |
| mahaner | Marathi | 74.44 | 72.38 | -2.06† [-3.13, -0.98] |
| mahasocialner | Marathi | 72.19 | 69.64 | -2.55† [-3.20, -1.91] |
| sampurner | Marathi | 70.73 | 66.19 | -4.55† [-4.81, -4.29] |
| wikiann | Marathi | 69.52 | 67.28 | -2.24† [-3.38, -1.15] |
| bahad | Odia | 17.73 | 17.99 | +0.26 [-2.39, +2.51] |
| sampurner | Odia | 22.19 | 20.48 | -1.71† [-1.98, -1.44] |
| wikiann | Odia | 34.83 | 31.49 | -3.35† [-5.93, -0.56] |
| sampurner | Gujarati | 69.43 | 67.16 | -2.27† [-2.54, -2.01] |
| wikiann | Gujarati | 68.89 | 65.22 | -3.67† [-6.65, -0.75] |
| sampurner | Kannada | 69.58 | 66.50 | -3.08† [-3.33, -2.82] |
| wikiann | Kannada | 66.46 | 64.34 | -2.12 [-4.21, +0.08] |
| sampurner | Punjabi | 69.79 | 68.27 | -1.52† [-1.72, -1.31] |
| wikiann | Punjabi | 58.66 | 57.18 | -1.48 [-4.31, +1.33] |
| aptfiner | Telugu | 68.40 | 65.90 | -2.50† [-4.30, -0.86] |
| bahad | Telugu | 65.85 | 59.04 | -6.82† [-11.50, -2.90] |
| sampurner | Telugu | 70.28 | 68.50 | -1.78† [-2.12, -1.46] |
| wikiann | Telugu | 66.06 | 64.38 | -1.68† [-2.87, -0.49] |
| aptfiner | Tamil | 66.60 | 67.93 | +1.32 [-0.11, +2.75] |
| sampurner | Tamil | 68.51 | 68.89 | +0.38* [+0.09, +0.65] |
| wikiann | Tamil | 63.68 | 63.95 | +0.27 [-0.68, +1.22] |
