# Where each table of the paper is in this repository

Table numbers are those of the current paper. Files outside `results/revision/` keep the table numbers of the first submission; the second list translates them.

| Paper | Contents | Files |
|---|---|---|
| Table 1 | corpus statistics and comparison with other corpora | [`corpus_comparison/`](corpus_comparison/README.md) (`corpora.jsonl`), [`../appendix/`](../appendix/README.md) |
| Table 2 | alignment coverage | [`../alignment_eval/tables.md`](../alignment_eval/tables.md) |
| Table 3 | alignment accuracy and effect of each signal | [`alignment_accuracy/verified/`](alignment_accuracy/verified/README.md) |
| Table 4 | NER with all of Naamapadam, mBERT and XLM-R, one run (seed 42) | [`../paper_tables.md`](../paper_tables.md) |
| Tables 5 and 16 | error types | [`error_types/`](error_types/README.md) |
| Table 6 | culture-specific names | [`corpus_comparison/`](corpus_comparison/README.md) |
| Table 7 | page and sentence pairs | [`../appendix/`](../appendix/README.md) (`page_stats.csv`) |
| Table 8 | names that are new to Naamapadam | [`../appendix/`](../appendix/README.md) (`new_entities.csv`) |
| Table 9 | sizes of Indic NER datasets | [`../appendix/dataset_comparison.md`](../appendix/dataset_comparison.md) |
| Table 10 | comparison at the same number of sentences | [`corpus_comparison/`](corpus_comparison/README.md) (`corpora.jsonl`, field `equal`) |
| Table 11 | Wikipedia sentence or machine translation | [`corpus_comparison/`](corpus_comparison/README.md) |
| Table 12 | coverage per entity class | [`../appendix/`](../appendix/README.md) (`classwise_alignment.csv`) |
| Tables 14 and 15 | alignment examples | [`../alignment_eval/`](../alignment_eval/README.md) (`sample_<lang>.jsonl`) |
| Table 17 | word-level F1 over three seeds | [`word_level/`](word_level/README.md) |
| Table 18 | XLM-R trained on one corpus | [`word_level/`](word_level/README.md) (`one_corpus_heldout.jsonl`) |
| Table 19 | NER with 500 and 1,000 Naamapadam sentences, mBERT and XLM-R, three seeds | [`word_level/`](word_level/README.md) (`scores.jsonl`, `kind` = `small`) |

## Numbers of the first submission

| First submission | Current paper |
|---|---|
| Table 1 | Table 9 |
| Tables 4 and 5 (word and entity-word coverage) | Table 2 |
| Table 7 (average similarity of the links) | not in the paper |
| Tables 8 and 16 (NER results) | Table 4 |
| Table 15 (per-entity results) | not in the paper; three-seed values per class are described in Appendix E |
| Appendix A (corpus statistics) | Appendix B |
| Appendix B (alignment) | Appendix D |
| Appendix C (training dynamics, Naamasetu-only models) | Appendix E |
