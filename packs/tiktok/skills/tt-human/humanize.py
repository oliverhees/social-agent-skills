#!/usr/bin/env python3
"""
humanize.py - entfernt den Maschinen-Fingerabdruck aus einem Entwurf (Deutsch + Englisch).

Drei Durchgaenge, in dieser Reihenfolge:

  1. UNSICHTBAR   loescht Zeichen, die keine Tastatur erzeugt: Zero-Width-Space,
                  Joiner, weiche Trennstriche, BOM, Unicode-Tag-Zeichen,
                  geschuetzte und schmale Leerzeichen.
  2. TYPOGRAFIE   Gedankenstrich (— und " – ") -> Komma, Halbgeviertstrich -> Bindestrich,
                  „deutsche“ und “englische” Anfuehrungszeichen -> gerade,
                  Ellipse -> drei Punkte, Bullet -> Bindestrich.
  3. LEXIKON      ersetzt KI-Floskeln aus slop.json durch normale Woerter -
                  nur Eintraege der erkannten Sprache (de/en). URLs bleiben unberuehrt.

Strukturelle Muster ("Nicht nur X, sondern auch Y", Dreier-Aufzaehlungen,
Engagement-Koeder, Plattform-Regeln aus platform.json) werden GEMELDET, nie
automatisch umgeschrieben. Satzbau umbauen braucht Urteilskraft.

Nutzung
  python3 humanize.py entwurf.txt --report
  python3 humanize.py entwurf.txt -o sauber.txt --report
  python3 humanize.py entwurf.txt --lang de --json
  pbpaste | python3 humanize.py - --report
"""

import argparse
import json
import re
import sys
import unicodedata

import os as _os, sys as _sys  # _HERE_PATH: Import funktioniert von überall
_sys.path.insert(0, _os.path.dirname(_os.path.abspath(__file__)))
from textlib import (LEX, PLATFORM, detect_lang, for_lang, load_lexicon,
                     load_platform, read_input, structures)

URL_RE = re.compile(r"https?://\S+|www\.\S+|\S+@\S+\.\S+")
SENT_RE = re.compile(r"[^.!?\n]+[.!?]*")


def _cp(spec):
    if "-" in spec:
        a, b = spec.split("-")
        return (int(a[2:], 16), int(b[2:], 16))
    return int(spec[2:], 16)


def protect_urls(text):
    found = []

    def stash(m):
        found.append(m.group(0))
        return f"\x00URL{len(found) - 1}\x00"

    return URL_RE.sub(stash, text), found


def restore_urls(text, found):
    for i, url in enumerate(found):
        text = text.replace(f"\x00URL{i}\x00", url)
    return text


def pass_invisible(text, lex):
    hits = []
    for entry in lex["invisible"]:
        cp = _cp(entry["cp"])
        if isinstance(cp, tuple):
            pattern = "[" + re.escape(chr(cp[0])) + "-" + re.escape(chr(cp[1])) + "]"
        else:
            pattern = re.escape(chr(cp))
        n = len(re.findall(pattern, text))
        if n:
            hits.append({"name": entry["cp"] + " " + entry["name"], "count": n,
                         "action": entry["action"]})
            text = re.sub(pattern, "" if entry["action"] == "delete" else " ", text)
    # Emoji brauchen ZWJ (U+200D) und VS16 - die oben geloeschten ZWJ zerlegen nur
    # zusammengesetzte Emoji, das ist akzeptiert. Alle uebrigen Cf-Zeichen sind unsichtbar.
    stray = [c for c in text if unicodedata.category(c) == "Cf" and c != "\x00"]
    if stray:
        hits.append({"name": "weitere unsichtbare Format-Zeichen", "count": len(stray),
                     "action": "delete"})
        text = "".join(c for c in text if unicodedata.category(c) != "Cf" or c == "\x00")
    return text, hits


def pass_typographic(text, lex):
    hits = []
    for entry in lex["typographic"]:
        ch = entry["from"]
        n = text.count(ch)
        if not n:
            continue
        hits.append({"name": f"{ch} {entry['name']}", "count": n,
                     "to": entry["to"].strip() or "(Leerzeichen)"})
        if ch == "—":
            text = re.sub(r"\s*—\s*", ", ", text)
        elif ch == "–":
            text = re.sub(r"(?<=\d)\s*–\s*(?=\d)", "-", text)   # 5–10 -> 5-10
            text = re.sub(r"\s+–\s+", ", ", text)               # deutscher Gedankenstrich
            text = text.replace("–", "-")
        else:
            text = text.replace(ch, entry["to"])
    text = re.sub(r",\s*([,.;:!?])", r"\1", text)
    text = re.sub(r",[ \t]*\n", "\n", text)
    text = re.sub(r"(?m)^,\s*", "", text)
    return text, hits


def _match_case(src, repl):
    if not repl:
        return repl
    if src.isupper() and len(src) > 1:
        return repl.upper()
    if src[0].isupper():
        return repl[0].upper() + repl[1:]
    return repl


def pass_lexical(text, lex, lang):
    hits = []
    entries = sorted(for_lang(lex["phrases"] + lex["words"], lang),
                     key=lambda e: len(e["find"]), reverse=True)
    for entry in entries:
        find = entry["find"]
        pattern = re.compile(r"(?<![\wÄÖÜäöüß])" + re.escape(find).replace(r"\ ", r"\s+")
                             + r"(?![\wÄÖÜäöüß])", re.IGNORECASE)
        found = pattern.findall(text)
        if not found:
            continue
        hits.append({"find": find, "replace": entry["replace"] or "(gelöscht)",
                     "count": len(found), "family": entry["family"]})
        def sub(m, repl=entry["replace"]):
            src = m.group(0)
            if lang == "de" and src[:1].isupper() and repl[:1].islower():
                # Deutsch: Nomen sind gross. Nur am Satzanfang wird das Ersatzwort gross.
                before = text[:m.start()].rstrip(" \t")
                if before and before[-1] not in ".!?:\n\"'":
                    return repl
            return _match_case(src, repl)
        text = pattern.sub(sub, text)
    text = re.sub(r"[ \t]{2,}", " ", text)
    text = re.sub(r"(?m)^[ \t]*([,.;:])\s*", "", text)
    text = re.sub(r"[ \t]+([,.;:!?])", r"\1", text)
    text = re.sub(r"(?m)^[ \t]+$", "", text)
    text = re.sub(r"\n{3,}", "\n\n", text)
    # Satzanfang nach Loeschung wieder gross schreiben.
    text = re.sub(r"(^|[.!?]\s+|\n)([a-zäöü])", lambda m: m.group(1) + m.group(2).upper(), text)
    text = re.sub(r",\s*(also|so|still|basically|in the end)\s*,\s*",
                  lambda m: ". " + m.group(1)[0].upper() + m.group(1)[1:] + ", ", text)
    return text, hits


def scan_structures(text, lex, platform, lang):
    flags = []
    for s in structures(lex, platform, lang):
        try:
            pattern = re.compile(s["regex"], re.MULTILINE)
        except re.error:
            continue
        found = pattern.findall(text)
        if found:
            flags.append({"name": s["name"], "count": len(found), "fix": s["fix"]})
    lens = [len(s.split()) for s in SENT_RE.findall(text) if len(s.split()) > 2]
    if len(lens) >= 4:
        mean = sum(lens) / len(lens)
        var = sum((n - mean) ** 2 for n in lens) / len(lens)
        cv = (var ** 0.5) / mean if mean else 0
        if cv < 0.35:
            flags.append({
                "name": f"Gleichförmige Satzlänge (Variation {cv:.2f})",
                "count": len(lens),
                "fix": "Einen Satz halbieren. Einen anderen lang laufen lassen. Maschinen schreiben gleichmäßig.",
            })
    return flags


def humanize(text, lex, platform=None, lang="auto"):
    platform = platform or {}
    if lang == "auto":
        lang = detect_lang(text)
    text, urls = protect_urls(text)
    text, inv = pass_invisible(text, lex)
    text, typo = pass_typographic(text, lex)
    text, lexi = pass_lexical(text, lex, lang)
    text = restore_urls(text, urls)
    return text.strip() + "\n", {
        "lang": lang,
        "invisible": inv,
        "typographic": typo,
        "lexical": lexi,
        "structures": scan_structures(text, lex, platform, lang),
    }


def render_report(report, out=sys.stderr):
    def head(title):
        print(f"\n{title}\n" + "-" * len(title), file=out)

    total = sum(h["count"] for k in ("invisible", "typographic", "lexical") for h in report[k])
    head(f"HUMANIZE-REPORT  (Sprache: {report['lang']})")
    print(f"{total} Maschinen-Artefakte entfernt, "
          f"{len(report['structures'])} Strukturmuster zum Umschreiben markiert", file=out)
    if report["invisible"]:
        head("1. UNSICHTBARE ZEICHEN")
        for h in report["invisible"]:
            print(f"  {h['count']:>3}x  {h['name']}  -> {h['action']}", file=out)
    if report["typographic"]:
        head("2. TYPOGRAFIE")
        for h in report["typographic"]:
            print(f"  {h['count']:>3}x  {h['name']}  -> {h['to']}", file=out)
    if report["lexical"]:
        head("3. KI-FLOSKELN")
        for h in report["lexical"]:
            print(f"  {h['count']:>3}x  {h['find']}  -> {h['replace']}   [{h['family']}]", file=out)
    if report["structures"]:
        head("4. STRUKTURMUSTER  (nicht automatisch - selbst umschreiben)")
        for h in report["structures"]:
            print(f"  {h['count']:>3}x  {h['name']}\n        {h['fix']}", file=out)
    if not any(report[k] for k in ("invisible", "typographic", "lexical", "structures")):
        head("SAUBER")
        print("  Nichts zu entfernen.", file=out)
    print("", file=out)


def main():
    ap = argparse.ArgumentParser(description="Maschinen-Fingerabdruck aus einem Entwurf entfernen.")
    ap.add_argument("input", nargs="?", default="-", help="Datei oder - fuer stdin")
    ap.add_argument("-o", "--out", help="bereinigten Text hierhin schreiben")
    ap.add_argument("--report", action="store_true", help="Aenderungen auf stderr ausgeben")
    ap.add_argument("--json", action="store_true", help="{text, report} als JSON")
    ap.add_argument("--lang", default="auto", choices=["auto", "de", "en"])
    ap.add_argument("--lexicon", default=LEX)
    ap.add_argument("--platform", default=PLATFORM)
    args = ap.parse_args()

    raw = read_input(args.input)
    clean, report = humanize(raw, load_lexicon(args.lexicon), load_platform(args.platform), args.lang)

    if args.json:
        print(json.dumps({"text": clean, "report": report}, indent=2, ensure_ascii=False))
        return
    if args.out:
        with open(args.out, "w", encoding="utf-8") as fh:
            fh.write(clean)
        print(f"geschrieben: {args.out}", file=sys.stderr)
    else:
        sys.stdout.write(clean)
    if args.report:
        render_report(report)


if __name__ == "__main__":
    main()
