# Rebuilt Assamese and Marathi silver data

The Assamese and Marathi files in `data/projected/` and `data/augmented/` have scrambled word order. The files here were rebuilt from a later projection run with natural word order, using the same filters as the other seven languages (at least one entity, BIO repair, entity density at most 0.6) and the same 99.5/0.5 split (seed 42). Because they come from a different projection run, their sentences and labels also differ from the older files.

| Language | Older file, sentences | Rebuilt, sentences | Train | Dev |
|---|---|---|---|---|
| Assamese | 632 | 705 | 701 | 4 |
| Marathi | 44,415 | 47,791 | 47,552 | 239 |

The controlled results in `results/revision/` use the rebuilt files unless marked "released". The older files are kept so that earlier results can be reproduced.
