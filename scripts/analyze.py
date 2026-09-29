"""Spoken information-rate analysis: recomputes every number in the report.

Inputs (all derived counts, no raw text):
  data/per_item.csv        words / words-with-clitics-split / syllables per item, 5 languages
  data/audio-chapters.csv  narration seconds + words + syllables for Mark 1-6, 5 languages
  data/literature.csv      published speech-rate figures (citations)
  data/provisional-wpm.json  the rough starting guesses used as a comparison scenario
  data/samples.json        two authored example passages with their translations

Outputs:
  results/summary.json      full tables (means and 95% bootstrap CIs)
  results/report-data.json  the compact data block embedded in index.html

Definitions
  verbosity(L)  = mean over items of words(L) / words(es)
  info-rate(L)  = mean over items of (words_es / wpm_es) / (words_L / wpm_L)
  Spanish = 1.00 by construction. Bootstrap: 10,000 resamples of items, fixed seed, independent of call order.
"""
import csv
import json
import random
import statistics
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from counting import word_count

ROOT = Path(__file__).parent.parent
DATA = ROOT / "data"
RESULTS = ROOT / "results"
LANGS = ["es", "pt", "fr", "ru", "hy"]
SOURCES = ["en", "zh", "fi", "ja", "tr"]
N_BOOT = 10_000
SEED = 20260814

# Published syllables/second figures converted to words/minute with the corpus
# syllables-per-word (see literature.csv for the citations).
PELLEGRINO_SYLL_SEC = {"es": 7.82, "fr": 7.18}   # Pellegrino, Coupe & Marsico 2011, read speech
BRADLOW_SYLL_SEC = {"es": 5.19, "pt": 4.69, "ru": 5.03}  # Bradlow 2019, read speech


def load_rows():
    rows = []
    with open(DATA / "per_item.csv", newline="") as f:
        for r in csv.DictReader(f):
            row = {k: (v if k in ("id", "set", "source", "register") else int(v))
                   for k, v in r.items()}
            rows.append(row)
    return rows


def load_audio():
    ch = {l: {} for l in LANGS}
    with open(DATA / "audio-chapters.csv", newline="") as f:
        for r in csv.DictReader(f):
            ch[r["language"]][int(r["chapter"])] = {
                "sec": float(r["seconds"]), "w": int(r["words"]), "syl": int(r["syllables"])}
    return ch


def mean_ci(vals):
    m = statistics.fmean(vals)
    if len(vals) < 3:
        return m, None, None
    rng = random.Random(SEED)  # fresh, fixed stream per call: results do not depend on call order
    boots = []
    n = len(vals)
    for _ in range(N_BOOT):
        s = [vals[rng.randrange(n)] for _ in range(n)]
        boots.append(statistics.fmean(s))
    boots.sort()
    return m, boots[int(0.025 * N_BOOT)], boots[int(0.975 * N_BOOT)]


def verbosity_table(rows, key="w"):
    out = {}
    for l in LANGS:
        vals = [r[f"{key}_{l}"] / r[f"{key}_es"] for r in rows]
        m, lo, hi = mean_ci(vals)
        out[l] = {"mean": m, "ci95": [lo, hi], "n": len(vals)}
    return out


def index_table(rows, wpm, key="w"):
    out = {}
    for l in LANGS:
        if wpm.get(l) is None or wpm.get("es") is None:
            out[l] = None
            continue
        vals = [(r[f"{key}_es"] / wpm["es"]) / (r[f"{key}_{l}"] / wpm[l]) for r in rows]
        m, lo, hi = mean_ci(vals)
        out[l] = {"mean": m, "ci95": [lo, hi], "n": len(vals)}
    return out


def build_scenarios(rows, audio):
    spw = {l: sum(r[f"syl_{l}"] for r in rows) / sum(r[f"w_{l}"] for r in rows) for l in LANGS}
    # measured narration rate: mean over the six chapters of words / minutes
    audio_wpm = {l: round(statistics.fmean(c["w"] / c["sec"] * 60 for c in audio[l].values()), 1)
                 for l in LANGS}
    audio_sylsec = {l: round(statistics.fmean(c["syl"] / c["sec"] for c in audio[l].values()), 2)
                    for l in LANGS}
    prov = json.loads((DATA / "provisional-wpm.json").read_text())
    prov = {l: prov[l] for l in LANGS}
    conv = lambda table: {l: (round(table[l] * 60 / spw[l], 1) if l in table else None) for l in LANGS}
    scen = {"provisional": prov, "audio_bible": audio_wpm,
            "literature_pellegrino": conv(PELLEGRINO_SYLL_SEC),
            "literature_bradlow": conv(BRADLOW_SYLL_SEC)}
    return scen, spw, audio_sylsec


def r4(x):
    return None if x is None else round(x, 4)


def compact(t):
    return {l: (None if t[l] is None else
                {"m": r4(t[l]["mean"]), "lo": r4(t[l]["ci95"][0]), "hi": r4(t[l]["ci95"][1])})
            for l in LANGS}


def main():
    RESULTS.mkdir(exist_ok=True)
    rows = load_rows()
    audio = load_audio()
    scenarios, spw, audio_sylsec = build_scenarios(rows, audio)
    print(f"{len(rows)} items: A={sum(r['set']=='A' for r in rows)} B={sum(r['set']=='B' for r in rows)}")

    subsets = {"A": [r for r in rows if r["set"] == "A"],
               "B": [r for r in rows if r["set"] == "B"],
               "combined": rows}
    for src in SOURCES + ["udhr", "bible"]:
        sub = [r for r in rows if r["source"] == src]
        if sub:
            subsets[f"src_{src}"] = sub
    for reg in sorted({r["register"] for r in rows}):
        subsets[f"reg_{reg}"] = [r for r in rows if r["register"] == reg]

    summary = {"n_items": len(rows), "scenarios": scenarios, "tables": {}}
    for name, sub in subsets.items():
        entry = {"n": len(sub),
                 "verbosity_words": verbosity_table(sub),
                 "verbosity_words_splitclitics": verbosity_table(sub, "wsplit"),
                 "verbosity_syllables": verbosity_table(sub, "syl"),
                 "index": {}}
        for sname, wpm in scenarios.items():
            entry["index"][sname] = index_table(sub, wpm)
        summary["tables"][name] = entry
    (RESULTS / "summary.json").write_text(json.dumps(summary, indent=1))

    T = summary["tables"]
    samples = []
    for s in json.loads((DATA / "samples.json").read_text()):
        wiki = None
        tr = {}
        for l in LANGS:
            w = word_count(s["translations"][l])
            tr[l] = {"text": s["translations"][l], "w": w,
                     "sec_audio": round(w / scenarios["audio_bible"][l] * 60, 1),
                     "sec_req": round(w / scenarios["provisional"][l] * 60, 1)}
        samples.append({"id": s["id"], "register": s["register"], "source_text": s["source_text"],
                        "origin_ref": wiki, "tr": tr})
    report = {
        "langs": LANGS,
        "n": {k: T[k]["n"] for k in ("A", "B", "combined")},
        "verbosity": {k: compact({l: T[k]["verbosity_words"][l] for l in LANGS}) for k in ("A", "B", "combined")},
        "verbosity_split": {k: compact(T[k]["verbosity_words_splitclitics"]) for k in ("A", "B", "combined")},
        "verbosity_syl": {k: compact(T[k]["verbosity_syllables"]) for k in ("A", "B", "combined")},
        "index": {sn: {k: compact(T[k]["index"][sn]) for k in ("A", "B", "combined")} for sn in scenarios},
        "per_source_verbosity": {k[4:]: {l: r4(T[k]["verbosity_words"][l]["mean"]) for l in LANGS}
                                 for k in T if k.startswith("src_")},
        "per_register_verbosity": {k[4:]: {l: r4(T[k]["verbosity_words"][l]["mean"]) for l in LANGS}
                                   for k in T if k.startswith("reg_")},
        "wpm": scenarios,
        "spw": {l: round(spw[l], 3) for l in LANGS},
        "audio_sylsec": audio_sylsec,
        "audio_chapters": {l: {str(n): {"sec": c["sec"], "w": c["w"]} for n, c in sorted(audio[l].items())}
                           for l in LANGS},
        # pure time measure: Spanish narration time / this language's, averaged over the six chapters
        "duration_index": {l: round(statistics.fmean(audio["es"][n]["sec"] / audio[l][n]["sec"]
                                                     for n in audio[l]), 3) for l in LANGS},
        "samples": samples,
    }
    (RESULTS / "report-data.json").write_text(json.dumps(report, indent=1, ensure_ascii=False))
    print("wrote results/summary.json, results/report-data.json")

    print("\nMeasured narration speed (words per minute, mean of Mark 1-6 chapters):")
    print("  " + "  ".join(f"{l} {scenarios['audio_bible'][l]}" for l in LANGS))
    print("\nInformation rate vs Spanish, measured speech rates (Set A + B, n=%d):" % T["combined"]["n"])
    for l in LANGS:
        e = T["combined"]["index"]["audio_bible"][l]
        print(f"  {l}: {e['mean']:.3f} [{e['ci95'][0]:.3f}, {e['ci95'][1]:.3f}]")
    print("\nWords needed vs Spanish (Set A / Set B / combined):")
    for l in LANGS:
        print(f"  {l}: " + " / ".join(f"{T[k]['verbosity_words'][l]['mean']:.3f}" for k in ("A", "B", "combined")))


if __name__ == "__main__":
    main()
