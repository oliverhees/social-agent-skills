# Security Policy / Sicherheitsrichtlinie

**🇬🇧 English** · [🇩🇪 Deutsch](#-deutsch)

## Supported versions

| Version | Supported |
| --- | --- |
| Latest release on `main` | ✅ |
| Older versions | ❌ |

## Reporting a vulnerability

Please do **not** report vulnerabilities through public GitHub issues.

1. Email **hi@aiianer.de** with the subject `[SECURITY] social-agent-skills`.
2. Describe the issue: affected skill/script, steps to reproduce, possible impact.
3. You'll get a first response within **72 hours**.

**Especially relevant here:** anything that makes a skill **post or send without the
user's explicit yes**, anything that **uploads a user's drafts or data** (the humanizer is
designed to run locally), prompt-injection paths through `SKILL.md`, playbooks or pasted
posts/comments, and command injection through file names passed to the scripts.

---

## 🇩🇪 Deutsch

Sicherheitslücken bitte **nicht** als öffentliches Issue melden, sondern per Mail an
**hi@aiianer.de** mit Betreff `[SECURITY] social-agent-skills`. Erste Antwort innerhalb von **72 Stunden**.

Besonders relevant: alles, was einen Skill **ohne ausdrückliches Ja posten oder senden**
lässt, alles, was **Entwürfe oder Daten hochlädt**, Prompt-Injection über `SKILL.md`,
Playbooks oder eingefügte Posts/Kommentare, Command-Injection über Dateinamen.
