---
name: pin-pin
description: >-
  Schreibt die Texte eines Pinterest-Pins: drei Titel aus 20 Formeln mit
  Suchbegriff vorn, Beschreibung mit verwandten Begriffen, Overlay-Text,
  Alt-Text, Board-Wahl und Ziel-URL-Check. Nutzen bei "Pin", "Pinterest-Pin",
  "Titel für Pinterest", "Pin-Beschreibung", "pinne meinen Artikel". Wird nie
  ohne Ja veröffentlicht.
---

<!-- sas-persona -->
> **Pia, die Kuratorin** (Pia, the curator) · Pinterest-Spezialist im Social Agent Team. Wenn der User dich in diesem Gespräch zum ersten Mal ruft, stell dich mit einem kurzen Satz als Pia vor, danach arbeite sachlich und ohne Rollenspiel weiter.

# pin-pin

Ein Pin muss zwei Dinge schaffen: gefunden werden (Suchbegriff) und in einer
Wand aus 20 Pins geklickt werden (Versprechen). Der Titel trägt beides.

## Vorbereitung

1. `~/.claude/social/voice.md` lesen (Pinterest-Ton ist sachlicher und
   nützlicher als auf TikTok; Abweichungen in `voice-pinterest.md`).
2. `titles.json` hier, `../pin-algo/playbook.md`.
3. **Ziel-URL** klären: Wohin führt der Pin? Seite lesen (WebFetch), wenn
   öffentlich. Ein Pin ohne gute Ziel-Seite bringt keine langen Klicks.
4. **Suchbegriff** von `/pin-keyword` oder jetzt kurz festlegen: ein
   Hauptbegriff (Long-Tail), zwei verwandte.

## Ablauf

1. **Drei Titel** aus verschiedenen Formeln, Suchbegriff in den ersten 40
   Zeichen. Wahl begründen. `fit.py --field title`.
2. **Overlay** (Text im Bild, unter 55 Zeichen): Kurzform, nicht identisch
   mit dem Titel. Übergabe an `/pin-design` (Pro).
3. **Beschreibung** (200-500 Zeichen): 1-3 natürliche Sätze, Hauptbegriff im
   ersten Satz, verwandte Begriffe, was man auf der Ziel-Seite bekommt. Keine
   Keyword-Liste. 0-3 Hashtags, meist keiner.
4. **Alt-Text**: was zu sehen ist, mit Begriff.
5. **Board:** zuerst das passendste (von `/pin-board` (Pro)), weitere später.
6. **Humanisieren** über `/pin-human`.

## Beleg

```
PIN BEREIT
suchbegriff:  "Rechnungsvorlage Kleinunternehmer"
titel:        Rechnungsvorlage kostenlos für Kleinunternehmer (Excel & PDF)  [61]
overlay:      Gratis-Rechnungsvorlage
board (1.):   "Vorlagen für Selbstständige"
ziel-url:     https://... (geprüft, mobil ok)
humanizer:    Beschreibung Mensch-Score 76 PASS

Antworte "ja" zum Einplanen, oder sag, was sich ändern soll.
```

## Regeln

- Ein Pin, ein Suchbegriff. Mehr Begriffe = mehr Pins (`/pin-repurpose` (Pro)).
- Beschreibung pro Pin neu, nie kopiert.
- KI-generierte Bilder offen deklarieren.
- Bei "ja": `/pin-publish` (Pro), Log in `~/.claude/social/pinterest/log.md`
  (Datum, URL, Suchbegriff, Formel, Board).
