# Alignment accuracy and label quality

**The annotators were given the 900 pairs with automatic pre-annotation, and one person per language manually verified the word links and corrected them.** The scores on this page use the pre-annotation as it was before verification. [`verified/`](verified/README.md) has the verified links and their scores, which Table 3 of the paper uses; over all languages they differ by at most 0.003. The verification covered the word links. Labels made manually from scratch exist for 124 of the 900 pairs, and [`tuning/`](tuning/README.md) has the results with them. The pre-annotation was made without access to the output of any aligner.

900 sentence pairs, 100 per language: 50 random pairs that contain an English entity and have at most 40 words per side, and 50 pairs chosen to include difficult cases (field `sample`).

| File | Contents |
|---|---|
| `reference_<lang>.jsonl` | words, reference links (`links_sure`, `links_possible`), names on both sides, pair relation, and the links of every aligner |
| `manual_te.jsonl`, `manual_kn.jsonl`, `manual_gu.jsonl` | manual labels: 100 complete Telugu pairs (links, names, pair relation), and links for parts of 16 Kannada and 8 Gujarati pairs. `annotated_en` lists the English words that were annotated; the words are in `reference_<lang>.jsonl` under the same `id` |
| `score_reference.py` | recomputes the main numbers below, pre-annotation only (standard library only) |
| `tuning/` | parameter tuning and the combined reference |
| [`verified/`](verified/README.md) | the links after manual verification, and their scores |

In `system_links`, `released` is the rule that built the released corpus and `alg1_*` is Algorithm 1 with the named signals. Algorithm 1 did not build the released corpus.

## Alignment accuracy against a reference (pre-annotated reference)

900 sentence pairs, 100 per language, half random and half chosen to include difficult cases. Last column: names marked in the reference are carried through each aligner's links, so it measures alignment only. **Algorithm 1 did not build the released corpus.**

| Aligner | Name words P | R | F1 | AER | All words F1 | Projected span F1 |
|---|---|---|---|---|---|---|
| SimAlign | 0.569 | 0.684 | 0.622 | 0.374 | 0.496 | 0.471 |
| awesome-align | 0.778 | 0.497 | 0.607 | 0.380 | 0.543 | 0.410 |
| NAAMASETU, released rule | 0.612 | 0.654 | 0.632 | 0.359 | 0.491 | 0.475 |
| Algorithm 1, Sem | 0.580 | 0.609 | 0.594 | 0.400 | 0.491 | 0.443 |
| Algorithm 1, Sem+Pho | 0.693 | 0.767 | 0.728 | 0.263 | 0.500 | 0.580 |
| Algorithm 1, Sem+Rom | 0.710 | 0.777 | 0.742 | 0.249 | 0.530 | 0.598 |
| Algorithm 1, Sem+Pho+Rom | 0.685 | 0.760 | 0.721 | 0.270 | 0.476 | 0.564 |

## Name-word F1 per language (pre-annotated reference)

| Aligner | Assamese | Gujarati | Kannada | Malayalam | Marathi | Odia | Punjabi | Tamil | Telugu |
|---|---|---|---|---|---|---|---|---|---|
| SimAlign | 0.668 | 0.678 | 0.716 | 0.367 | 0.713 | 0.217 | 0.742 | 0.613 | 0.692 |
| awesome-align | 0.648 | 0.527 | 0.657 | 0.648 | 0.722 | 0.235 | 0.659 | 0.587 | 0.640 |
| NAAMASETU, released rule | 0.636 | 0.582 | 0.709 | 0.740 | 0.716 | 0.231 | 0.758 | 0.509 | 0.713 |
| Algorithm 1, Sem | 0.644 | 0.545 | 0.652 | 0.677 | 0.686 | 0.207 | 0.699 | 0.520 | 0.629 |
| Algorithm 1, Sem+Pho | 0.749 | 0.675 | 0.746 | 0.715 | 0.755 | 0.572 | 0.865 | 0.566 | 0.809 |
| Algorithm 1, Sem+Rom | 0.752 | 0.652 | 0.771 | 0.739 | 0.785 | 0.571 | 0.870 | 0.630 | 0.811 |
| Algorithm 1, Sem+Pho+Rom | 0.765 | 0.672 | 0.723 | 0.715 | 0.727 | 0.592 | 0.836 | 0.583 | 0.795 |

## Transliterated and native names (pre-annotated reference)

| Aligner | Transliterated P | R | F1 | Native P | R | F1 |
|---|---|---|---|---|---|---|
| SimAlign | 0.913 | 0.749 | 0.823 | 0.277 | 0.584 | 0.376 |
| awesome-align | 0.947 | 0.579 | 0.719 | 0.514 | 0.400 | 0.450 |
| NAAMASETU, released rule | 0.944 | 0.734 | 0.826 | 0.307 | 0.527 | 0.388 |
| Algorithm 1, Sem | 0.942 | 0.685 | 0.793 | 0.272 | 0.493 | 0.350 |
| Algorithm 1, Sem+Pho | 0.937 | 0.892 | 0.914 | 0.349 | 0.464 | 0.398 |
| Algorithm 1, Sem+Rom | 0.930 | 0.899 | 0.914 | 0.418 | 0.494 | 0.453 |
| Algorithm 1, Sem+Pho+Rom | 0.932 | 0.897 | 0.914 | 0.338 | 0.409 | 0.370 |

## Significance of projected span F1 (pre-annotated reference)

Algorithm 1 (Sem+Pho+Rom) against each system. A p of 0.0000 means none of 2,000 resamples reversed the sign.

| Against | Algorithm 1 | Other | Difference | 95% CI | p |
|---|---|---|---|---|---|
| released rule | 0.564 | 0.475 | +0.088 | [+0.059, +0.118] | 0.0000 |
| SimAlign | 0.564 | 0.471 | +0.093 | [+0.063, +0.123] | 0.0000 |
| awesome-align | 0.564 | 0.410 | +0.154 | [+0.120, +0.188] | 0.0000 |
| Algorithm 1, Sem | 0.564 | 0.443 | +0.120 | [+0.091, +0.149] | 0.0000 |

Released minus SimAlign, reference English names projected, span F1: +0.005 [-0.022, +0.033]: not significant.

## Quality of the projected labels, full pipeline (pre-annotated reference)

spaCy labels carried through the released links, compared with the names in the reference. "Exact" needs the same words and type. "Overlap" needs the same type and at least one shared word. The corpus filters (at least one entity, density at most 0.6) were not applied.

| Slice | pairs | P exact | R exact | F1 exact | P overlap, same type | R overlap, same type |
|---|---|---|---|---|---|---|
| All | 900 | 0.227 | 0.331 | 0.269 | 0.369 | 0.528 |
| Random pairs | 450 | 0.244 | 0.353 | 0.289 | 0.373 | 0.532 |
| Purposive pairs | 450 | 0.210 | 0.308 | 0.250 | 0.365 | 0.523 |
| Pair relation: same | 583 | 0.270 | 0.374 | 0.314 | 0.411 | 0.559 |
| Pair relation: partly | 194 | 0.180 | 0.276 | 0.218 | 0.337 | 0.510 |
| Pair relation: unrelated | 123 | 0.091 | 0.159 | 0.116 | 0.214 | 0.366 |
| Language: as | 100 | 0.153 | 0.287 | 0.200 | 0.275 | 0.495 |
| Language: gu | 100 | 0.248 | 0.338 | 0.286 | 0.393 | 0.529 |
| Language: kn | 100 | 0.285 | 0.440 | 0.346 | 0.406 | 0.642 |
| Language: ml | 100 | 0.308 | 0.368 | 0.336 | 0.428 | 0.519 |
| Language: mr | 100 | 0.284 | 0.386 | 0.327 | 0.413 | 0.556 |
| Language: or | 100 | 0.044 | 0.062 | 0.051 | 0.190 | 0.269 |
| Language: pa | 100 | 0.297 | 0.406 | 0.343 | 0.445 | 0.583 |
| Language: ta | 100 | 0.126 | 0.243 | 0.166 | 0.311 | 0.565 |
| Language: te | 100 | 0.295 | 0.391 | 0.336 | 0.442 | 0.574 |

Full-pipeline 95% CI: P [0.205, 0.248], R [0.303, 0.358], F1 [0.246, 0.292]

## What happens to each reference name (pre-annotated reference)

50 sentences per language, 674 reference names.

| system | exact | wrong type | boundary | boundary + wrong type | missed | spurious spans (extra) |
|---|---|---|---|---|---|---|
| SimAlign | 36% | 8% | 18% | 7% | 31% | 474 |
| awesome-align | 27% | 6% | 18% | 4% | 45% | 251 |
| NAAMASETU (released) | 35% | 9% | 18% | 5% | 32% | 468 |

## Why a name is not projected exactly (pre-annotated reference)

Share of non-exact names.

| system | no English source in sentence | English tagger missed it | English tagger: wrong type | alignment: entity not linked at all | alignment: linked to wrong word(s) | alignment/merge: partial span (boundary) |
|---|---|---|---|---|---|---|
| SimAlign | 15% | 18% | 25% | 8% | 9% | 26% |
| awesome-align | 13% | 16% | 22% | 16% | 9% | 24% |
| NAAMASETU (released) | 15% | 18% | 25% | 2% | 16% | 25% |

## Sentence-pair relation by cosine score (pre-annotated reference)

450 random pairs, 50 per language.

| cosine bin | pairs | Same | Partly | Unrelated | released entity-word F1 |
|---|---|---|---|---|---|
| 0.70–0.75 | 173 | 88 (51%) | 45 (26%) | 40 (23%) | 0.525 |
| 0.75–0.80 | 142 | 85 (60%) | 38 (27%) | 19 (13%) | 0.646 |
| 0.80–0.85 | 83 | 61 (73%) | 17 (20%) | 5 (6%) | 0.756 |
| 0.85–0.90 | 35 | 31 (89%) | 3 (9%) | 1 (3%) | 0.798 |
| 0.90–1.00 | 17 | 17 (100%) | 0 (0%) | 0 (0%) | 0.735 |

## Coverage of the released rule, nine-language average

Coverage is the share of words with a link. It does not measure correctness. 200 pairs per language.

| Words | SimAlign | Sem | Pho | Rom | Sem+Pho | Sem+Rom | Pho+Rom | Sem+Pho+Rom |
|---|---|---|---|---|---|---|---|---|
| English words | 0.682 | 0.839 | 0.431 | 0.317 | 0.839 | 0.839 | 0.505 | 0.839 |
| Target words | 0.705 | 0.877 | 0.514 | 0.373 | 0.877 | 0.877 | 0.599 | 0.877 |
| English entity words | 0.783 | 0.891 | 0.663 | 0.606 | 0.891 | 0.891 | 0.727 | 0.891 |

## Transliterated and native names in detail (pre-annotated reference)

Form is decided by the Jaro–Winkler similarity of the English word and the romanised target word: transliterated at 0.85 or more, native below 0.60, partly similar between them. In the released rule, removing the phonetic and romanised signals changes no link. (`released` holds the stored links and `released_sem` the links recomputed with semantic similarity only. They differ slightly because the recomputation is not bit-identical.) In Algorithm 1, the two signals together raise recall on transliterated names and lower it on native names.

| Aligner | Transliterated P | R | Partly similar P | R | Native P | R | Recall gap (translit − native) |
|---|---|---|---|---|---|---|---|
| simalign | 0.914 | 0.749 | 0.680 | 0.680 | 0.277 | 0.584 | 0.166 |
| awesome | 0.947 | 0.579 | 0.825 | 0.472 | 0.514 | 0.400 | 0.179 |
| released | 0.944 | 0.734 | 0.685 | 0.651 | 0.307 | 0.527 | 0.207 |
| released_sem | 0.945 | 0.738 | 0.686 | 0.655 | 0.308 | 0.527 | 0.211 |
| released_pho | 0.866 | 0.743 | 0.621 | 0.627 | 0.249 | 0.164 | 0.579 |
| released_rom | 0.877 | 0.808 | 0.514 | 0.592 | 0.077 | 0.002 | 0.806 |
| alg1_sem | 0.942 | 0.685 | 0.686 | 0.602 | 0.272 | 0.493 | 0.192 |
| alg1_sem_pho | 0.937 | 0.892 | 0.742 | 0.837 | 0.349 | 0.464 | 0.429 |
| alg1_sem_rom | 0.930 | 0.899 | 0.708 | 0.838 | 0.418 | 0.495 | 0.405 |
| alg1_sem_pho_rom | 0.932 | 0.897 | 0.702 | 0.851 | 0.338 | 0.409 | 0.488 |

Reference name-word links: {'translit': 902, 'middle': 759, 'native': 550} (translit 41%, middle 34%, native 25%).

Change in recall and precision against semantic similarity alone (1,000 paired resamples over sentence pairs, 95% CI):

| Variant | Against | Form | Recall change | Precision change |
|---|---|---|---|---|
| alg1_sem_pho | alg1_sem | translit | +0.207 [+0.174, +0.243] | -0.005 [-0.022, +0.012] |
| alg1_sem_pho | alg1_sem | native | -0.029 [-0.075, +0.018] | +0.077 [+0.044, +0.112] |
| alg1_sem_rom | alg1_sem | translit | +0.214 [+0.180, +0.251] | -0.012 [-0.026, +0.001] |
| alg1_sem_rom | alg1_sem | native | +0.002 [-0.043, +0.049] | +0.146 [+0.110, +0.185] |
| alg1_sem_pho_rom | alg1_sem | translit | +0.212 [+0.177, +0.248] | -0.010 [-0.028, +0.008] |
| alg1_sem_pho_rom | alg1_sem | native | -0.084 [-0.131, -0.031] | +0.067 [+0.032, +0.102] |
| released | simalign | translit | -0.016 [-0.051, +0.018] | +0.031 [+0.015, +0.049] |
| released | simalign | native | -0.056 [-0.105, -0.009] | +0.030 [+0.001, +0.061] |
