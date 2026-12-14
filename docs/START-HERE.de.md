# Hier starten — Social Agent Skills in 15 Minuten

Jeder Schritt endet mit **Fertig, wenn**. Ist ein Schritt nicht fertig, nicht weitermachen.

## 1. Installieren
Den Install-Prompt aus der README in Claude Code einfügen, oder `bash install.sh`.
**Fertig, wenn:** `ls ~/.claude/skills` Ordner wie `li-post`, `ig-reel`, `x-post` zeigt.

## 2. Testen
`bash tests/smoke.sh`
**Fertig, wenn:** die letzte Zeile `0 failed` sagt.

## 3. Deine Stimme (der wichtige Teil)
`~/.claude/social/voice.md` öffnen. Ausfüllen: für wen du schreibst, drei eigene Posts,
Wörter, die du benutzt und nie benutzt, echte Zahlen, die du nennen darfst.
Abkürzung: drei eigene Posts in Claude einfügen: "Schreib meine voice.md daraus".
**Fertig, wenn:** im Abschnitt "Belege" mindestens zwei echte Zahlen stehen.

## 4. Erster Post
`/li-post <eine Sache, die diese Woche wirklich passiert ist>` (oder `/ig-reel`, `/tt-script` …)
**Fertig, wenn:** du 3 Hooks, einen Entwurf und einen Beleg mit Mensch-Score siehst.

## 5. Beliebigen Text prüfen
`/li-human` und einen Text einfügen, den du früher mit KI geschrieben hast.
**Fertig, wenn:** du den Vorher/Nachher-Score siehst und weißt, welche Zeilen du umschreibst.

## Typische Stolperfallen
- **Keine voice.md** → alles klingt wie alle anderen.
- **Dünne Idee** ("Post über KI") → der Skill stellt eine Frage. Antworte mit etwas Echtem.
- **Fehlende Zahlen** → Entwürfe enthalten `{{deine Zahl}}`. Die Skills erfinden nie eine.
