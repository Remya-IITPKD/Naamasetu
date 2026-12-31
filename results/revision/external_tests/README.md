# Test sets from other corpora

Exact-match span F1 unless stated. Mean of seeds 42, 43 and 44. Paired bootstrap, 2,000 resamples: `*` significantly better, `†` significantly worse, no mark = not significant. No correction for multiple comparisons.

Per-seed scores are in `../controlled_3seed/per_seed_scores.csv`. The test data is not redistributed here.

## Other test sets, no further training

XLM-R trained on Naamapadam, or on both. APTFiNER, CLASSER, SampurNER and WikiANN tests are automatic or partly automatic.

| Test set | Labels | Language | Naamapadam only | Both | Difference (95% CI) |
|---|---|---|---|---|---|
| AsNER | human | Assamese | 26.85 | 29.81 | +2.96* [+1.97,+4.02] |
| Bahad | human | Odia | 7.43 | 7.21 | -0.22 [-1.53,+1.05] |
| Bahad | human | Telugu | 69.33 | 58.96 | -10.37† [-14.87,-6.52] |
| MahaNER | human | Marathi | 69.99 | 66.95 | -3.04† [-4.29,-1.75] |
| MahaSocialNER | human | Marathi | 56.88 | 53.80 | -3.08† [-3.90,-2.24] |
| APTFiNER | automatic | Assamese | 33.61 | 35.43 | +1.82* [+0.10,+3.45] |
| APTFiNER | automatic | Marathi | 56.82 | 53.13 | -3.69† [-5.49,-1.77] |
| APTFiNER | automatic | Tamil | 51.46 | 52.67 | +1.21 [-0.45,+2.91] |
| APTFiNER | automatic | Telugu | 54.88 | 50.17 | -4.71† [-6.81,-2.73] |
| CLASSER | automatic | Assamese | 33.20 | 34.87 | +1.67* [+1.23,+2.08] |
| CLASSER | automatic | Marathi | 66.89 | 61.76 | -5.13† [-5.33,-4.92] |
| SampurNER | automatic | Assamese | 37.97 | 39.07 | +1.11* [+0.84,+1.38] |
| SampurNER | automatic | Gujarati | 60.53 | 56.59 | -3.94† [-4.22,-3.66] |
| SampurNER | automatic | Kannada | 60.60 | 55.72 | -4.88† [-5.17,-4.59] |
| SampurNER | automatic | Malayalam | 61.12 | 55.02 | -6.10† [-6.48,-5.73] |
| SampurNER | automatic | Marathi | 63.29 | 55.80 | -7.49† [-7.75,-7.20] |
| SampurNER | automatic | Odia | 13.88 | 13.93 | +0.05 [-0.15,+0.25] |
| SampurNER | automatic | Punjabi | 62.17 | 58.60 | -3.57† [-3.81,-3.33] |
| SampurNER | automatic | Tamil | 59.50 | 59.03 | -0.46† [-0.78,-0.16] |
| SampurNER | automatic | Telugu | 61.21 | 57.26 | -3.95† [-4.34,-3.58] |
| WikiANN | automatic | Assamese | 32.32 | 32.68 | +0.37 [-2.37,+3.12] |
| WikiANN | automatic | Gujarati | 56.16 | 50.18 | -5.98† [-10.22,-1.44] |
| WikiANN | automatic | Kannada | 54.70 | 53.42 | -1.28 [-4.25,+1.54] |
| WikiANN | automatic | Malayalam | 58.16 | 56.63 | -1.53† [-2.92,-0.13] |
| WikiANN | automatic | Marathi | 58.35 | 54.28 | -4.07† [-5.46,-2.70] |
| WikiANN | automatic | Odia | 8.43 | 7.65 | -0.78 [-3.95,+2.02] |
| WikiANN | automatic | Punjabi | 43.61 | 42.12 | -1.50 [-5.92,+3.02] |
| WikiANN | automatic | Tamil | 51.30 | 49.58 | -1.72† [-3.04,-0.41] |
| WikiANN | automatic | Telugu | 54.49 | 51.13 | -3.36† [-4.74,-2.04] |

## Models trained on one automatically built corpus, human-annotated tests

At most 50,000 training sentences. In brackets: NAAMASETU minus the other corpus. Naamapadam alone scores higher on both (69.99 on MahaNER, 26.85 on AsNER; see T7).

| Test set | NAAMASETU model | Other corpora's models |
|---|---|---|
| MahaNER (Marathi) | **59.90 ± 1.88** | APTFiNER 59.41 (+0.49), SampurNER 50.09 (+9.82*), WikiANN 49.34 (+10.56*), CLASSER 42.08 (+17.82*) |
| AsNER (Assamese) | **24.56 ± 1.13** | APTFiNER 19.45 (+5.11*), CLASSER 16.97 (+7.60*), SampurNER 12.72 (+11.84*) |
