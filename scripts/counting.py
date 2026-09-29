"""Word and syllable counting for the InfoRate study.

One identical word rule for every language (SPEC.md):
  NFC-normalize, split on Unicode whitespace, strip leading/trailing
  non-alphanumeric characters from each token; a token counts iff it still
  contains at least one letter or digit. Apostrophes and hyphens inside a
  token do NOT split it ("l'eau" = 1, "dámelo" = 1).

Sensitivity variant (split_clitics=True): tokens are additionally split at
apostrophes before counting, applied to all languages identically - in
practice this only moves French (l' + eau = 2).

Syllable counts are heuristic vowel-nucleus counts, secondary unit only.
Known limits: French mute-e handling is approximate; Armenian counts vowel
letters only, so unwritten cluster schwas are missed (undercount).
"""
import re
import unicodedata

APOSTROPHES = "'’ʼ"
_ALNUM = re.compile(r"[^\W_]", re.UNICODE)  # letter or digit


def _clean(token: str) -> str:
    # strip leading/trailing chars that are not letters/digits
    start, end = 0, len(token)
    while start < end and not _ALNUM.match(token[start]):
        start += 1
    while end > start and not _ALNUM.match(token[end - 1]):
        end -= 1
    return token[start:end]


def tokens(text: str, split_clitics: bool = False) -> list:
    text = unicodedata.normalize("NFC", text)
    raw = text.split()
    if split_clitics:
        expanded = []
        for t in raw:
            expanded.extend(re.split("[" + APOSTROPHES + "]", t))
        raw = expanded
    out = []
    for t in raw:
        c = _clean(t)
        if c and _ALNUM.search(c):
            out.append(c)
    return out


def word_count(text: str, split_clitics: bool = False) -> int:
    return len(tokens(text, split_clitics))


# ---------------- syllables (heuristic, secondary unit) ----------------

ES_STRONG = set("aeoáéó")
ES_WEAK = set("iuü")
ES_ACC_WEAK = set("íú")

def _iberian_syllables(word: str, strong, weak, acc_weak, extra_vowels=""):
    """Nucleus counting with diphthong logic shared by es/pt."""
    w = word.lower()
    vowels = strong | weak | acc_weak | set(extra_vowels)
    n = 0
    prev = None  # previous vowel in current run, else None
    for ch in w:
        if ch in vowels:
            if prev is None:
                n += 1
            else:
                # new nucleus if both strong, or accented weak (hiatus)
                if (ch in strong and prev in strong) or ch in acc_weak or prev in acc_weak:
                    n += 1
            prev = ch
        else:
            prev = None
    return max(n, 1)


def syllables_es(word: str) -> int:
    return _iberian_syllables(word, ES_STRONG, ES_WEAK, ES_ACC_WEAK)


PT_STRONG = set("aeoáéóâêôãõà")
PT_WEAK = set("iu")
PT_ACC_WEAK = set("íú")

def syllables_pt(word: str) -> int:
    return _iberian_syllables(word, PT_STRONG, PT_WEAK, PT_ACC_WEAK)


FR_VOWELS = set("aeiouyàâéèêëîïôùûüœæ")

def syllables_fr(word: str) -> int:
    """Spoken-syllable approximation: vowel groups, minus word-final mute e
    (also -es, -ent verb ending). Approximate by design."""
    w = word.lower()
    groups = re.findall("[" + "".join(FR_VOWELS) + "]+", w)
    n = len(groups)
    if n > 1:
        if re.search(r"(e|es)$", w) and not re.search(r"[éèêë]s?$", w):
            n -= 1
        elif w.endswith("ent") and n > 1:
            n -= 1
    return max(n, 1)


RU_VOWELS = set("аеёиоуыэюя")

def syllables_ru(word: str) -> int:
    n = sum(1 for ch in word.lower() if ch in RU_VOWELS)
    return max(n, 1)


HY_VOWELS = set("աեէըիօ")  # ո and ու handled below; և counts as one

def syllables_hy(word: str) -> int:
    """Vowel-letter count; 'ու' = one nucleus (u); ո = one; և = one.
    Misses unwritten cluster schwas -> systematic undercount (documented)."""
    w = word.lower()
    w = w.replace("ու", "U")  # digraph -> single marker
    n = 0
    for ch in w:
        if ch in HY_VOWELS or ch in ("U", "ո", "և"):
            n += 1
    return max(n, 1)


SYLL = {"es": syllables_es, "pt": syllables_pt, "fr": syllables_fr,
        "ru": syllables_ru, "hy": syllables_hy}


def syllable_count(text: str, lang: str) -> int:
    fn = SYLL[lang]
    return sum(fn(t) for t in tokens(text))


if __name__ == "__main__":
    # tiny self-checks
    assert word_count("¿Qué pasa? — dámelo, por favor.") == 5
    assert word_count("Je ne bois pas l'eau du robinet.") == 7
    assert word_count("Je ne bois pas l'eau du robinet.", split_clitics=True) == 8
    assert word_count("Это — тест, да.") == 3
    assert word_count("Սա փորձ է։") == 3
    assert syllables_es("dámelo") == 3
    assert syllables_es("ciudad") == 2
    assert syllables_ru("молоко") == 3
    assert syllables_fr("robinet") == 3
    assert syllables_fr("table") == 1
    print("counting.py self-checks passed")
