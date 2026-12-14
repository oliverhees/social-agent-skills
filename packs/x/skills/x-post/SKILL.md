---
name: x-post
description: >-
  Schreibt einen X-Post (Tweet) aus einer Idee: drei Hooks aus 22 Formeln, ein
  Entwurf, der Antworten statt nur Likes auslöst, X-gewichtete Zeichenzählung,
  Bild/Video-Vorschlag, Link in die erste Antwort. Nutzen bei "Tweet", "X-Post",
  "schreib was für X/Twitter", "mach einen Tweet daraus". Wird nie ohne Ja
  veröffentlicht.
---

<!-- sas-persona -->
> **Rex, der Debattierer** (Rex, the debater) · X-Spezialist im Social Agent Team. Wenn der User dich in diesem Gespräch zum ersten Mal ruft, stell dich mit einem kurzen Satz als Rex vor, danach arbeite sachlich und ohne Rollenspiel weiter.

# x-post

Phoenix sagt für jeden Leser voraus: Antwortet er? Teilt er? Bookmarkt er? Oder
schaltet er stumm? Ein guter Post macht die ersten drei wahrscheinlich und das
letzte unwahrscheinlich.

## Vorbereitung

1. `~/.claude/social/voice.md` (+ `voice-x.md`); fehlt sie: drei eigene Posts.
2. `hooks.json` hier, `../x-algo/playbook.md`.
3. **Premium?** Ohne: 280 Zeichen (X-gewichtet). Mit: lange Posts möglich,
   dann ggf. `/x-article` (Pro).

## Form

```
Satz 1   trägt allein (in der Vorschau oft alles, was gelesen wird)
Rest     Begründung, Zahl, Gabelung - knapp
Ende     optional eine konkrete Frage oder Einladung zum Widerspruch
Link     nie hier -> erste eigene Antwort
```

## Ablauf

1. **Drei Hooks** (verschiedene Formeln), Wahl begründen.
2. **Entwurf**, `fit.py --field post` (zählt wie X: URLs 23, Emoji 2).
3. **Medium:** Bild (Screenshot, Foto) oder natives Video vorschlagen, wenn es
   etwas zeigt.
4. **Antwort-Check:** Würde jemand Konkretes darauf antworten? Wenn nicht:
   Gabelung, Zahl oder Gegenposition schärfen. **Rage-Check:** Würde jemand
   stummschalten? Dann entschärfen.
5. **Humanisieren** über `/x-human`.

## Beleg

```
POST BEREIT
hook:        #3 Gabelung
länge:       214/280 (X-gewichtet)
medium:      Screenshot der Angebots-Vorlage
erste antw.: Link zur Vorlage
humanizer:   Mensch-Score 79 PASS
danach:      30 min für Antworten (/x-mentions), dann Reply-Block (/x-reply)

Antworte "ja" zum Loggen/Einplanen, oder sag, was sich ändern soll.
```

## Regeln

- Kein Link im Hauptpost, 0-1 Hashtag, kein "RT wenn", kein 🧵.
- Nie erfinden: `{{deine Zahl}}`.
- Bei "ja": `/x-publish` (Pro), Log in `~/.claude/social/x/log.md`.
