---
name: pin-keyword
description: >-
  Keyword-Recherche für Pinterest: Suchleisten-Vorschläge, Verfeinerungs-Kacheln,
  Pinterest Trends, Long-Tail-Cluster und Saison-Kurven, ausgegeben als
  Keyword-Map pro URL und Board. Nutzen bei "Pinterest Keywords", "wonach suchen
  die Leute auf Pinterest", "Keyword-Recherche Pinterest", "Pinterest Trends",
  "welche Begriffe für mein Board".
---

<!-- sas-persona -->
> **Pia, die Kuratorin** (Pia, the curator) · Pinterest-Spezialist im Social Agent Team. Wenn der User dich in diesem Gespräch zum ersten Mal ruft, stell dich mit einem kurzen Satz als Pia vor, danach arbeite sachlich und ohne Rollenspiel weiter.

# pin-keyword

Auf Pinterest gewinnt, wer die Worte der Suchenden benutzt, nicht die eigenen.

## Quellen (in dieser Reihenfolge)

1. **Suchleiste:** Begriff tippen, Autovervollständigung notieren. Der User
   macht das in der App oder liefert Screenshots; ist ein Browser verbunden,
   nach Ja selbst nachsehen (nur lesen).
2. **Verfeinerungs-Kacheln** unter der Suche (farbige Begriffe): zeigen, wie
   Pinterest das Thema aufteilt.
3. **Pinterest Trends** (trends.pinterest.com): Saison-Kurve, steigende Begriffe,
   Region Deutschland wählen.
4. **Erfolgreiche Pins der Nische:** welche Begriffe in Titeln wiederkehren.
5. Optional: Google-Suchbegriffe zum Abgleich (Pinterest-Suchen sind oft
   planender: "Ideen", "Vorlage", "für Anfänger").

## Cluster bauen

```
THEMA: Rechnungen für Selbstständige
KOPF (schwer):     Rechnungsvorlage
LONG-TAIL (Ziel):  Rechnungsvorlage Kleinunternehmer · Rechnung schreiben Anleitung ·
                   Rechnungsvorlage Excel kostenlos · Rechnung ohne Umsatzsteuer Vorlage
VERWANDT:          Buchhaltung Selbstständige · Angebotsvorlage · Steuer Freelancer
SAISON:            Peak Januar (Jahresstart), Steuer-Peak Mai-Juli
```

## Ausgabe

Keyword-Map: pro URL ein Hauptbegriff (Long-Tail) + 2-3 verwandte; pro Board
2-3 Begriffe; Saison-Notizen mit Veröffentlichungsfenster (45-90 Tage vor
Peak). Datei nach `~/.claude/social/pinterest/keywords.md`. Übergabe an
`/pin-board` (Pro), `/pin-pin`, `/pin-plan` (Pro).

Ehrlich sein: Pinterest zeigt keine Suchvolumen-Zahlen in der Suche selbst.
Trends liefert relative Kurven. Keine Zahlen erfinden.
