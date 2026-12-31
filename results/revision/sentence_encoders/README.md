# Sentence encoders per language

**Encoder used for the released pairs:** `paraphrase-multilingual-MiniLM-L12-v2` for Assamese and Marathi, `paraphrase-multilingual-mpnet-base-v2` for the other seven languages. We identified them by rescoring 200 released pairs per language (72–100% of the scores are reproduced exactly). Earlier versions of the documentation named MiniLM for all languages.

## Translation retrieval on FLORES-200

devtest split, 1,012 professionally translated sentences per language. *P@1*: Indic sentences whose nearest English sentence is the correct translation. *≥0.7*: correct translations that pass the corpus threshold. All values in %. The encoder used for the corpus is in bold.

| Language | MiniLM P@1 | ≥0.7 | mpnet P@1 | ≥0.7 | LaBSE P@1 | ≥0.7 |
|---|---|---|---|---|---|---|
| Assamese | **9.8** | **0.5** | 53.4 | 12.8 | 99.9 | 83.4 |
| Gujarati | 74.8 | 46.4 | **96.1** | **80.8** | 100.0 | 99.6 |
| Kannada | 15.3 | 2.1 | **83.9** | **51.3** | 100.0 | 99.1 |
| Malayalam | 18.4 | 2.1 | **90.7** | **61.4** | 99.9 | 99.1 |
| Marathi | **87.6** | **66.0** | 94.4 | 82.4 | 100.0 | 99.1 |
| Odia | 19.0 | 1.9 | **84.3** | **44.6** | 100.0 | 99.8 |
| Punjabi | 19.1 | 1.5 | **86.8** | **47.3** | 100.0 | 99.6 |
| Tamil | 14.0 | 1.8 | **91.2** | **63.2** | 100.0 | 98.9 |
| Telugu | 21.9 | 4.3 | **87.1** | **57.6** | 100.0 | 99.2 |

MiniLM is weak except in Marathi and Gujarati, so it was a poor choice for Assamese. mpnet ranks translations well in the seven languages where it was used, but at 0.7 it rejects many correct pairs. LaBSE is better in all nine and would be the better choice for a future version.

Run `encoder_flores.py <flores200_dataset> <minilm|mpnet|labse> <out.json>` to repeat the table.
