<div align="center">

**✨ STATUS: v1.0 · STAND: DEZEMBER 2026**

![Social Agent Skills — sieben Social-Media-Spezialisten für deinen KI-Agenten](docs/assets/social-agent-skills-release.de.png)

# 📣 Social Agent Skills

**Sieben Kanal-Spezialisten für deinen KI-Agenten. Eine Stimme. Null KI-Slop.**

<p align="center">
  <a href="#-lizenz"><img src="https://img.shields.io/badge/License-MIT-8B5CF6" alt="License" /></a>
  <img src="https://img.shields.io/badge/Agent%20Skills-Claude%20Code%20%7C%20Codex%20%7C%20Gemini%20%7C%20Copilot-8B5CF6" alt="Agent Skills" />
  <img src="https://img.shields.io/badge/Skills-28-8B5CF6" alt="28 skills" />
  <img src="https://img.shields.io/badge/Kan%C3%A4le-7-22D3EE" alt="7 channels" />
  <img src="https://img.shields.io/badge/Humanizer-DE%20%2B%20EN-22D3EE" alt="Humanizer DE+EN" />
  <a href="https://github.com/oliverhees/social-agent-skills/actions/workflows/tests.yml"><img src="https://github.com/oliverhees/social-agent-skills/actions/workflows/tests.yml/badge.svg" alt="Tests" /></a>
  <a href="https://aiianer.de"><img src="https://img.shields.io/badge/Community-AIIANER-black" alt="AIIANER Community" /></a>
</p>

[🇬🇧 English](README.md) · **🇩🇪 Deutsch**

[Installation](#-installation) · [Benutzen](#-benutzen) · [Was drin ist](#-was-drin-ist) · [Humanizer](#-der-humanizer) · [Algorithmus 2026](#-algorithmus-2026-auf-einen-blick) · [Free vs Pro](#-free-vs-pro) · [Lizenz](#-lizenz)

**🌐 [Website & Gratis-Kurs](https://social-agent-skills.com/)** · **🔒 [Pro holen](https://social-agent-skills.com/#preis)**

</div>

---

## Was ist das?

Social Agent Skills sind **28 Agent-Skills in 7 Paketen** — ein
Spezialist pro Kanal: **LinkedIn, Instagram, TikTok, YouTube Shorts, Facebook, Pinterest
und X**. Jedes Paket kennt die Ranking-Signale, Formate, Limits und Fallen seiner
Plattform (Stand 2026), schreibt in **deiner** Stimme und schickt jeden Entwurf durch
einen Humanizer, der wirklich Code ausführt, bevor du ihn siehst.

**Nichts wird veröffentlicht, bevor du Ja sagst.** Die Skills schreiben. Du postest —
oder nach deinem ausdrücklichen Ja plant `/<präfix>-publish` es über einen offiziellen
API-Partner wie [Zernio](https://zernio.com) ein. (Publish ist Teil von Pro.)

**Teil des AIIANER-Universums.** Die Idee stammt aus
[Jakeschincariol/linkedin-agent-skill](https://github.com/Jakeschincariol/linkedin-agent-skill)
(MIT) — hier übertragen auf sieben Plattformen, mit deutschem Humanizer,
Plattform-Check und Algorithmus-Playbooks mit Quellen.

## Warum?

> Jede Plattform hat ihren eigenen Algorithmus. Ein generisches "schreib mir einen Post" liegt auf allen sieben falsch.

LinkedIn bestraft Link-Karten und Kommentar-Keyword-Köder. Instagram deckelt Hashtags hart
bei fünf und belohnt DM-Weiterleitungen. TikTok und Pinterest sind Suchmaschinen. YouTube
Shorts filtert nach Wegwischen in den ersten zwei Sekunden. X bewertet Antworten mit einem
LLM. Ein Modell, das das nicht weiß, schreibt Slop — und Slop wird inzwischen messbar
zurückgestuft. Dieses Repo ist das fehlende Wissen, verpackt als Skills.

## 🤖 Das Team

| Kanal | Spezialist | Erster Befehl |
| --- | --- | --- |
| LinkedIn | **Lex**, der Netzwerker | `/li-post` |
| Instagram | **Ivy**, die Ästhetin | `/ig-reel` |
| TikTok | **Taz**, der Trendjäger | `/tt-script` |
| YouTube Shorts | **Ray**, der Regisseur | `/ys-script` |
| Facebook | **Fin**, der Gastgeber | `/fb-post` |
| Pinterest | **Pia**, die Kuratorin | `/pin-pin` |
| X | **Rex**, der Debattierer | `/x-post` |

**Läuft nicht nur in Claude Code.** Die Skills folgen dem offenen Agent-Skills-Standard (`SKILL.md`) und laufen auch in OpenAI Codex, Gemini CLI, GitHub Copilot, Cursor und weiteren Agenten:

```bash
bash install.sh --agent claude    # ~/.claude/skills (Standard)
bash install.sh --agent codex     # ~/.codex/skills
bash install.sh --agent gemini    # ~/.gemini/skills
bash install.sh --agent copilot   # ~/.copilot/skills
bash install.sh --agent agents    # ~/.agents/skills (Cursor und andere)
```

## ✨ Was drin ist

| Kanal | Skills |
| --- | --- |
| 💼 **LinkedIn** (4) | `/li-algo` · `/li-comment` · `/li-human` · `/li-post` |
| 📸 **Instagram** (4) | `/ig-algo` · `/ig-comment` · `/ig-human` · `/ig-reel` |
| 🎵 **TikTok** (4) | `/tt-algo` · `/tt-comment` · `/tt-human` · `/tt-script` |
| ▶️ **YouTube Shorts** (4) | `/ys-algo` · `/ys-comment` · `/ys-human` · `/ys-script` |
| 👥 **Facebook** (4) | `/fb-algo` · `/fb-comment` · `/fb-human` · `/fb-post` |
| 📌 **Pinterest** (4) | `/pin-algo` · `/pin-human` · `/pin-keyword` · `/pin-pin` |
| ✖️ **X (Twitter)** (4) | `/x-algo` · `/x-human` · `/x-post` · `/x-reply` |

## 🧠 Der Humanizer

Jedes Paket bringt `/<präfix>-human` mit: drei Python-Skripte ohne Abhängigkeiten, lokal.
Nichts wird hochgeladen.

```bash
python3 humanize.py entwurf.txt -o sauber.txt --report   # Fingerabdruck entfernen
python3 detect.py entwurf.txt sauber.txt                  # 5-Check-Panel, vorher/nachher
python3 fit.py sauber.txt --field post                    # Plattform-Regeln
```

- **Unsichtbare Zeichen** raus (Zero-Width, BOM, Tags, geschützte Leerzeichen).
- **Typografie:** Gedankenstriche (— und " – ") zu Kommas, Anführungszeichen gerade.
- **Lexikon:** 223 Floskeln, **110 davon deutsch** ("In der heutigen schnelllebigen Welt",
  "Gamechanger", "nahtlos", "aufs nächste Level" …). Sprache wird erkannt,
  Großschreibung deutscher Nomen bleibt korrekt.
- **Markiert statt umgeschrieben:** "Nicht nur X, sondern auch Y", Dreier-Listen,
  "Das Ergebnis?"-Zeilen, Engagement-Köder, plus die Fallen jeder Plattform.
- **5 Checks:** Burstiness, Konkretheit, Floskel-Dichte, Fingerabdruck, Stimme. Auf
  Deutsch zählt die Stimme auch Modalpartikeln (halt, eben, ja, doch, mal) — KI-Deutsch
  hat fast keine.
- **`fit.py`** prüft Länge, Abschneidekante, Hashtags, Links und Plattform-Fallen. Auf X
  zählt es Zeichen wie X (URL = 23, Emoji = 2).

Ehrlich: lokale Heuristiken nach den Signalen öffentlicher Detektoren. Nicht GPTZero,
nicht Originality, kein "unerkennbar"-Versprechen.

## 📊 Algorithmus 2026 auf einen Blick

- 💼 **LinkedIn:** "Kommentiere KEYWORD" fiel am 27.07.2026 von +10 % auf **-47 %** unter den Autor-Schnitt. Eine Link-Karte halbiert die Reichweite.
- 📸 **Instagram:** Mosseris drei Signale: Wiedergabezeit, Likes pro Reichweite, **Sends pro Reichweite**. Seit Dez 2025 hart **5 Hashtags**.
- 🎵 **TikTok:** Wiedergabezeit **pro Impression** statt Views. Creator Rewards nur für Originale **über 1 Minute**.
- ▶️ **YouTube Shorts:** "Angesehen vs. weggewischt" ist der erste Filter. An jeden Short ein **Related Video** hängen.
- 👥 **Facebook:** Originalität ist seit März 2026 Ranking-Regel. Viele Seiten dürfen nur **2 Link-Posts pro Monat**.
- 📌 **Pinterest:** Suchmaschine statt Feed: Keyword vorn im Titel, **frische Pins**, Saison 45-90 Tage vorher.
- ✖️ **X (Twitter):** Aus X' eigenem offenen Code: Antworten werden von einem **LLM mit 0-3 bewertet**; Mutual-Boost seit Juli 2026.

Jede Zahl in den Playbooks trägt Quelle und Beleg-Stärke: **BESTÄTIGT** (Plattform selbst
oder ihr Code), **STUDIE** (großer Datensatz, n genannt) oder **PRAXIS**. Alle 90 Tage mit
`/<präfix>-algo update` prüfen.

## 🚀 Installation

**Voraussetzungen:** Claude Code (oder ein Agent, der `SKILL.md`-Skills lädt) · Python 3.8+ · git.

**Claude installieren lassen:** diesen Prompt in Claude Code einfügen.

```
Bitte installiere social-agent-skills (github.com/oliverhees/social-agent-skills) komplett und selbstständig. Melde nach jedem Schritt kurz OK oder was fehlt:

1. Prüfe, ob python3 (3.8+) und git da sind. Installiere, was fehlt.
2. Klone das Repo nach ~/social-agent-skills (oder aktualisiere es mit git pull, falls es existiert).
3. Frag mich, welche Kanäle ich will: linkedin, instagram, tiktok, youtube-shorts, facebook, pinterest, x — oder alle.
4. Führe aus: bash ~/social-agent-skills/install.sh <kanäle>   (installiert nach ~/.claude/skills)
5. Führe aus: bash ~/social-agent-skills/tests/smoke.sh und zeig mir die Zusammenfassung.
6. Öffne ~/.claude/social/voice.md und interviewe mich (max. 6 Fragen), um sie auszufüllen, oder lass mich drei eigene Posts einfügen und schreib sie daraus.
7. Schließe mit drei Zeilen: ✅ installiert, ⚠️ was fehlt, 👉 mein erster Befehl (z.B. /li-post <Idee>).
```

**Von Hand:**

```bash
git clone https://github.com/oliverhees/social-agent-skills.git ~/social-agent-skills
bash ~/social-agent-skills/install.sh                 # alle 7 Kanäle
bash ~/social-agent-skills/install.sh linkedin x      # nur diese
```

**Als Claude-Code-Plugins** (ein Plugin pro Kanal):

```
/plugin marketplace add oliverhees/social-agent-skills
/plugin install linkedin-agent-de-free
```

Dann zehn Minuten in `~/.claude/social/voice.md` stecken — **eine Stimm-Datei für alle
sieben Pakete**. Oder drei eigene Posts einfügen: "Schreib meine voice.md daraus".

➡️ **Einsteiger-Anleitung, jeder Schritt mit "Fertig, wenn":** [docs/START-HERE.de.md](docs/START-HERE.de.md)

## 🎬 Benutzen

```
/li-post wir haben Angebote von 5 Stunden auf 20 Minuten gebracht, mit einer Vorlage
/ig-reel 3 Prompts, die ein Angebot in 4 Minuten schreiben
/tt-script wie viel Rücklage brauchen Selbstständige für Steuern
/ys-script Excel sortiert sich selbst — die versteckte Funktion
/fb-post der Kunde, der Rabatt wollte, "weil die Konkurrenz billiger ist"
/pin-pin https://mein-blog.de/rechnungsvorlage
/x-post Festpreis oder Stundensatz — meine Sicht nach 10 Jahren
/li-human   ← beliebigen Text einfügen: "Klingt das nach KI?"
```

Jeder Skill zeigt zuerst Hook-Optionen, dann einen Entwurf, dann einen Beleg (Score,
Plattform-Check, nächster Schritt) und wartet auf dein Ja.

## 🆓 Free vs Pro

| | Free | Pro |
| --- | :---: | :---: |
| 7 Kanäle | ✅ | ✅ |
| Post-/Skript-/Pin-Schreiber + Hook-Formeln | ✅ | ✅ |
| Kommentar-/Reply-Schreiber | ✅ | ✅ |
| Humanizer DE + EN, 5-Check-Panel, Plattform-Check | ✅ | ✅ |
| Algorithmus 2026 | Teaser | **volle Playbooks**, je 10+ Secret Hacks, Quellen |
| Karussells, Stories, Threads, Trends, Video-Pins, Gruppen | | ✅ |
| Profil-/Kanal-/Seiten-Score auf 100 | | ✅ |
| Wochenpläne, Repurposing, DMs & Postfach, Audits | | ✅ |
| Publish-Tor + Einplanen über Zernio | | ✅ |
| Playbook-Updates alle 90 Tage | | ✅ |
| Skills | **28** | **90** |

**Pro:** einmalig kaufen → [social-agent-skills.com](https://social-agent-skills.com/#preis)

## 🧪 Tests

`bash tests/smoke.sh` prüft Frontmatter und Datendateien jedes Skills, lässt alle drei
Humanizer-Skripte in jedem Paket auf einen synthetischen KI-Slop-Text (muss FLAGGED sein)
und einen menschlichen Text (muss PASS sein) laufen, testet `fit.py` auf jedem Feld und
installiert in einen Temp-Ordner. Kein Netz, keine Keys. CI läuft auf Python 3.10 und 3.13.

## 🔧 Status

**v1.0** — ehrliche Checkliste:

- [x] 28 Skills in 7 Paketen, gültiges Frontmatter, ein Plugin pro Kanal
- [x] Humanizer DE + EN, `detect.py`, `fit.py` in jedem Paket geprüft (CI)
- [x] Playbooks recherchiert im Dezember 2026, mit Quellen
- [ ] Langzeit-Praxistest pro Kanal (bitte melden, was klappt und was nicht)
- [ ] Englische Skill-Texte (heute antworten die Skills auf Wunsch englisch)

## 🌍 Das AIIANER-Universum

| | |
| --- | --- |
| 🏠 **Community** | [aiianer.de](https://aiianer.de) — Kurse, Labs, Tutorials, KI-Coaches |
| 📺 **YouTube** | [youtube.com/@aiianer](https://www.youtube.com/@aiianer) — Tools, Tests, Deep Dives |
| 🎬 **Hermes Motion Pack** | [github.com/oliverhees/hermes-motion-pack](https://github.com/oliverhees/hermes-motion-pack) — Motion Graphics als Code |
| 🔒 **Datenschleuse** | [github.com/oliverhees/datenschleuse](https://github.com/oliverhees/datenschleuse) — DSGVO-Filter für deine KI |
| 🛡️ **coolify-shield** | [github.com/oliverhees/coolify-shield](https://github.com/oliverhees/coolify-shield) — Server dichtmachen |

## 📜 Lizenz

**MIT.** Nimm es, änder es, nutz es. Siehe [LICENSE](LICENSE) und [NOTICE](NOTICE)
(Credit an das ursprüngliche linkedin-agent-skill von Jake Schincariol).

## Sicherheit

Sicherheitslücken bitte **nicht** als öffentliches Issue melden. Siehe [SECURITY.md](SECURITY.md).

## Marken

"AIIANER" ist eine Marke von Oliver Hees aka Aiianer. Die Code-Lizenz gewährt **keine**
Rechte an Name oder Logo. Forks brauchen einen eigenen Namen.

LinkedIn, Instagram, Facebook, TikTok, YouTube, Pinterest und X sind Marken ihrer
jeweiligen Inhaber. "Claude" und "Claude Code" sind Marken von Anthropic. "Zernio" ist
eine Marke ihres Inhabers. Dieses Projekt ist unabhängig und mit keinem davon
verbunden, von keinem empfohlen oder gesponsert.

---

<p align="center">
  © 2026 <strong>Oliver Hees aka Aiianer</strong> ·
  <a href="https://aiianer.de">aiianer.de</a> ·
  Made with 🖤 in the AIIANER universe
</p>
