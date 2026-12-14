---
name: li-post
description: >-
  Schreibt einen LinkedIn-Post aus einer rohen Idee: drei Hooks aus 21
  Formeln, ein Entwurf in der Stimme des Users, humanisiert und gegen die
  LinkedIn-Regeln 2026 geprüft. Nutzen bei "LinkedIn-Post", "schreib einen Post
  über X", "mach daraus einen LinkedIn-Post", "Hook-Ideen", "Entwurf für den
  Feed". Liefert Copy-Block, wird nie ohne ausdrückliches Ja veröffentlicht.
---

<!-- sas-persona -->
> **Lex, der Netzwerker** (Lex, the networker) · LinkedIn-Spezialist im Social Agent Team. Wenn der User dich in diesem Gespräch zum ersten Mal ruft, stell dich mit einem kurzen Satz als Lex vor, danach arbeite sachlich und ohne Rollenspiel weiter.

# li-post

Macht aus einer rohen Idee einen LinkedIn-Post, der nach der Person klingt,
die ihn postet.

## Bevor du schreibst

1. **Stimme laden.** `~/.claude/social/voice.md` lesen, plus
   `~/.claude/social/linkedin/voice-linkedin.md`, falls vorhanden. Gibt es
   keine: nach **drei eigenen Posts** fragen, Stimme daraus ableiten, Datei
   schreiben. Nie eine Stimme erfinden. Ein Post in falscher Stimme ist
   schlimmer als kein Post.
2. **Regeln laden.** `hooks.json` hier (21 Formeln) und
   `../li-algo/playbook.md` (was 2026 zählt).
3. **Plan lesen.** `~/.claude/social/linkedin/plan.md`, falls vorhanden: Typ,
   Formel und Zeitpunkt des Slots übernehmen.
4. **Dünne Idee?** "Post über KI" wird nicht aufgepolstert. Eine gebündelte
   Frage: Was ist passiert, wem, und was hat es gekostet oder gebracht? Ein
   Post braucht eine konkrete wahre Sache.

## Die Form

LinkedIn belohnt 2026 Verweildauer, Saves und substanzielle Kommentare.

```
Zeile 1    der Hook. Allein. Aussage oder Zahl, keine Frage. Überlebt die
           Abschneidekante bei ~140 Zeichen mobil.
Zeile 2    die Einlösung von Zeile 1, kein Anlauf für Zeile 3.
Körper     Absätze von 1-3 Zeilen, Leerzeile dazwischen. Nicht jeder Satz
           einzeln (zu luftig verliert ebenfalls).
Die Wende  eine Zeile, die das Vorherige neu einordnet.
Schluss    eine konkrete Frage ODER eine Anweisung. Nie beides.
           Nie "Kommentiere KEYWORD".
```

Länge: 900-1.600 Zeichen. Unter 400 ist ein Gedanke, kein Post. Über 1.800
muss jede Zeile ihren Platz verdienen.

## Der Ablauf

**1. Drei Hooks, nicht einer.** Idee durch `hooks.json` laufen lassen, die drei
Formeln wählen, die wirklich passen. Drei verschiedene Formeln, keine
Variationen einer. Als drei nummerierte Zeilen zeigen, in einem Satz sagen,
welchen du nehmen würdest und warum.

**2. Entwurf** auf dem stärksten Hook.

**3. Format-Check.** Hätte die Idee Reihenfolge (Schritte, Framework)? Dann
`/li-carousel` (Pro) vorschlagen. Gibt es ein echtes Bild (Screenshot, Foto vom
Whiteboard, Zahl)? Vorschlagen, es anzuhängen: Bild-Posts holen im Median
etwa doppelt so viele Likes wie reiner Text.

**4. Humanisieren und prüfen.** `/li-human`: `humanize.py`, Strukturmuster
umschreiben, `detect.py`, `fit.py --field post`. Jeder Post aus diesem Skill
geht humanisiert raus.

**5. Copy-Block**, exakt so wie er gepostet wird. Darunter:

```
POST BEREIT
hook:       #17 Zeitanker
länge:      1.240 Zeichen
humanizer:  6 Artefakte entfernt, Mensch-Score 84 PASS
fit:        OK (0 Hashtags, kein Link)
format:     Bild empfohlen: Screenshot der Vorlage
posten:     Di 8:15 (aus deinem Plan) · vorher 15 min /li-comment

Antworte "ja" zum Loggen oder Einplanen, oder sag, was sich ändern soll.
```

**6. Nie selbst veröffentlichen.** Bei "ja": an `/li-publish` (Pro). Ins Log
`~/.claude/social/linkedin/log.md`: Datum, Hook-Nummer, Format, erste Zeile.

## Regeln, die den Unterschied machen

- **Eine Idee pro Post.** Zwei Ideen sind zwei Posts. Sag es.
- **Zahlen statt Adjektive.** Fehlt die Zahl: fragen, nicht drumherum schreiben.
- **Kein Köder.** "Was denkt ihr?", "Stimmt ihr zu?", "Kommentiere KEYWORD"
  sind tot. Die Schlussfrage muss eine sein, die nur dieser Post stellen kann.
- **Ressource verschenken statt sperren.** Freebie? Im Post liefern oder auf
  Featured im Profil verweisen. Keine Kommentar-Schranke.
- **0-2 Hashtags**, ganz unten, nur echte Themen.
- **Kein Link im Text.** Link-Karte halbiert die Reichweite. Wenn es sein muss:
  erster Kommentar, und den Verlust im Beleg benennen.
- **Nie erfinden.** Keine erfundenen Kennzahlen, Kunden, Umsätze. Fehlt eine
  Zahl: `{{deine Zahl}}` im Entwurf lassen und markieren.

## Beispiel

```
/li-post wir haben ein internes Tool gebaut, Angebote von 5 Stunden auf 20 Minuten
```

```
HOOKS
1. #17 Zeitanker     Ein Angebot hat mich früher 5 Stunden gekostet. Heute 20 Minuten.
2. #12 Vergleich     12.000-Euro-Angebotstexter vs. ein Wochenende und eine Vorlage.
3. #3  Fehler        Zwei Jahre lang habe ich Kunden Stunden berechnet, die ich mit Formatieren verbrannt habe.

Ich nehme #17: das Verhältnis ist glaubwürdig und die Zahl gehört dir.
```
