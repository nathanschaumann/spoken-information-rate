# QC Summary - Translation Audit

Sample: 15 source passages (en, zh, fi, ja, tr × p03/p12/p19) × 5 targets (es, pt, fr, ru, hy) = 75 (passage, target) pairs, each judged independently against its source.

## Counts per rating, per target language (n=15 passages each)

### omissions
| lang | none | minor | major |
|---|---|---|---|
| es | 15 | 0 | 0 |
| pt | 15 | 0 | 0 |
| fr | 15 | 0 | 0 |
| ru | 14 | 1 | 0 |
| hy | 15 | 0 | 0 |

### additions
| lang | none | minor | major |
|---|---|---|---|
| es | 15 | 0 | 0 |
| pt | 15 | 0 | 0 |
| fr | 15 | 0 | 0 |
| ru | 13 | 2 | 0 |
| hy | 14 | 1 | 0 |

### naturalness
| lang | native-like | slightly-off | stilted-literal |
|---|---|---|---|
| es | 15 | 0 | 0 |
| pt | 15 | 0 | 0 |
| fr | 15 | 0 | 0 |
| ru | 15 | 0 | 0 |
| hy | 14 | 1 | 0 |

### register_match
| lang | yes | partial | no |
|---|---|---|---|
| es | 15 | 0 | 0 |
| pt | 15 | 0 | 0 |
| fr | 15 | 0 | 0 |
| ru | 15 | 0 | 0 |
| hy | 15 | 0 | 0 |

### verbosity_bias
| lang | neutral | padded | compressed |
|---|---|---|---|
| es | 15 | 0 | 0 |
| pt | 15 | 0 | 0 |
| fr | 15 | 0 | 0 |
| ru | 13 | 2 | 0 |
| hy | 14 | 1 | 0 |

## All flagged items (5 of 75; everything else scored perfectly on all five axes)

- **en-p12-hy**: naturalness slightly-off - the word used for "pickle" (պղպեղածաղկի, literally "pepper-flower") is not the standard Armenian term for a pickled cucumber and reads oddly.
- **zh-p03-ru**: additions minor, verbosity padded - adds a parenthetical gloss "(цзавэнь)" explaining the zawen essay genre that the source doesn't explain.
- **ja-p03-ru**: additions minor, verbosity padded - adds interpretive framing ("the text has survived") around a lecture record not stated in the source.
- **ja-p03-hy**: additions minor, verbosity padded - adds the same "has been preserved" framing not stated in the source.
- **tr-p19-ru**: omissions minor - flattens "prioritizes seeds over leaves" into an absolute "produces seeds, not leaves," losing the source's degree-of-emphasis nuance (the other four languages keep it).

## Raw length data (character counts, all 75 translations)

Total characters summed across the 15 passages, per target language:

| lang | total chars | mean/passage | ratio to es |
|---|---|---|---|
| es | 12,705 | 847 | 1.000 |
| fr | 13,442 | 896 | 1.058 |
| pt | 12,220 | 815 | 0.962 |
| hy | 11,923 | 795 | 0.938 |
| ru | 11,860 | 791 | 0.933 |

Per-passage spread (es/pt/fr/ru/hy) shows the ordering is not fixed - e.g. in zh-p19, ru (969) is the *longest* of the five; in fi-p03 and tr-p03, hy is the longest, not the shortest. The overall French-high / Slavic-Armenian-low pattern is a directional tendency across the sample, not a rule that holds passage-by-passage.

## Overall verdict

Content-wise, this sample shows no meaningful systematic bias: 70 of 75 translations were fully faithful (no omissions, no additions, native-like phrasing, correct register), and the 5 flagged items were all isolated, minor, and non-repeating - one odd word choice, two instances of a small explanatory gloss, one flattened nuance. Nothing rises to "major," nothing recurs enough to look like a pattern in the graded content itself. Where there IS a real, consistent signal is in raw output length: French runs about 6% longer than Spanish across the sample, while Russian and Armenian run about 6-7% shorter, with Portuguese in between - and this direction holds as an aggregate tendency even though it doesn't hold on every single passage. Given that essentially none of that length gap traces back to added or omitted meaning (only 3 of 75 items had any content-level padding/omission at all, and each is a few words in a 600-1000 character passage), the length differences are best explained by ordinary cross-linguistic density - French's higher ratio of function words and articles versus the more synthetic, ending-driven morphology of Russian and Armenian - not by systematic padding or compression in translation quality. A words-per-language comparison built directly on this data would still be biased if read naively (French passages would look "more verbose," Russian/Armenian "more concise," per source content), so raw word or character counts should not be compared across these five target languages without first normalizing for each language's typical information density (e.g., using a language-specific baseline or a compression-ratio-style correction). But that bias is a property of the languages, not of the translations: I found no evidence that any target language was being systematically padded with unfaithful content or compressed via omission - the fidelity axes (omissions, additions, naturalness, register) came back essentially clean across es, pt, fr, ru, and hy alike.
