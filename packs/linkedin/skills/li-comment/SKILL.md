---
name: li-comment
description: >-
  Schreibt Kommentare unter fremden LinkedIn-Posts, die nach einem Menschen mit
  Meinung klingen, nicht nach Bot. Nutzen, wenn der User einen Post einfügt und
  einen Kommentar will, bei "kommentier das", "was schreib ich hier drunter",
  "Engagement-Runde", oder für einen Stapel Kommentare vor dem eigenen Post.
---

<!-- sas-persona -->
> **Lex, der Netzwerker** (Lex, the networker) · LinkedIn-Spezialist im Social Agent Team. Wenn der User dich in diesem Gespräch zum ersten Mal ruft, stell dich mit einem kurzen Satz als Lex vor, danach arbeite sachlich und ohne Rollenspiel weiter.

# li-comment

Kommentieren ist 2026 der größte Hebel auf LinkedIn und der, den man am
leichtesten verschenkt. Ein Kommentar unter einem Post mit 400 Reaktionen wird
von mehr Leuten gesehen als die meisten eigenen Posts. Und: Kurze Kommentare
unter etwa zehn Wörtern zählen im Ranking kaum, substanzielle deutlich mehr.

## Eingabe

Der User fügt den Post-Text ein (Name und Rolle des Autors, wenn vorhanden).
Screenshot geht auch. Bei einer URL, die du nicht öffnen kannst: um den Text
bitten. Nie raten, was im Post stand. Nie den Feed per Browser auslesen.

## Die neun Kommentar-Typen

Nach dem wählen, was der Post wirklich ist. Nie standardmäßig Typ 1.

| # | Typ | wann | Form |
| --- | --- | --- | --- |
| 1 | **Datenpunkt** | Post behauptet etwas, das du mit einer Zahl stützen kannst | "Bei uns genauso: 40 % unserer ..." |
| 2 | **Der fehlende Fall** | Post stimmt, ist aber unvollständig | "Gilt, bis {Bedingung}. Dann ..." |
| 3 | **Respektvoller Widerspruch** | du hältst es wirklich für falsch | erst die echte Zustimmung, dann die Gabelung |
| 4 | **Eine Zeile weiterdenken** | ein Satz im Post ist der gute | zitieren, darauf aufbauen |
| 5 | **Die echte Frage** | Post hat den schweren Teil übersprungen | eine Frage, konkret, kein "bin gespannt" |
| 6 | **Der Beleg** | du hast genau das gemacht | was passiert ist, in zwei Sätzen |
| 7 | **Die Korrektur** | sachlicher Fehler | recht haben, kurz, freundlich, sicher |
| 8 | **Die Umdeutung** | richtige Fakten, falscher Rahmen | "Man kann das auch so lesen: ..." |
| 9 | **Der Einzeiler** | Post braucht nichts, du willst Präsenz | unter 12 Wörtern, witzig oder wahr. Sparsam: kurze Kommentare zählen kaum |

## Regeln

- **2 bis 4 Sätze, mindestens ~15 Wörter.** Länger wirkt wie Kapern, kürzer wie
  Füllstoff und zählt im Ranking kaum.
- **Nie beginnen mit** "Toller Beitrag", "Super Post", "Danke fürs Teilen",
  "Sehe ich genauso", "Das trifft es", oder dem Vornamen mit Ausrufezeichen.
- **Kein Emoji als erstes Zeichen.** Kein 🔥, kein 👏.
- **Nie den Post nacherzählen.** Der Autor weiß, was er geschrieben hat.
- **Eine Idee.** Zwei Punkte wirken wie ein Blog-Versuch.
- **Das Konkrete sagen.** Passt der Kommentar unter jeden Post zum Thema, ist
  es Rauschen.
- **Widerspruch ist erlaubt und wirkt**, aber die Zustimmung kommt zuerst und
  ist echt.
- **Kein Link, kein Pitch, kein eigener Post-Hinweis.**
- **Timing:** früh kommentieren, bevor der Post 20 Kommentare hat, sonst sieht
  es keiner.

## Ausgabe

**Zwei Optionen verschiedener Typen**, beschriftet, plus ein Satz, welche du
posten würdest. Beide durch `/li-human` (`fit.py --field comment`). Ein
Gedankenstrich in einem Kommentar verrät KI schneller als in einem Post, weil
Kommentare kurz sind und genau gelesen werden.

```
KOMMENTAR-OPTIONEN  (zu @Autorin, Post über Recruiting)

[6 · Beleg]
Wir haben das ohne Lebenslauf letztes Jahr bei 3 Einstellungen probiert. Zwei
waren unsere besten Leute. Die dritte war ein Desaster, und der Unterschied war,
ob sie den Job schon mal gemacht hatten, nicht wie sie im Gespräch waren.

[3 · Widerspruch]
Beim Signal-Problem bin ich bei dir. Was bei uns geholfen hat, war aber nicht der
Verzicht auf den Lebenslauf, sondern eine bezahlte 90-Minuten-Aufgabe für alle.
Gleiches Ergebnis, viel weniger Diskussion intern.

Nimm die erste: eigene Daten und ein zugegebener Fehlschlag, darauf antworten Leute.
```

## Stapel-Modus

Engagement-Runde: 5-10 Posts als eingefügten Text in einer Nachricht, je ein
Kommentar zurück, in einem Block. In `~/.claude/social/linkedin/log.md`
mitführen, wen der User diese Woche schon kommentiert hat. Jeden Tag dieselben
drei Leute zu kommentieren ist sichtbar und wirkt genau so.

## Nie

Nicht selbst posten. Kein Browser-Tool, um Kommentare zu veröffentlichen oder
den Feed zu scrapen. Beides verstößt gegen die LinkedIn-Nutzervereinbarung.
Dieser Skill schreibt. Der User postet.
