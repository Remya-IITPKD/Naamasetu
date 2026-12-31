# Culture-specific names

The corpus labels only PER, LOC and ORG. It does not label festivals, foods or art forms. This table shows what the pipeline does with them. English mentions were found with a Wikidata-based gazetteer of Indian cultural entities.

| Group | English mentions | spaCy says PER, LOC or ORG | Known Indic form occurs in the paired sentence |
|---|---|---|---|
| People and deities | 25,108 | 83% | 23% |
| Places | 3,044 | 83% | 27% |
| Concepts (festival, food, art form, attire, …) | 10,275 | 66% | 18% |

For concepts, any PER, LOC or ORG label is an error in our scheme. The last column is a lower bound, because the gazetteer lists few spelling variants. The festival *Vishu* occurs in three labelled Malayalam sentences and is `O` in all three (`docs/examples/vishu_ml.md`).
