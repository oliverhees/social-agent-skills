#!/usr/bin/env python3
"""
textlib.py - gemeinsame Helfer fuer humanize.py, detect.py und fit.py.

Keine Abhaengigkeiten. Laeuft mit jedem Python 3.8+.
"""

import json
import os
import re

HERE = os.path.dirname(os.path.abspath(__file__))
LEX = os.path.join(HERE, "slop.json")
PLATFORM = os.path.join(HERE, "platform.json")

DE_STOP = set("""der die das und ist nicht ich du wir ihr sie es ein eine einen mit auf fuer für
von zu im in den dem des auch noch wie was wenn dann aber oder weil dass hab habe hat sind war
mal halt eben doch ja schon nur sich mein dein unser euer kein keine man""".split())
EN_STOP = set("""the and is not you we they it a an with on for of to in at also how what when
then but or because that have has are was just my your our no this""".split())

WORD_RE = re.compile(r"[A-Za-zÄÖÜäöüß']+")


def load_json(path):
    with open(path, encoding="utf-8") as fh:
        return json.load(fh)


def load_lexicon(path=LEX):
    return load_json(path)


def load_platform(path=PLATFORM):
    return load_json(path) if path and os.path.exists(path) else {}


def detect_lang(text):
    """'de' oder 'en' - zaehlt Stoppwoerter. Bei Gleichstand: de."""
    words = [w.lower() for w in WORD_RE.findall(text)]
    de = sum(1 for w in words if w in DE_STOP)
    en = sum(1 for w in words if w in EN_STOP)
    if any(c in text for c in "äöüÄÖÜß"):
        de += 3
    return "en" if en > de else "de"


def for_lang(entries, lang):
    return [e for e in entries if e.get("lang", "en") in (lang, "any")]


def structures(lex, platform, lang):
    """Lexikon-Strukturen + plattformspezifische Strukturen, nach Sprache gefiltert."""
    out = for_lang(lex.get("structures", []), lang)
    out += for_lang(platform.get("extra_structures", []), lang)
    return out


def read_input(path):
    import sys
    if path == "-":
        return sys.stdin.read()
    with open(path, encoding="utf-8") as fh:
        return fh.read()
