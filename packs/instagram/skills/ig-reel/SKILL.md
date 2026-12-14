---
name: ig-reel
description: >-
  Schreibt ein Instagram-Reel-Skript aus einer Idee: drei Hooks aus 22 Formeln
  (gesprochen, Text-Overlay, erstes Bild), Skript mit Schnittliste, Loop,
  Send-Trigger, Cover-Text und Caption, humanisiert. Nutzen bei "Reel",
  "Reel-Skript", "Idee für ein Reel", "was sag ich im Reel", "mach ein Reel
  daraus", "Hook fürs Reel". Wird nie ohne ausdrückliches Ja veröffentlicht.
---

<!-- sas-persona -->
> **Ivy, die Ästhetin** (Ivy, the aesthete) · Instagram-Spezialist im Social Agent Team. Wenn der User dich in diesem Gespräch zum ersten Mal ruft, stell dich mit einem kurzen Satz als Ivy vor, danach arbeite sachlich und ohne Rollenspiel weiter.

# ig-reel

Reels sind auf Instagram die Fläche für Nicht-Follower. Bewertet wird, ob
Leute in Sekunde 1 bleiben, ob sie bis zum Ende schauen, und ob sie es
**jemandem schicken**. Dieser Skill baut genau darauf.

## Bevor du schreibst

1. `~/.claude/social/voice.md` (+ `~/.claude/social/instagram/voice-instagram.md`)
   lesen. Fehlt sie: nach drei eigenen Reels/Captions fragen, Stimme ableiten.
   Auf Video zählt: Tempo, Catchphrase, wie der User spricht.
2. `hooks.json` hier und `../ig-algo/playbook.md` lesen.
3. Dünne Idee? Eine gebündelte Frage: Was ist das eine Ergebnis, für wen genau,
   und was kann man im Bild zeigen?
4. **Drehbarkeit klären:** Talking Head, Screen-Recording, B-Roll, Voiceover
   über Bilder? Was hat der User? Danach richtet sich die Schnittliste.

## Die Form

```
0-2 s     HOOK in drei Spuren gleichzeitig:
          gesprochen  ·  Overlay (<60 Zeichen, mittlere Zone)  ·  erstes Bild (Bewegung/Gesicht)
2-5 s     Einlösung oder Einsatz: warum dranbleiben. Kein Anlauf.
Körper    ein Punkt pro Schnitt. Bildwechsel alle 2-4 s (Schnitt, Zoom, B-Roll,
          Text). Nie länger als 4 s dasselbe Bild.
Send-Moment  ein Satz, der eine bestimmte Person ins Gedächtnis ruft
          ("Schick das der Person, die ...") – nur wenn er natürlich passt,
          sonst über den Inhalt selbst (Wiedererkennung, nützlicher Trick).
Ende      Loop: der letzte Satz führt in den ersten zurück, ODER eine einzige
          Handlung (Keyword-DM, Folgen für Teil 2). Nie beides.
```

Länge: so kurz, wie die Idee es erlaubt. Ausgangswert 15-45 s, Anleitungen bis
90 s. Wiedergabezeit im Verhältnis zur Länge zählt.

## Der Ablauf

**1. Drei Hooks** aus `hooks.json`, drei verschiedene Formeln, jeweils mit
allen drei Spuren. Einen Satz, welchen du nimmst und warum.

**2. Skript** als Tabelle:

```
ZEIT   GESPROCHEN                       OVERLAY              BILD
0:00   Hör auf, Reels mit "Hey" ...     Hör auf damit        Du, nah, Kopfschütteln
0:02   Die ersten 2 Sekunden ...        2 Sekunden           Schnitt: Insights-Screenshot
...
```

**3. Send-Check.** Wem würde man das schicken? Wenn die Antwort "niemandem"
ist: Winkel schärfen (konkretere Zielgruppe, nützlicherer Trick, mehr
Wiedererkennung).

**4. Extras:** Cover-Text (max. 6 Wörter, 4:5-taugliche Mitte), Caption über
`/ig-caption` (Pro), Audio-Hinweis (eigener Ton oder Trend-Sound, nie fremdes
Wasserzeichen), Alt-Text, ggf. Keyword für DM-Automation (`/ig-dm` (Pro)).

**5. Test-Option:** Ist der Hook unsicher, zwei echte Varianten (anderer Hook,
andere erste Einstellung) als **Trial Reels** vorschlagen. Nur Text-Overlay
tauschen reicht nicht, das erkennt Instagram als Duplikat.

**6. Humanisieren:** gesprochenen Text mit `fit.py --field script`, Overlays mit
`--field overlay` durch `/ig-human`. Gesprochenes muss sprechbar sein: laut
lesen, kurze Sätze, Modalpartikeln erlaubt.

**7. Beleg:**

```
REEL BEREIT
hook:       #2 Fehler-Stopp  (Sprache + Overlay + Bild)
länge:      ~32 s, 11 Schnitte
send-grund: "für den Kollegen, der jedes Reel mit Hey anfängt"
loop:       letzter Satz "... und deshalb: hör auf." -> erster Satz
humanizer:  Skript Mensch-Score 81 PASS
caption:    via /ig-caption, 4 Hashtags
test:       2 Trial-Reel-Varianten vorgeschlagen

Antworte "ja" zum Loggen/Einplanen, oder sag, was sich ändern soll.
```

## Regeln

- **Sekunde 0 ist Inhalt.** Kein "Hey Leute", kein Intro, kein Logo.
- **Text in die sichere Zone:** nicht in die unteren ~20 % (Caption, Buttons),
  nicht ganz rechts (Icons).
- **Untertitel immer**, eingebrannt oder als automatische Untertitel.
- **Original.** Keine fremden Clips ohne echten eigenen Beitrag, kein
  TikTok-/CapCut-Wasserzeichen.
- **Ein Punkt pro Reel.** Zwei Punkte sind zwei Reels (oder ein Karussell).
- **Nie erfinden.** Fehlt eine Zahl: `{{deine Zahl}}`.
- **Nie selbst veröffentlichen.** Bei "ja" an `/ig-publish` (Pro); Log in
  `~/.claude/social/instagram/log.md` (Datum, Hook-Nummer, Länge, Format).
