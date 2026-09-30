# Spoken Information Rate

Which language delivers the same meaning fastest in speech: Spanish, Portuguese, French, Russian or Armenian? The report is a static page (`index.html`, works on GitHub Pages) and every number in it is recomputed by `scripts/analyze.py`.

Run inside my private study app in August 2026; published here as a standalone copy on 29 September 2026.

## Method, in plain words

Speaking time for a fixed meaning is the number of words a language needs, divided by how many words per minute people speak it. So the study measures two things separately.

1. **Words needed.** 162 meaning-matched items: 125 passages in five unrelated source languages (English, Mandarin, Finnish, Japanese, Turkish) translated into the five targets, plus 37 sections of human-translated text (the Universal Declaration of Human Rights and Mark 1-6). No passage starts in a target language.
2. **Words per minute.** Measured from archive.org audio narrations of Mark 1-6 (chapter length divided by words in the matching text), and compared with published lab figures.

Index = Spanish speaking time divided by each language's (Spanish = 1.00), with bootstrap confidence intervals.

## Headline result

Measured narration speed in words per minute: es 159.5, pt 129.0, fr 197.4, ru 110.7, hy 122.4. Information rate relative to Spanish: French 1.22, Armenian 1.02 (a tie with Spanish), Russian 0.89, Portuguese 0.85. French wins because its words are short, not because it needs fewer of them.

## Limitations

Set A translations are machine-made (a 75-pair audit found no systematic padding). One narrator per language, reading scripture, so speeds are "deliberate narration" rates, not conversation. The Spanish and Armenian text pairings are approximate. Words are a coarse unit, so syllables are reported too. Armenian has no published speech-rate figure to check against. This is a relative index, not bits per second.

## Reproduce

    python3 scripts/analyze.py      # recomputes results/summary.json and report-data.json
    python3 scripts/build_report.py # embeds them in index.html

No dependencies beyond Python 3. Raw passages, translations and scripture texts are not included, so the inputs are derived counts in `data/`. Counts came from `scripts/counting.py`; bootstrap intervals use a fixed seed.

## Licenses and sources

Code: MIT (`LICENSE`). Derived data in `data/` and `results/`: CC BY 4.0 (`LICENSE-DATA.md`). Citations for the audio, texts and literature are in `SOURCES.md`; design decisions are in `SPEC.md`.
