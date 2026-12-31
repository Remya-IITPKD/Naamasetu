# Comparison with other corpora

| File | Contents |
|---|---|
| `corpora.jsonl` | per language: size of every corpus (`full`; `distinct_pairs` counts a name once per class, `new_pairs` = names of Naamasetu not in that corpus) and distinct names and test-name coverage at the same number of sentences (`equal`, [distinct names, % of Naamapadam test names covered]) |
| `culture_equal_size.jsonl` | Naamasetu (`ours`), SampurNER (`samp`) and Naamapadam (`naam`) at the same number `k` of sentences with an entity. Each list: names per sentence, distinct names, % of test names covered, distinct culture-specific persons, places, concepts |
| `wikipedia_vs_translation.jsonl` | the same English sentences paired with the Wikipedia sentence (`ns`) or its IndicTrans2 translation (`mt`) |
| `wikipedia_vs_translation_names.csv` | for the same sentences: distinct names, and the share of distinct Naamapadam test names found (Table 11 of the paper) |
| `recount_wikidata_names_only.jsonl` | the last two files again, without the names taken from Wikipedia page titles |
| `wikidata_cultural_entities.tsv` | the 4,124 Indian cultural entities from Wikidata and their 11,931 Indic names used for the counts |

The matches were made automatically and were not checked by hand. A few entries are not specific to India (for example *sugar*).

## Distinct names added to Naamapadam

| Language | Naamasetu names | Not in Naamapadam | % of ours | Naamapadam names | Added to Naamapadam (%) |
|---|---|---|---|---|---|
| Malayalam | 170,457 | 135,313 | 79.4 | 305,075 | 44.4 |
| Assamese | 1,325 | 1,227 | 92.6 | 3,426 | 35.8 |
| Marathi | 44,744 | 30,374 | 67.9 | 199,509 | 15.2 |
| Odia | 19,559 | 14,172 | 72.5 | 85,009 | 16.7 |
| Gujarati | 65,583 | 43,710 | 66.6 | 220,709 | 19.8 |
| Kannada | 54,225 | 39,084 | 72.1 | 210,419 | 18.6 |
| Punjabi | 89,904 | 63,423 | 70.5 | 245,945 | 25.8 |
| Telugu | 243,812 | 200,043 | 82.0 | 224,056 | 89.3 |
| Tamil | 216,264 | 169,646 | 78.4 | 254,897 | 66.6 |
| **Total** | 905,873 | 696,992 | 76.9 | 1,749,045 | 39.8 |

The Marathi count is slightly higher than in the paper (44,744 against 44,689 names), because zero-width characters are removed here before names are compared.

## Distinct culture-specific names at the same number of sentences

Persons / places / concepts, mean of three samples.

| Language | Sentences | Naamasetu | Naamapadam | SampurNER (translated) |
|---|---|---|---|---|
| Malayalam | 59,878 | 122 / 47 / 58 | 101 / 48 / 32 | 48 / 31 / 15 |
| Assamese | 701 | 13 / 0 / 4 | 13 / 1 / 5 | 6 / 0 / 2 |
| Marathi | 47,552 | 86 / 51 / 55 | 80 / 30 / 46 | 44 / 17 / 13 |
| Odia | 11,066 | 96 / 14 / 40 | 55 / 5 / 20 | 30 / 3 / 4 |
| Gujarati | 42,956 | 180 / 66 / 81 | 76 / 23 / 32 | 43 / 10 / 10 |
| Kannada | 48,140 | 124 / 21 / 73 | 108 / 23 / 38 | 58 / 10 / 14 |
| Punjabi | 65,713 | 193 / 18 / 96 | 115 / 13 / 46 | 50 / 6 / 16 |
| Telugu | 56,664 | 159 / 24 / 51 | 99 / 18 / 32 | 48 / 8 / 11 |
| Tamil | 63,440 | 262 / 95 / 155 | 133 / 54 / 59 | 72 / 15 / 20 |

## Same English sentences: Wikipedia sentence or machine translation

Distinct persons / places / concepts in the Indic text.

| Language | Pairs | Wikipedia | IndicTrans2 |
|---|---|---|---|
| Malayalam | 50,000 | 89 / 37 / 53 | 65 / 36 / 37 |
| Assamese | 1,332 | 18 / 0 / 6 | 12 / 0 / 1 |
| Marathi | 50,000 | 87 / 37 / 57 | 68 / 27 / 37 |
| Odia | 22,698 | 98 / 17 / 52 | 63 / 16 / 21 |
| Gujarati | 50,000 | 160 / 56 / 77 | 127 / 28 / 43 |
| Kannada | 50,000 | 100 / 19 / 65 | 89 / 17 / 49 |
| Punjabi | 50,000 | 151 / 13 / 77 | 122 / 8 / 55 |
| Telugu | 50,000 | 122 / 20 / 49 | 97 / 18 / 32 |
| Tamil | 50,000 | 191 / 46 / 104 | 120 / 20 / 65 |

Distinct names in the projected labels, and share of the distinct names of the Naamapadam test set that occur among them (%).

| Language | Pairs | Names, Wikipedia | Names, IndicTrans2 | Covered, Wikipedia | Covered, IndicTrans2 |
|---|---|---|---|---|---|
| Malayalam | 50,000 | 41,383 | 41,437 | 22.0 | 20.5 |
| Assamese | 1,332 | 1,194 | 1,192 | 0.0 | 4.3 |
| Marathi | 50,000 | 31,884 | 32,563 | 29.0 | 28.3 |
| Odia | 22,698 | 16,987 | 13,049 | 27.0 | 24.2 |
| Gujarati | 50,000 | 41,884 | 39,322 | 28.7 | 27.8 |
| Kannada | 50,000 | 31,171 | 28,285 | 26.9 | 25.9 |
| Punjabi | 50,000 | 37,722 | 34,839 | 38.9 | 35.5 |
| Telugu | 50,000 | 43,957 | 41,498 | 33.9 | 31.4 |
| Tamil | 50,000 | 43,078 | 39,862 | 24.1 | 22.7 |
