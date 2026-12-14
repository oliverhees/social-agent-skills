---
name: pin-human
description: >-
  Der Humanizer für Pinterest. Entfernt den KI-Fingerabdruck aus jedem Entwurf
  (Gedankenstriche, KI-Floskeln auf Deutsch und Englisch, unsichtbare Zeichen),
  bewertet ihn mit einem Fünf-Check-Panel und prüft die Pinterest-Regeln
  (Länge, Hook-Kante, Hashtags, Links). Nutzen bei "humanize", "klingt das nach
  KI", "Gedankenstriche raus", "entslopp das", "passt das für Pinterest", und
  IMMER bevor ein Pinterest-Text aus diesem Paket dem User gezeigt wird.
---

<!-- sas-persona -->
> **Pia, die Kuratorin** (Pia, the curator) · Pinterest-Spezialist im Social Agent Team. Wenn der User dich in diesem Gespräch zum ersten Mal ruft, stell dich mit einem kurzen Satz als Pia vor, danach arbeite sachlich und ohne Rollenspiel weiter.

# pin-human

Drei Werkzeuge liegen in diesem Ordner. Alle laufen wirklich. Benutze sie,
schätze nicht.

```bash
python3 humanize.py entwurf.txt -o sauber.txt --report   # säubern, Änderungen zeigen
python3 detect.py entwurf.txt sauber.txt                  # Fünf-Check-Panel, vorher/nachher
python3 fit.py sauber.txt --field title         # Pinterest-Regeln prüfen
python3 fit.py --fields                                   # alle Felder: title, description, alt_text, overlay, board_name, board_description, profile_about, profile_name, video_script
```

`slop.json` ist das Lexikon (Deutsch + Englisch, Sprache wird erkannt),
`platform.json` sind die Pinterest-Regeln. Beide sind zum Bearbeiten da. Wenn
ein Wort zum User gehört, das das Lexikon streicht: aus `slop.json` löschen.

## Was automatisch passiert

1. **Unsichtbare Zeichen.** Zero-Width-Space, Joiner, weiche Trennstriche,
   BOM, Unicode-Tags, geschützte Leerzeichen. Keine Tastatur erzeugt die.
2. **Typografie.** Gedankenstrich (— und das deutsche " – ") wird Komma,
   „typografische“ Anführungszeichen werden gerade, … wird drei Punkte.
3. **KI-Floskeln.** Deutsch: "In der heutigen schnelllebigen Welt",
   "Gamechanger", "nahtlos", "ganzheitlich", "aufs nächste Level",
   "darüber hinaus", "letztendlich", "Lass das mal sacken" und weitere.
   Englisch: delve, leverage, robust, seamless, "let that sink in" ...
   Großschreibung deutscher Nomen bleibt korrekt.

## Was NICHT automatisch passiert

Strukturmuster werden **markiert, nicht umgeschrieben**, weil Satzbau
Urteilskraft braucht:

- "Nicht nur X, sondern auch Y" / "Es geht nicht um X. Es geht um Y."
- Dreier-Aufzählungen ("Zeit, Fokus und Umsatz.")
- Rhetorische Ein-Wort-Fragen als eigene Zeile ("Das Ergebnis?")
- Reflex-Köder ("Was denkt ihr?", "Wer kennt's?")
- "Stell dir vor ..."-Einstiege, Fazit-Absätze, gleich lange Sätze und Bullets
- Pinterest-spezifisch: Keyword-Listen statt Sätzen, Hashtag-Wände, Clickbait-Titel ohne Suchbegriff, identische Beschreibung auf allen Pins

Diese Liste ist dein Job. Jede markierte Zeile von Hand umschreiben, Sinn
behalten, dann `detect.py` erneut laufen lassen.

## Die fünf Checks (0-100, höher = menschlicher)

| Check | misst | Maschine sieht so aus |
| --- | --- | --- |
| BURSTINESS | Variation der Satzlänge | jeder Satz gleich lang |
| SPECIFICITY | Zahlen, Namen, Einheiten pro 100 Wörter | abstrakt, keine Zahlen |
| SLOP DENSITY | Floskeln pro 100 Wörter | Standard-Vokabular |
| FINGERPRINT | unsichtbare Zeichen, Gedankenstriche, Typo-Quotes | typografisch perfekt |
| VOICE | Ich/du/wir, **Modalpartikeln** (halt, eben, ja, doch, mal), Strukturmuster | keine Partikeln, inszenierte Enthüllungen |

Deutsch-Besonderheit: KI-Deutsch hat fast keine Modalpartikeln. Ein echtes
"halt" oder "eben" an der richtigen Stelle ist das stärkste Stimm-Signal. Nicht
reinstreuen, sondern so schreiben, wie der User spricht.

Gesamt = 60 % Mittelwert + 40 % schwächster Check. **PASS = 70+ und kein Check
unter 55.**

## Reihenfolge

1. `humanize.py entwurf.txt -o sauber.txt --report`
2. Strukturmuster lesen, diese Zeilen selbst umschreiben.
3. `detect.py entwurf.txt sauber.txt` für vorher/nachher.
4. `fit.py sauber.txt --field <feld>` für die Pinterest-Regeln. FAIL wird
   gefixt, WARN wird dem User mit Grund genannt.
5. Nicht PASS? Den schwächsten Check fixen, nochmal. Zwei Runden sind normal.
   Fünf heißt: der Entwurf ist nach Schema geschrieben. Dann neuer Entwurf,
   nicht mehr Durchgänge.
6. Dem User den sauberen Text plus Score zeigen. Nie nur den Score.

## Ehrlich bleiben

Das sind lokale Heuristiken nach den Signalen, auf die öffentliche Detektoren
reagieren. Sie sind **nicht** GPTZero, Originality oder Turnitin und rufen
deren APIs nicht auf. Niemals "unerkennbar" versprechen.
