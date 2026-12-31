# Intended use and limitations

**Use the corpus only as additional training data. Do not use it as a test set or benchmark.** The labels are automatic. Automatically labelled Wikipedia data such as WikiAnn has been used in benchmarks alongside manual annotation, which can suggest progress where no valid test data exists (Lignos et al., 2022).

- **The labels are noisy.** They come from automatic tagging and alignment and were not corrected by hand.
- **Error sources.** Errors of the English tagger (spaCy `en_core_web_sm`), of the sentence pairing and of the word alignment all carry over to the labels.
- **Three classes only.** Festivals, foods and art forms have no class and are sometimes labelled as people or organisations.
- **It can lower performance.** Added to all of Naamapadam, it significantly lowers XLM-R in Malayalam, Marathi and Telugu, and on MahaNER, MahaSocialNER and a Telugu test set. Always compare with a model trained without it.
- **Source and licence.** The text comes from Wikipedia and is CC BY-SA 4.0. Coverage is uneven: languages with a small Wikipedia have few sentences. Named people are those described in public articles.

Lignos et al. 2022. *Toward More Meaningful Resources for Lower-resourced Languages.* Findings of ACL 2022.
