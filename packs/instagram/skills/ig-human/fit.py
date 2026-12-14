#!/usr/bin/env python3
"""
fit.py - prueft, ob ein Text zur Plattform passt, BEVOR er rausgeht.

Liest platform.json im selben Ordner: Zeichenlimits je Feld, Idealbereich,
Hook-Laenge bis zur "mehr anzeigen"-Kante, Hashtag-Spanne, Link-Politik,
Emoji-Grenze und plattformspezifische Regeln (Regex mit Begruendung).

Jede Zeile ist OK, WARN oder FAIL. Exit-Code 0 nur ohne FAIL.

Nutzung
  python3 fit.py entwurf.txt --field post
  python3 fit.py titel.txt --field title
  python3 fit.py entwurf.txt --field caption --json
  python3 fit.py --fields            # zeigt alle Felder dieser Plattform
"""

import argparse
import json
import re
import sys

import os as _os, sys as _sys  # _HERE_PATH: Import funktioniert von überall
_sys.path.insert(0, _os.path.dirname(_os.path.abspath(__file__)))
from textlib import PLATFORM, load_platform, read_input

URL_RE = re.compile(r"https?://\S+|www\.\S+|\b[\w-]+\.(?:com|de|io|ai|net|org|ly|co|me|app|link)(?:/\S*)?\b", re.I)
HASHTAG_RE = re.compile(r"(?<!\w)#[\wÄÖÜäöüß]+")
MENTION_RE = re.compile(r"(?<!\w)@[\w.]+")
EMOJI_RE = re.compile("[\U0001F300-\U0001FAFF\U00002600-\U000027BF\U0001F000-\U0001F2FF]")


def x_length(text):
    """X zaehlt gewichtet: jede URL = 23, Zeichen ausserhalb Latin/Basis = 2."""
    n = 0
    stripped = URL_RE.sub("", text)
    n += 23 * len(URL_RE.findall(text))
    for c in stripped:
        cp = ord(c)
        light = (cp <= 0x10FF or 0x2000 <= cp <= 0x200D or 0x2010 <= cp <= 0x201F or 0x2032 <= cp <= 0x2037)
        n += 1 if light else 2
    return n


def length(text, mode):
    return x_length(text) if mode == "x" else len(text)


def check(text, platform, field):
    spec = platform["fields"][field]
    mode = platform.get("count_mode", "chars")
    body = text.strip()
    rows = []

    def add(level, label, detail):
        rows.append({"level": level, "check": label, "detail": detail})

    n = length(body, mode)
    mx = spec.get("max_chars")
    if mx:
        add("FAIL" if n > mx else "OK", "Länge", f"{n} / max {mx} Zeichen" + (" (X-gewichtet)" if mode == "x" else ""))
    lo_hi = spec.get("ideal")
    if lo_hi:
        lo, hi = lo_hi
        lvl = "OK" if lo <= n <= hi else "WARN"
        add(lvl, "Idealbereich", f"{n} Zeichen, Ziel {lo}-{hi}")
    mn = spec.get("min_chars")
    if mn and n < mn:
        add("WARN", "Mindestlänge", f"{n} < {mn} Zeichen")

    first = next((l for l in body.splitlines() if l.strip()), "")
    hk = spec.get("hook_max")
    if hk:
        add("OK" if len(first) <= hk else "WARN", "Hook / Zeile 1",
            f"{len(first)} Zeichen bis zur Abschneidekante ({hk})")

    tags = HASHTAG_RE.findall(body)
    hs = spec.get("hashtags")
    if hs is not None:
        lo, hi = hs
        lvl = "OK" if lo <= len(tags) <= hi else ("FAIL" if len(tags) > platform.get("hashtag_hard_max", 10**6) else "WARN")
        add(lvl, "Hashtags", f"{len(tags)} (Ziel {lo}-{hi})" + (f": {' '.join(tags[:8])}" if tags else ""))

    links = URL_RE.findall(body)
    pol = spec.get("links")
    if pol and links:
        msg = spec.get("links_msg", "")
        add({"ok": "OK", "warn": "WARN", "fail": "FAIL"}[pol], "Links", f"{len(links)} Link(s). {msg}".strip())
    elif pol:
        add("OK", "Links", "keine")

    em = len(EMOJI_RE.findall(body))
    emx = spec.get("emoji_max")
    if emx is not None:
        add("OK" if em <= emx else "WARN", "Emoji", f"{em} (max {emx})")

    mm = spec.get("mentions_max")
    if mm is not None:
        m = len(MENTION_RE.findall(body))
        add("OK" if m <= mm else "WARN", "Erwähnungen", f"{m} (max {mm})")

    lines = [l for l in body.splitlines()]
    lb = spec.get("max_line_len")
    if lb:
        long = [l for l in lines if len(l) > lb]
        add("OK" if not long else "WARN", "Absatzlänge", f"{len(long)} Zeile(n) über {lb} Zeichen")

    for rule in platform.get("rules", []):
        if rule.get("fields") and field not in rule["fields"]:
            continue
        try:
            hit = re.search(rule["regex"], body, (re.M if rule.get("case") else re.I | re.M))
        except re.error:
            continue
        if hit:
            add(rule.get("level", "WARN").upper(), rule["id"], f"\"{hit.group(0)[:40]}\" - {rule['msg']}")

    for req in spec.get("must_have", []):
        try:
            ok = re.search(req["regex"], body, re.I | re.M)
        except re.error:
            continue
        add("OK" if ok else req.get("level", "WARN").upper(), req["id"], req["msg"])

    worst = "FAIL" if any(r["level"] == "FAIL" for r in rows) else ("WARN" if any(r["level"] == "WARN" for r in rows) else "OK")
    return rows, worst


def main():
    ap = argparse.ArgumentParser(description="Plattform-Check fuer einen Entwurf.")
    ap.add_argument("input", nargs="?", default="-")
    ap.add_argument("--field", default=None, help="Feld aus platform.json, z.B. post, caption, title")
    ap.add_argument("--platform", default=PLATFORM)
    ap.add_argument("--json", action="store_true")
    ap.add_argument("--fields", action="store_true", help="verfuegbare Felder zeigen")
    args = ap.parse_args()

    platform = load_platform(args.platform)
    if not platform:
        sys.exit("platform.json fehlt.")
    if args.fields:
        for k, v in platform["fields"].items():
            print(f"  {k:<14} {v.get('label', '')}")
        return
    field = args.field or platform.get("default_field") or next(iter(platform["fields"]))
    if field not in platform["fields"]:
        sys.exit(f"Unbekanntes Feld '{field}'. Verfuegbar: {', '.join(platform['fields'])}")

    rows, worst = check(read_input(args.input), platform, field)
    if args.json:
        print(json.dumps({"platform": platform["platform"], "field": field, "verdict": worst, "checks": rows},
                         indent=2, ensure_ascii=False))
    else:
        title = f"PLATTFORM-CHECK  {platform['platform']}  ·  {field}"
        print("\n" + title + "\n" + "=" * max(len(title), 62))
        for r in rows:
            mark = {"OK": "  ok  ", "WARN": " WARN ", "FAIL": " FAIL "}[r["level"]]
            print(f" [{mark}] {r['check']:<20} {r['detail']}")
        print("-" * 62 + f"\n  ERGEBNIS: {worst}\n")
    sys.exit(1 if worst == "FAIL" else 0)


if __name__ == "__main__":
    main()
