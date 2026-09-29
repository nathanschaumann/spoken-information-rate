# Sources (citation list)

Nothing below is redistributed in this repository. Only counts derived from these sources are shipped.

## Narration durations (Mark 1-6)
Chapter lengths were read from the public metadata API of archive.org (a "length" field per file); no audio was downloaded. All five recordings are uploads by Beblia.com.

| Language | archive.org item | Translation read aloud | Text used for word counts | Pairing |
|---|---|---|---|---|
| es | bible_Audio_Spanishrvr1960 | Reina-Valera 1960 | Reina Valera 1909 (ebible.org, spaRV1909) | approximate (1960 text is still copyrighted) |
| pt | bible_Audio_Portuguesearc | Almeida Revista e Corrigida | same, via wordproject.org | exact |
| fr | bible_Audio_Frenchdarby | J.N. Darby | same, via ebible.org (frajnd) | exact |
| ru | bible_Audio_Russiansynodal | Synodal Translation (1876) | same, via ebible.org (russyn) | exact |
| hy | bible_Audio_Armenianeastern | "Armenian Eastern" | Eastern Armenian text from studybible.info | approximate (edition unconfirmed) |

Item pages: https://archive.org/details/<item name from the first column>.

## Human-translated cross-check (Set B)
- Universal Declaration of Human Rights, es/pt/fr/ru/hy, from the archived "UDHR in Unicode" plain-text files (originally OHCHR translations). Portuguese is the European variety; Armenian is Eastern.
- Mark 1-6: es La Biblia en Español Sencillo (ebible.org spabes); pt Bíblia Portuguesa Mundial (ebible.org porbrbsl); fr Sainte Bible libre pour le monde (ebible.org frasbl); ru Synodal Translation (ebible.org russyn); hy Eastern Armenian (studybible.info).

## Passage set (Set A)
See data/passages.csv. Ten passages per source language are excerpts of Wikipedia articles (article URL in the wikipedia_url column; the excerpt text is CC BY-SA and is not included). Fifteen per source language were authored for this study with Claude Sonnet 5, and all 125 were translated with it.

## Published speech-rate figures
See data/literature.csv for values, units and citations:
- Pellegrino, Coupe and Marsico (2011), Language 87(3).
- Bradlow (2019), Interspeech.
- Stepanova (2011), Russian spontaneous speech rate.
- Alves e Castro et al. (2014), Portuguese fluency profile.
- Sargsyan and Rahne (2021), Armenian speech recognition threshold material (a slow clinical speaker; excluded from the analysis).
