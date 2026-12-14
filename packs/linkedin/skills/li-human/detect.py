#!/usr/bin/env python3
"""
detect.py - Fuenf-Check-Panel: wie maschinengeschrieben wirkt ein Entwurf? (Deutsch + Englisch)

Was es ist:   fuenf lokale Heuristiken nach den Signalen, auf die oeffentliche
KI-Detektoren reagieren - Satzlaengen-Variation, Konkretheit, Floskel-Dichte,
typografischer Fingerabdruck und Stimme. Alles laeuft lokal. Nichts wird hochgeladen.

Was es NICHT ist:   GPTZero, Originality, Copyleaks, Winston oder Turnitin.
Es ruft keine dieser APIs auf und kann deren Urteil nicht versprechen. Es misst
dieselben Grundsignale. Das ist die ganze, ehrliche Behauptung.

Jeder Check liefert einen MENSCH-Score 0-100. Hoeher ist besser.
Gesamt = 60 % Mittelwert + 40 % schwaechster Check (ein Signal reicht einem Detektor).
PASS = Gesamt >= 70 und kein Check unter 55.

Nutzung
  python3 detect.py entwurf.txt
  python3 detect.py vorher.txt nachher.txt
  python3 detect.py entwurf.txt --lang de --json
"""

import argparse
import json
import os
import re
import statistics
import sys
import unicodedata

import os as _os, sys as _sys  # _HERE_PATH: Import funktioniert von überall
_sys.path.insert(0, _os.path.dirname(_os.path.abspath(__file__)))
from textlib import (LEX, PLATFORM, detect_lang, for_lang, load_lexicon,
                     load_platform, read_input, structures)

SENT_RE = re.compile(r"[^.!?\n]+[.!?]*")
WORD_RE = re.compile(r"[A-Za-zÄÖÜäöüß']+")

LANG = {
    "en": {
        "contractions": re.compile(r"\b\w+'(?:s|t|re|ve|ll|d|m)\b", re.I),
        "pronouns": re.compile(r"\b(i|me|my|mine|we|us|our|you|your)\b", re.I),
        "proper": re.compile(r"(?<![.!?]\s)(?<!^)\b[A-Z][a-z]{2,}\b", re.M),
        "spec_human": 6.0, "spec_machine": 0.5,
    },
    "de": {
        # Gesprochenes Deutsch: Verkuerzungen UND Modalpartikeln (halt, eben, ja, doch, mal ...).
        # KI-Deutsch hat fast keine Modalpartikeln. Das ist das staerkste deutsche Stimm-Signal.
        "contractions": re.compile(
            r"\b(?:\w+'s|gibt's|geht's|hab|hab's|nich|nen|'ne|ne|isses|haste|biste|kannste|"
            r"willste|weißte|gibts|gehts|halt|eben|ja|doch|mal|eh|schon|wohl|ziemlich|echt|krass|ehrlich)\b", re.I),
        "pronouns": re.compile(
            r"\b(ich|mich|mir|mein\w*|wir|uns|unser\w*|du|dich|dir|dein\w*|ihr|euch|euer\w*)\b", re.I),
        # Deutsch schreibt alle Nomen gross - darum zaehlen hier nur echte Konkret-Marker:
        # Woerter mit Ziffern/Binnenmajuskel, Akronyme, @Handles, Einheiten.
        "proper": re.compile(
            r"\b[A-ZÄÖÜ][a-zäöüß]+[A-Z]\w*\b|\b[A-ZÄÖÜ]{2,6}\b|@\w+|\b\w*\d\w*\b|"
            r"\b(?:Euro|Prozent|Stunden?|Minuten?|Sekunden?|Tage[n]?|Wochen?|Monate[n]?|Jahre[n]?|Kunden?|Mitarbeiter\w*)\b"),
        "spec_human": 5.0, "spec_machine": 0.5,
    },
}
NUMBERS = re.compile(r"\b\d[\d.,]*\s?%?|[$€£]\s?\d")


def clamp(n):
    return max(0.0, min(100.0, n))


def scale(value, human, machine):
    if human == machine:
        return 50.0
    return clamp((value - machine) / (human - machine) * 100)


def sentences(text):
    return [s.strip() for s in SENT_RE.findall(text) if len(s.split()) > 2]


def words(text):
    return WORD_RE.findall(text)


def check_burstiness(text, lang):
    lens = [len(s.split()) for s in sentences(text)]
    if len(lens) < 4:
        return 50.0, "zu kurz zum Beurteilen"
    mean = statistics.mean(lens)
    cv = statistics.pstdev(lens) / mean if mean else 0
    return scale(cv, human=0.70, machine=0.22), f"Variation {cv:.2f} über {len(lens)} Sätze (Ziel 0.55+)"


def check_specificity(text, lang):
    w = words(text)
    if len(w) < 25:
        return 50.0, "zu kurz zum Beurteilen"
    cfg = LANG[lang]
    hits = len(NUMBERS.findall(text)) + len(set(cfg["proper"].findall(text)))
    density = hits * 100 / len(w)
    score = scale(density, human=cfg["spec_human"], machine=cfg["spec_machine"])
    return score, f"{hits} Konkret-Marker, {density:.1f} pro 100 Wörter (Ziel 4+)"


def check_slop(text, lex, lang):
    w = words(text)
    if not w:
        return 50.0, "leer"
    hits, found = 0, []
    for entry in for_lang(lex["words"] + lex["phrases"], lang):
        pattern = re.compile(r"(?<![\wÄÖÜäöüß])" + re.escape(entry["find"]).replace(r"\ ", r"\s+")
                             + r"(?![\wÄÖÜäöüß])", re.I)
        n = len(pattern.findall(text))
        if n:
            hits += n
            found.append(entry["find"])
    density = hits * 100 / len(w)
    detail = f"{hits} Floskeln, {density:.1f} pro 100 Wörter"
    if found:
        detail += " (" + ", ".join(sorted(found)[:4]) + (", ..." if len(found) > 4 else "") + ")"
    return scale(density, human=0.0, machine=4.0), detail


def check_fingerprint(text, lang):
    invisible = sum(1 for c in text if unicodedata.category(c) == "Cf")
    em = text.count("—") + len(re.findall(r"\s–\s", text))
    curly = sum(text.count(c) for c in "‘’“”„‚«»")
    ellip = text.count("…")
    nbsp = sum(text.count(c) for c in "   ")
    total = invisible * 4 + em * 2 + curly + ellip + nbsp
    per1k = total * 1000 / max(len(text), 1)
    detail = (f"{invisible} unsichtbar, {em} Gedankenstrich, {curly} typogr. Anführungszeichen, "
              f"{ellip} Ellipse, {nbsp} geschütztes Leerzeichen")
    return scale(per1k, human=0.0, machine=12.0), detail


def check_voice(text, lex, platform, lang):
    w = words(text)
    if len(w) < 25:
        return 50.0, "zu kurz zum Beurteilen"
    cfg = LANG[lang]
    per100 = 100 / len(w)
    contractions = len(cfg["contractions"].findall(text)) * per100
    person = len(cfg["pronouns"].findall(text)) * per100
    tells, names = 0, []
    for s in structures(lex, platform, lang):
        try:
            n = len(re.compile(s["regex"], re.M).findall(text))
        except re.error:
            continue
        if n:
            tells += n
            names.append(s["id"])
    bullets = [len(b.split()) for b in re.findall(r"(?m)^\s*[-*•✅👉➡️]\s*(.+)$", text)]
    uniform = len(bullets) >= 3 and statistics.pstdev(bullets) < 1.6
    score = (scale(contractions, human=3.0, machine=0.0) * 0.35
             + scale(person, human=8.0, machine=1.0) * 0.35
             + clamp(100 - tells * 22) * 0.30)
    if uniform:
        score -= 12
        names.append("gleichlange-bullets")
    label = "Verkürzungen/Modalpartikeln" if lang == "de" else "contractions"
    detail = (f"{contractions:.1f} {label}, {person:.1f} Personalpronomen pro 100 Wörter, "
              f"{tells} Strukturmuster")
    if names:
        detail += " [" + ", ".join(names[:4]) + "]"
    return clamp(score), detail


CHECKS = ["BURSTINESS", "SPECIFICITY", "SLOP DENSITY", "FINGERPRINT", "VOICE"]


def run(text, lex, platform=None, lang="auto"):
    platform = platform or {}
    if lang == "auto":
        lang = detect_lang(text)
    r = {
        "BURSTINESS": check_burstiness(text, lang),
        "SPECIFICITY": check_specificity(text, lang),
        "SLOP DENSITY": check_slop(text, lex, lang),
        "FINGERPRINT": check_fingerprint(text, lang),
        "VOICE": check_voice(text, lex, platform, lang),
    }
    scores = [r[c][0] for c in CHECKS]
    overall = statistics.mean(scores) * 0.6 + min(scores) * 0.4
    verdict = "PASS" if overall >= 70 and min(scores) >= 55 else ("REVIEW" if overall >= 50 else "FLAGGED")
    return r, overall, verdict, lang


def bar(score, width=24):
    filled = round(score / 100 * width)
    return "#" * filled + "." * (width - filled)


def render(results, overall, verdict, lang, label=None, out=sys.stdout):
    title = f"KI-ERKENNUNGS-PANEL ({lang})" + (f"  -  {label}" if label else "")
    print("\n" + title, file=out)
    print("=" * max(len(title), 62), file=out)
    for name in CHECKS:
        score, detail = results[name]
        print(f"  {name:<13} {bar(score)} {score:5.1f}", file=out)
        print(f"  {'':<13} {detail}", file=out)
    print("-" * 62, file=out)
    print(f"  {'MENSCH-SCORE':<13} {bar(overall)} {overall:5.1f}   {verdict}", file=out)
    if verdict != "PASS":
        weakest = min(CHECKS, key=lambda c: results[c][0])
        print(f"\n  Schwächstes Signal: {weakest}. Das zuerst fixen.", file=out)
    print("", file=out)


def main():
    ap = argparse.ArgumentParser(description="Bewertet, wie maschinengeschrieben ein Entwurf wirkt.")
    ap.add_argument("input", nargs="?", default="-")
    ap.add_argument("compare", nargs="?", help="zweite Datei fuer vorher/nachher")
    ap.add_argument("--json", action="store_true")
    ap.add_argument("--lang", default="auto", choices=["auto", "de", "en"])
    ap.add_argument("--lexicon", default=LEX)
    ap.add_argument("--platform", default=PLATFORM)
    args = ap.parse_args()

    lex, platform = load_lexicon(args.lexicon), load_platform(args.platform)
    targets = [(args.input, read_input(args.input))]
    if args.compare:
        targets.append((args.compare, read_input(args.compare)))

    payload = []
    for name, text in targets:
        results, overall, verdict, lang = run(text, lex, platform, args.lang)
        payload.append({"source": name, "lang": lang,
                        "checks": {k: {"score": round(v[0], 1), "detail": v[1]} for k, v in results.items()},
                        "human_score": round(overall, 1), "verdict": verdict,
                        "_r": results, "_o": overall})

    if args.json:
        clean = [{k: v for k, v in p.items() if not k.startswith("_")} for p in payload]
        print(json.dumps(clean if args.compare else clean[0], indent=2, ensure_ascii=False))
    else:
        for p in payload:
            render(p["_r"], p["_o"], p["verdict"], p["lang"],
                   label=os.path.basename(p["source"]) if args.compare else None)
        if args.compare:
            a, b = payload
            print(f"  {a['human_score']:.1f} {a['verdict']}  ->  {b['human_score']:.1f} {b['verdict']}"
                  f"   ({b['human_score'] - a['human_score']:+.1f})\n")
    sys.exit(0 if payload[-1]["verdict"] == "PASS" else 1)


if __name__ == "__main__":
    main()
