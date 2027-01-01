# Sentence pairs for the manual check

15 sentence pairs per language (135 in total) with their projected PER, LOC and ORG labels. The pairs were chosen from those with the highest English-target similarity, so they are not a random sample of the corpus.

| File | Contents |
|---|---|
| `sentence_pairs.pdf` | the form prepared for the check, with the instructions |
| `sentence_pairs.jsonl` | the same pairs: `lang`, `no` (number in the PDF), `cosine_similarity`, `en`, `tokens`, `ner_tags` |

The pairs were checked manually for whether the two sentences have the same content. The PER, LOC and ORG labels in the form are the automatic labels of the corpus. The answers for each pair are not included.
