# Controlled comparison with three seeds, exact-match F1

The paper uses word-level F1; see [`../word_level/`](../word_level/README.md). This page gives the same runs in exact-match F1.

Exact-match span F1 unless stated. Mean of seeds 42, 43 and 44. Paired bootstrap, 2,000 resamples: `*` significantly better, `†` significantly worse, no mark = not significant. No correction for multiple comparisons.

Same trainer for every model, batch size 16, learning rate from {5e-6, 1e-5, 3e-5, 5e-5} chosen on the Naamapadam development set with seed 42.

These results replace the comparison with the cited Naamapadam baseline, which mixed span-level and word-level F1.

| File | Contents |
|---|---|
| `per_seed_scores.csv` | every seed, model and test set: span P/R/F1, word-level type F1, class-wise span F1, learning rate, development F1 |
| `error_types_per_seed.csv` | counts of correct, boundary, type and missed entities for XLM-R |

`*_rebuilt_asmr` uses the rebuilt Assamese and Marathi files (`data/revision/`) and gives the "both" results for these two languages. Rows with seeds 45 and 46 exist for Assamese XLM-R only and are not used in the tables. The `classer` rows use that corpus's development set, because it has no test split.

## Main comparison

Marks compare "both" with "Naamapadam only" for the same model.

| Language | mBERT, Naamapadam only | mBERT, both | XLM-R, Naamapadam only | XLM-R, both |
|---|---|---|---|---|
| Malayalam | 79.00 ± 0.31 | 78.03 ± 0.48† | 80.73 ± 0.41 | 78.55 ± 0.45† |
| Assamese | 42.19 ± 2.74 | 48.08 ± 3.71* | 47.34 ± 3.50 | 44.29 ± 3.68 |
| Marathi | 78.80 ± 0.33 | 79.25 ± 0.38 | 80.89 ± 0.49 | 78.85 ± 0.84† |
| Odia | 25.44 ± 0.31 | 26.82 ± 0.46* | 39.25 ± 0.24 | 39.50 ± 0.53 |
| Gujarati | 78.39 ± 1.13 | 78.12 ± 0.73 | 79.14 ± 0.21 | 78.75 ± 0.11 |
| Kannada | 79.50 ± 0.38 | 78.32 ± 0.45† | 78.81 ± 0.71 | 78.41 ± 0.83 |
| Punjabi | 69.62 ± 0.07 | 70.35 ± 0.80 | 69.79 ± 0.04 | 69.46 ± 0.50 |
| Telugu | 80.69 ± 0.53 | 78.57 ± 0.51† | 82.36 ± 0.16 | 79.73 ± 0.70† |
| Tamil | 69.14 ± 0.47 | 68.66 ± 0.57 | 69.99 ± 0.76 | 70.72 ± 0.41 |
| Average | 66.98 | 67.35 | 69.81 | 68.70 |

## Differences with confidence intervals

Difference = both minus Naamapadam only. The p values are one-sided (improvement).

| Language | mBERT | XLM-R |
|---|---|---|
| Assamese | +5.89* [+0.72,+10.51] p=0.013 | -3.04 [-11.59,+3.61] p=0.811 |
| Gujarati | -0.27 [-1.10,+0.62] p=0.732 | -0.39 [-1.16,+0.44] p=0.828 |
| Kannada | -1.18† [-2.24,-0.05] p=0.982 | -0.39 [-1.26,+0.47] p=0.814 |
| Malayalam | -0.97† [-2.02,-0.01] p=0.977 | -2.18† [-3.28,-1.11] p=1.000 |
| Marathi | +0.44 [-0.20,+1.06] p=0.077 | -2.04† [-3.11,-1.07] p=1.000 |
| Odia | +1.37* [+0.08,+2.59] p=0.020 | +0.26 [-1.29,+1.83] p=0.374 |
| Punjabi | +0.72 [-0.17,+1.57] p=0.059 | -0.33 [-1.28,+0.58] p=0.737 |
| Tamil | -0.49 [-1.94,+0.94] p=0.754 | +0.73 [-0.81,+2.19] p=0.181 |
| Telugu | -2.13† [-3.61,-0.70] p=0.999 | -2.63† [-4.38,-1.05] p=1.000 |

## Word-level type F1 (appendix)

| Language | mBERT, Naamapadam only | mBERT, both | XLM-R, Naamapadam only | XLM-R, both |
|---|---|---|---|---|
| Malayalam | 85.53 ± 0.11 | 84.25 ± 0.41 | 86.50 ± 0.38 | 85.01 ± 0.12 |
| Assamese | 65.38 ± 4.00 | 67.55 ± 3.84 | 72.84 ± 1.26 | 73.17 ± 1.11 |
| Marathi | 85.29 ± 0.39 | 85.76 ± 0.41 | 87.46 ± 0.28 | 85.85 ± 0.60 |
| Odia | 28.36 ± 0.45 | 29.29 ± 0.92 | 54.60 ± 0.76 | 53.66 ± 0.25 |
| Gujarati | 83.80 ± 1.05 | 83.67 ± 0.33 | 84.38 ± 0.32 | 84.06 ± 0.07 |
| Kannada | 86.29 ± 0.18 | 85.47 ± 0.34 | 86.24 ± 0.68 | 85.78 ± 0.77 |
| Punjabi | 81.41 ± 0.17 | 81.82 ± 0.44 | 81.96 ± 0.69 | 81.70 ± 0.32 |
| Telugu | 88.25 ± 0.32 | 86.65 ± 0.21 | 88.79 ± 0.21 | 87.42 ± 0.32 |
| Tamil | 77.56 ± 0.50 | 77.33 ± 0.63 | 78.23 ± 0.38 | 78.83 ± 0.07 |
| Average | 75.76 | 75.76 | 80.11 | 79.50 |

## Micro, macro and class-wise span F1

Averages here are means of the rounded language scores, so they can differ from T1 by 0.01.

| Language | System | Micro F1 | Macro F1 | PER | LOC | ORG |
|---|---|---|---|---|---|---|
| Assamese | mBERT, Naamapadam only | 42.19±2.74 | 40.62±2.77 | 37.12 | 38.00 | 46.72 |
| Assamese | mBERT, both | 48.08±3.71 | 45.51±6.43 | 39.15 | 41.90 | 55.49 |
| Assamese | XLM-R, Naamapadam only | 47.34±3.50 | 50.63±2.67 | 72.02 | 41.21 | 38.66 |
| Assamese | XLM-R, both | 44.29±3.68 | 45.87±3.67 | 56.67 | 38.33 | 42.62 |
| Gujarati | mBERT, Naamapadam only | 78.39±1.13 | 76.83±1.23 | 86.81 | 78.72 | 64.96 |
| Gujarati | mBERT, both | 78.12±0.73 | 76.41±0.76 | 86.67 | 79.41 | 63.14 |
| Gujarati | XLM-R, Naamapadam only | 79.14±0.21 | 77.41±0.22 | 88.15 | 79.62 | 64.47 |
| Gujarati | XLM-R, both | 78.75±0.11 | 77.15±0.17 | 86.96 | 79.56 | 64.94 |
| Kannada | mBERT, Naamapadam only | 79.50±0.38 | 77.73±0.35 | 85.97 | 77.76 | 69.45 |
| Kannada | mBERT, both | 78.32±0.45 | 76.48±0.43 | 84.72 | 76.68 | 68.04 |
| Kannada | XLM-R, Naamapadam only | 78.81±0.71 | 76.89±0.70 | 85.86 | 75.52 | 69.31 |
| Kannada | XLM-R, both | 78.41±0.83 | 76.62±0.83 | 84.57 | 75.86 | 69.44 |
| Malayalam | mBERT, Naamapadam only | 79.00±0.31 | 75.69±0.25 | 85.16 | 81.63 | 60.28 |
| Malayalam | mBERT, both | 78.03±0.48 | 74.62±0.49 | 84.39 | 80.67 | 58.81 |
| Malayalam | XLM-R, Naamapadam only | 80.73±0.41 | 77.27±0.52 | 86.82 | 83.41 | 61.60 |
| Malayalam | XLM-R, both | 78.55±0.45 | 75.24±0.40 | 84.89 | 80.81 | 60.03 |
| Marathi | mBERT, Naamapadam only | 78.80±0.33 | 76.55±0.35 | 86.13 | 81.17 | 62.36 |
| Marathi | mBERT, both | 79.25±0.38 | 77.09±0.44 | 86.71 | 81.58 | 62.97 |
| Marathi | XLM-R, Naamapadam only | 80.89±0.49 | 78.78±0.47 | 87.92 | 83.34 | 65.10 |
| Marathi | XLM-R, both | 78.85±0.84 | 76.79±0.97 | 86.40 | 79.79 | 64.20 |
| Odia | mBERT, Naamapadam only | 25.44±0.31 | 24.94±0.19 | 20.96 | 41.13 | 12.72 |
| Odia | mBERT, both | 26.82±0.46 | 25.63±0.09 | 22.15 | 42.96 | 11.79 |
| Odia | XLM-R, Naamapadam only | 39.25±0.24 | 38.56±0.35 | 37.40 | 53.17 | 25.11 |
| Odia | XLM-R, both | 39.50±0.53 | 38.67±0.39 | 38.08 | 52.82 | 25.10 |
| Punjabi | mBERT, Naamapadam only | 69.62±0.07 | 68.22±0.06 | 76.56 | 75.44 | 52.67 |
| Punjabi | mBERT, both | 70.35±0.80 | 69.02±0.84 | 76.36 | 75.51 | 55.19 |
| Punjabi | XLM-R, Naamapadam only | 69.79±0.04 | 68.34±0.09 | 77.60 | 73.81 | 53.62 |
| Punjabi | XLM-R, both | 69.46±0.50 | 67.93±0.48 | 76.66 | 75.31 | 51.81 |
| Tamil | mBERT, Naamapadam only | 69.14±0.47 | 67.27±0.34 | 78.39 | 71.99 | 51.42 |
| Tamil | mBERT, both | 68.66±0.57 | 66.93±0.63 | 77.68 | 70.87 | 52.26 |
| Tamil | XLM-R, Naamapadam only | 69.99±0.76 | 68.37±0.70 | 79.65 | 71.99 | 53.46 |
| Tamil | XLM-R, both | 70.72±0.41 | 68.74±0.29 | 81.24 | 71.14 | 53.84 |
| Telugu | mBERT, Naamapadam only | 80.69±0.53 | 78.71±0.55 | 84.99 | 81.58 | 69.56 |
| Telugu | mBERT, both | 78.57±0.51 | 76.49±0.45 | 82.91 | 79.78 | 66.80 |
| Telugu | XLM-R, Naamapadam only | 82.36±0.16 | 80.30±0.34 | 86.88 | 83.00 | 71.02 |
| Telugu | XLM-R, both | 79.73±0.70 | 77.53±0.61 | 84.25 | 81.08 | 67.25 |
| **Average** | mBERT, Naamapadam only | 66.97 | 65.17 | 71.34 | 69.71 | 54.46 |
| **Average** | mBERT, both | 67.36 | 65.35 | 71.19 | 69.93 | 54.94 |
| **Average** | XLM-R, Naamapadam only | 69.81 | 68.51 | 78.03 | 71.67 | 55.82 |
| **Average** | XLM-R, both | 68.70 | 67.17 | 75.52 | 70.52 | 55.47 |

## Seen and unseen names, all nine languages

XLM-R, two-sided p.

| Measure | names | Naamapadam only | + NAAMASETU | delta | p |
|---|---|---|---|---|---|
| Pooled span F1 | 11,196 | 74.68 | 73.71 | -0.98 | 0.000 |
| Recall, seen in training | 8,504 | 79.40 | 78.56 | -0.84 | 0.000 |
| Recall, never seen | 2,692 | 55.75 | 53.81 | -1.93 | 0.000 |

## Few gold sentences

"NAAMASETU first": train on NAAMASETU, then on the N gold sentences. Fixed learning rate 3e-5.

| Language | N | Naamapadam only | NAAMASETU first | Difference (95% CI) |
|---|---|---|---|---|
| Assamese | 1,000 | 25.37 | 33.70 | +8.33* [+0.11,+14.14] |
| Assamese | 5,000 | 41.32 | 49.56 | +8.24* [+1.35,+15.40] |
| Assamese | 10,000 | 46.05 | 41.07 | -4.98† [-9.37,-0.05] |
| Gujarati | 1,000 | 76.61 | 76.47 | -0.14 [-1.38,+1.13] |
| Gujarati | 5,000 | 78.14 | 77.82 | -0.31 [-1.30,+0.71] |
| Gujarati | 10,000 | 78.78 | 80.05 | +1.27* [+0.16,+2.46] |
| Kannada | 1,000 | 75.16 | 77.06 | +1.90* [+0.63,+3.19] |
| Kannada | 5,000 | 78.74 | 77.70 | -1.04 [-2.24,+0.14] |
| Kannada | 10,000 | 79.00 | 78.63 | -0.37 [-1.30,+0.56] |
| Malayalam | 1,000 | 79.11 | 79.76 | +0.65 [-0.77,+2.00] |
| Malayalam | 5,000 | 80.77 | 80.54 | -0.23 [-1.31,+0.83] |
| Malayalam | 10,000 | 80.52 | 81.03 | +0.50 [-0.54,+1.58] |
| Marathi | 1,000 | 78.90 | 80.05 | +1.15 [-0.03,+2.27] |
| Marathi | 5,000 | 80.57 | 79.88 | -0.68 [-1.54,+0.16] |
| Marathi | 10,000 | 80.80 | 80.98 | +0.17 [-0.65,+1.00] |
| Odia | 1,000 | 18.11 | 20.63 | +2.52* [+0.62,+4.44] |
| Odia | 5,000 | 23.90 | 25.19 | +1.29 [-0.14,+2.76] |
| Odia | 10,000 | 27.61 | 28.27 | +0.66 [-0.94,+2.20] |
| Punjabi | 1,000 | 65.22 | 66.82 | +1.61* [+0.38,+2.83] |
| Punjabi | 5,000 | 68.14 | 68.98 | +0.84 [-0.23,+1.93] |
| Punjabi | 10,000 | 69.45 | 68.81 | -0.63 [-1.54,+0.30] |
| Tamil | 1,000 | 66.63 | 67.83 | +1.21 [-0.65,+3.06] |
| Tamil | 5,000 | 70.81 | 70.51 | -0.31 [-1.73,+1.18] |
| Tamil | 10,000 | 70.92 | 69.20 | -1.72† [-3.18,-0.23] |
| Telugu | 1,000 | 77.70 | 78.01 | +0.31 [-1.52,+2.32] |
| Telugu | 5,000 | 81.28 | 80.33 | -0.94 [-2.80,+0.83] |
| Telugu | 10,000 | 80.83 | 79.27 | -1.56† [-2.73,-0.22] |
| **Average** | 1,000 | 62.53 | 64.48 | +1.95 |
| **Average** | 5,000 | 67.07 | 67.83 | +0.76 |
| **Average** | 10,000 | 68.22 | 67.48 | -0.74 |

## Few gold sentences, Assamese and Marathi with the released files

The Assamese gain is not significant with the released word order.

| Language | N | Naamapadam only | NAAMASETU first | Difference (95% CI) |
|---|---|---|---|---|
| Assamese | 1,000 | 25.37 | 28.57 | +3.19 [-2.64,+10.56] |
| Assamese | 5,000 | 41.32 | 40.51 | -0.81 [-8.52,+7.61] |
| Assamese | 10,000 | 46.05 | 42.05 | -4.00 [-11.43,+5.06] |
| Marathi | 1,000 | 78.90 | 77.94 | -0.96 [-2.29,+0.35] |
| Marathi | 5,000 | 80.57 | 79.54 | -1.03† [-2.01,-0.03] |
| Marathi | 10,000 | 80.80 | 80.31 | -0.49 [-1.36,+0.41] |
