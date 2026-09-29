# Method and design decisions

Locked 2026-08-14. Spanish is the reference (index 1.00).

## Metric
For a fixed meaning: speaking_time(L) = words(L) / wpm(L).
relative_info_rate(L) = speaking_time(es) / speaking_time(L).
Verbosity (words(L) / words(es)) and wpm(L) are reported separately.
This is a relative time-to-speak index for five languages. It is not the bits-per-second measure of Coupe et al. 2019 and must not be read on that scale.

## Design
- Set A: 5 source languages x 25 passages = 125 passages. Source languages are from five unrelated families, none Romance, Slavic or Armenian: English (Germanic), Mandarin (Sinitic), Finnish (Uralic), Japanese (Japonic), Turkish (Turkic). No passage starts in a target language, so translation direction cannot favor one of them.
- Per source language: 10 Wikipedia excerpts and 15 passages authored natively (4 dialogue, 3 casual first-person, 3 technical, 3 narrative, 2 news-style).
- Translator: Claude Sonnet 5, idiomatic and faithful, direct from source (no English pivot).
- Target varieties: es Latin-American neutral, pt Brazilian, fr standard European, ru standard, hy Eastern Armenian.
- Set B (human-translated cross-check, 37 items): the Universal Declaration of Human Rights, section by section (preamble + 30 articles), and Mark 1-6.
- Speech-rate scenarios: (1) provisional rough guesses, (2) measured audio narration (Mark 1-6 durations divided by word counts of the paired text), (3) published literature converted from syllables per second using corpus syllables per word.

## Word-count rule (identical for all five languages)
NFC-normalize; split on Unicode whitespace; strip leading and trailing punctuation from each token; a token counts iff it keeps at least one letter or digit. Apostrophes and hyphens inside a token do not split it ("l'eau" = 1, "dámelo" = 1). A sensitivity variant splits at apostrophes ("l' + eau" = 2); in practice it only moves French. Syllables are counted with a per-language vowel-nucleus heuristic (see scripts/counting.py for its known limits).

## Statistics
Per-item ratios against Spanish; bootstrap (10,000 resamples of items, fixed seed) for 95% confidence intervals. Breakdowns per source language and per register detect translation-direction bias.

## Honesty rules
Every number is traceable to a file in data/. Anything unsourceable is reported as unsourced, not estimated. Caveats: translationese, machine-translation artifacts, word versus syllable coarseness, read speech versus spontaneous speech, meaning drift, orthography effects on what counts as a word.
