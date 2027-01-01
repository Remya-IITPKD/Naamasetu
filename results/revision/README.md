# Results added for the revision

[`PAPER_TABLES.md`](PAPER_TABLES.md) lists the file behind each table of the paper.

| Folder | Question it answers | In the paper |
|---|---|---|
| [`word_level/`](word_level/README.md) | Does the corpus help NER with 500, 1,000 or all Naamapadam sentences, and on other test sets? | Section 5.3, Appendices E, G and H |
| [`alignment_accuracy/`](alignment_accuracy/README.md) | Are the links and the projected labels correct? | Sections 5.2 and 5.5, Appendix D |
| [`alignment_accuracy/tuning/`](alignment_accuracy/tuning/README.md) | Which signals help when all are tuned equally? Do manual labels agree? | Appendix D |
| [`alignment_accuracy/verified/`](alignment_accuracy/verified/README.md) | How accurate are the aligners on the manually verified links? | Table 3, Section 5.2, Appendix D |
| [`ablation/`](ablation/README.md) | How sensitive is Algorithm 1 to its initial parameters? | Appendix D |
| [`corpus_comparison/`](corpus_comparison/README.md) | How does the corpus compare with Naamapadam and with translated corpora in size, names and culture-specific entities? | Section 5.4, Appendices B and C |
| [`error_types/`](error_types/README.md) | Which errors do the NER models make? | Section 5.3, Appendix G |
| [`self_training/`](self_training/README.md) | Is the effect due to the text, the labels, or any extra corpus? | Appendices C and E |
| [`pair_quality/`](pair_quality/README.md) | How good are the sentence pairs and labels at different thresholds? | Appendix B |
| [`sentence_encoders/`](sentence_encoders/README.md) | How well do the sentence encoders work in each language? | Appendix B |
| [`entity_coverage/`](entity_coverage/README.md) | Which corpora contain the names found in other test sets? | Appendix B |
| [`cultural_names/`](cultural_names/README.md) | What does the pipeline do with festivals, foods and art forms? | Appendix B |
| [`controlled_3seed/`](controlled_3seed/README.md), [`external_tests/`](external_tests/README.md) | The same NER runs in exact-match F1 | – |

**The reference.** The annotators were given the 900 pairs with automatic pre-annotation, and one person per language manually verified the word links and corrected them. The verified links, which Table 3 of the paper uses, are in `alignment_accuracy/verified/`. In addition, all 100 Telugu pairs and parts of 16 Kannada and 8 Gujarati pairs were annotated manually from scratch (`manual_*.jsonl`); their scores are in `alignment_accuracy/tuning/`.

See also [`docs/INTENDED_USE.md`](../../docs/INTENDED_USE.md) and [`data/revision/`](../../data/revision/README.md).
