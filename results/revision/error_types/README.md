# Error types

Share (%) of the gold entities of the Naamapadam test sets that are correct, have a wrong boundary, have a wrong type, or are missed. Mean of three seeds; `error_types.csv` has every language. The table pools all nine test sets, weighted by the number of gold entities.

| Model | Naamapadam sentences | Training | Correct | Boundary | Type | Missed |
|---|---|---|---|---|---|---|
| mBERT | 500 | Naamapadam only | 61.5 | 15.7 | 4.2 | 18.5 |
| mBERT | 500 | augmented | 65.9 | 14.2 | 3.9 | 16.0 |
| mBERT | 1,000 | Naamapadam only | 63.8 | 15.6 | 3.8 | 16.8 |
| mBERT | 1,000 | augmented | 66.5 | 13.9 | 3.4 | 16.2 |
| mBERT | all | Naamapadam only | 71.4 | 11.6 | 1.9 | 15.2 |
| mBERT | all | augmented | 70.7 | 11.5 | 2.0 | 15.7 |
| XLM-R | 500 | Naamapadam only | 69.8 | 14.1 | 2.9 | 13.3 |
| XLM-R | 500 | augmented | 70.6 | 13.0 | 2.6 | 13.8 |
| XLM-R | 1,000 | Naamapadam only | 71.5 | 13.5 | 2.8 | 12.2 |
| XLM-R | 1,000 | augmented | 71.6 | 13.0 | 2.7 | 12.8 |
| XLM-R | all | Naamapadam only | 73.7 | 12.0 | 1.8 | 12.4 |
| XLM-R | all | augmented | 72.6 | 12.4 | 2.0 | 13.1 |
