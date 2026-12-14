<div align="center">

**✨ STATUS: v1.0 · AS OF DECEMBER 2026**

![Social Agent Skills — seven social media specialists for your AI agent](docs/assets/social-agent-skills-release.en.png)

# 📣 Social Agent Skills

**Seven channel specialists for your AI agent. One voice. Zero AI slop.**

<p align="center">
  <a href="#-license"><img src="https://img.shields.io/badge/License-MIT-8B5CF6" alt="License" /></a>
  <img src="https://img.shields.io/badge/Agent%20Skills-Claude%20Code%20%7C%20Codex%20%7C%20Gemini%20%7C%20Copilot-8B5CF6" alt="Agent Skills" />
  <img src="https://img.shields.io/badge/Skills-28-8B5CF6" alt="28 skills" />
  <img src="https://img.shields.io/badge/Channels-7-22D3EE" alt="7 channels" />
  <img src="https://img.shields.io/badge/Humanizer-DE%20%2B%20EN-22D3EE" alt="Humanizer DE+EN" />
  <a href="https://github.com/oliverhees/social-agent-skills/actions/workflows/tests.yml"><img src="https://github.com/oliverhees/social-agent-skills/actions/workflows/tests.yml/badge.svg" alt="Tests" /></a>
  <a href="https://aiianer.de"><img src="https://img.shields.io/badge/Community-AIIANER-black" alt="AIIANER Community" /></a>
</p>

**🇬🇧 English** · [🇩🇪 Deutsch](README.de.md)

[Install](#-install) · [Use](#-use) · [What's inside](#-whats-inside) · [Humanizer](#-the-humanizer) · [Algorithm 2026](#-algorithm-2026-in-one-screen) · [Free vs Pro](#-free-vs-pro) · [License](#-license)

**🌐 [Website & free course](https://social-agent-skills.com/en/)** · **🔒 [Get Pro](https://social-agent-skills.com/en/#preis)**

</div>

---

## What is this?

Social Agent Skills is a set of **28 agent skills in 7 packs** — one specialist
per channel: **LinkedIn, Instagram, TikTok, YouTube Shorts, Facebook, Pinterest and X**.
Each pack knows its platform's 2026 ranking signals, formats, limits and traps, writes
in **your** voice, and runs every draft through a humanizer that actually executes code
before you ever see it.

**Nothing gets posted until you say yes.** The skills write. You post — or, after your
explicit yes, `/<prefix>-publish` schedules it through an official API partner such as
[Zernio](https://zernio.com). (Publishing is part of Pro.)

> 🇩🇪 The skills are written for German-speaking creators and answer in German by
> default. The humanizer works in **German and English**. Tell any skill "answer in
> English" and it will.

**Part of the AIIANER ecosystem.** Built on the idea of
[Jakeschincariol/linkedin-agent-skill](https://github.com/Jakeschincariol/linkedin-agent-skill)
(MIT) — and taken to seven platforms, a bilingual humanizer, a platform fit checker and
source-backed algorithm playbooks.

## Why?

> Every platform runs its own algorithm. A generic "write me a post" prompt is wrong on all seven.

LinkedIn punishes link cards and comment-keyword bait. Instagram hard-caps hashtags at five
and rewards DM sends. TikTok and Pinterest are search engines. YouTube Shorts filters on
swipe-away in the first two seconds. X grades replies with an LLM. A model that doesn't
know this writes slop — and slop is now measurably down-ranked. This repo is the missing
knowledge, packed as skills.

## 🤖 The team

| Channel | Specialist | First command |
| --- | --- | --- |
| LinkedIn | **Lex**, the networker | `/li-post` |
| Instagram | **Ivy**, the aesthete | `/ig-reel` |
| TikTok | **Taz**, the trend hunter | `/tt-script` |
| YouTube Shorts | **Ray**, the director | `/ys-script` |
| Facebook | **Fin**, the host | `/fb-post` |
| Pinterest | **Pia**, the curator | `/pin-pin` |
| X | **Rex**, the debater | `/x-post` |

**Not just Claude Code.** The skills follow the open Agent Skills standard (`SKILL.md`) and also run in OpenAI Codex, Gemini CLI, GitHub Copilot, Cursor and other agents:

```bash
bash install.sh --agent claude    # ~/.claude/skills (default)
bash install.sh --agent codex     # ~/.codex/skills
bash install.sh --agent gemini    # ~/.gemini/skills
bash install.sh --agent copilot   # ~/.copilot/skills
bash install.sh --agent agents    # ~/.agents/skills (Cursor and others)
```

## ✨ What's inside

| Channel | Skills |
| --- | --- |
| 💼 **LinkedIn** (4) | `/li-algo` Algorithm coach for 2026<br>`/li-comment` Comments on other people's posts that earn profile visits<br>`/li-human` Humanizer (DE+EN) + platform fit check<br>`/li-post` Post writer: 3 hooks from the formula bank, one draft in your voice |
| 📸 **Instagram** (4) | `/ig-algo` Algorithm coach for 2026<br>`/ig-comment` Comments on other people's posts that earn profile visits<br>`/ig-human` Humanizer (DE+EN) + platform fit check<br>`/ig-reel` Reel script: spoken hook + overlay + first frame, cut list, send-trigger, loop |
| 🎵 **TikTok** (4) | `/tt-algo` Algorithm coach for 2026<br>`/tt-comment` Comments on other people's posts that earn profile visits<br>`/tt-human` Humanizer (DE+EN) + platform fit check<br>`/tt-script` Short-video script: hook in 3 tracks (spoken, overlay, first frame), loop |
| ▶️ **YouTube Shorts** (4) | `/ys-algo` Algorithm coach for 2026<br>`/ys-comment` Comments on other people's posts that earn profile visits<br>`/ys-human` Humanizer (DE+EN) + platform fit check<br>`/ys-script` Short-video script: hook in 3 tracks (spoken, overlay, first frame), loop |
| 👥 **Facebook** (4) | `/fb-algo` Algorithm coach for 2026<br>`/fb-comment` Comments on other people's posts that earn profile visits<br>`/fb-human` Humanizer (DE+EN) + platform fit check<br>`/fb-post` Post writer: 3 hooks from the formula bank, one draft in your voice |
| 📌 **Pinterest** (4) | `/pin-algo` Algorithm coach for 2026<br>`/pin-human` Humanizer (DE+EN) + platform fit check<br>`/pin-keyword` Keyword research: search bar, Pinterest Trends, long-tail clusters<br>`/pin-pin` Pin title + description from 20 formulas, keyword first |
| ✖️ **X (Twitter)** (4) | `/x-algo` Algorithm coach for 2026<br>`/x-human` Humanizer (DE+EN) + platform fit check<br>`/x-post` Post writer: 3 hooks from the formula bank, one draft in your voice<br>`/x-reply` Replies under other people's posts that score high, never reply-spam |

## 🧠 The humanizer

Every pack ships `/<prefix>-human`: three dependency-free Python scripts that run locally.
Nothing is uploaded.

```bash
python3 humanize.py draft.txt -o clean.txt --report   # strip the fingerprint
python3 detect.py draft.txt clean.txt                  # 5-check panel, before/after
python3 fit.py clean.txt --field post                  # platform rules
```

- **Invisible characters** out (zero-width, BOM, tag chars, hard spaces).
- **Typography:** em dashes and the German " – " to commas, typographic quotes straightened.
- **Lexicon:** 223 stock phrases, **110 of them German** ("In der heutigen schnelllebigen
  Welt", "Gamechanger", "nahtlos", "aufs nächste Level"…). Language auto-detected,
  German noun capitalisation preserved.
- **Flagged, not rewritten:** "not just X, but Y", rule-of-three, staged reveals,
  engagement bait, plus each platform's own traps.
- **5 checks:** burstiness, specificity, slop density, fingerprint, voice. In German,
  *voice* also counts modal particles (halt, eben, ja, doch, mal) — AI German has almost none.
- **`fit.py`** checks length, truncation edge, hashtags, links and platform traps.
  On X it counts characters the way X does (URLs = 23, emoji = 2).

Honest claim: local heuristics modelled on what public detectors key on. Not GPTZero,
not Originality, no "undetectable" promise.

## 📊 Algorithm 2026 in one screen

- 💼 **LinkedIn:** "Comment KEYWORD" posts fell from +10 % to **-47 %** vs. the author's average on 27 Jul 2026. A link card halves reach.
- 📸 **Instagram:** Mosseri's three signals: watch time, likes per reach, **sends per reach**. Hard cap of **5 hashtags** since Dec 2025.
- 🎵 **TikTok:** Watch time **per impression** replaced raw views. Creator Rewards pay only for originals **over 1 minute**.
- ▶️ **YouTube Shorts:** "Viewed vs. swiped away" is the first filter. Attach a **related video** to every Short.
- 👥 **Facebook:** Originality became a ranking rule in Mar 2026. Many Pages are limited to **2 link posts per month**.
- 📌 **Pinterest:** A search engine, not a feed: keyword first in the title, **fresh pins**, publish seasonal pins 45-90 days ahead.
- ✖️ **X (Twitter):** Read from X's own open-sourced code: replies are graded **0-3 by an LLM**; mutual-follow reply boost since Jul 2026.

Every number in the playbooks carries its source and strength: **CONFIRMED** (the
platform itself or its code), **STUDY** (large dataset, n given) or **PRACTICE**.
Re-check with `/<prefix>-algo update` every 90 days.

## 🚀 Install

**Requirements:** Claude Code (or any agent that loads `SKILL.md` skills) · Python 3.8+ · git.

**Let Claude install it:** paste this into Claude Code. A German version is in
[docs/INSTALL-PROMPT.md](docs/INSTALL-PROMPT.md).

```
Please install social-agent-skills (github.com/oliverhees/social-agent-skills) completely and on your own. Report a short OK or what's missing after each step:

1. Check that python3 (3.8+) and git are available. Install whatever is missing.
2. Clone the repo to ~/social-agent-skills (or update it with git pull if it exists).
3. Ask me which channels I want: linkedin, instagram, tiktok, youtube-shorts, facebook, pinterest, x — or all.
4. Run: bash ~/social-agent-skills/install.sh <channels>   (installs into ~/.claude/skills)
5. Run: bash ~/social-agent-skills/tests/smoke.sh and show me the summary line.
6. Open ~/.claude/social/voice.md and interview me (max 6 questions) to fill it in, or ask me to paste three of my own posts and write it from them.
7. Finish with three lines: ✅ installed, ⚠️ what's missing, 👉 my first command (e.g. /li-post <idea>).
```

**By hand:**

```bash
git clone https://github.com/oliverhees/social-agent-skills.git ~/social-agent-skills
bash ~/social-agent-skills/install.sh                 # all 7 channels
bash ~/social-agent-skills/install.sh linkedin x      # only these
```

**As Claude Code plugins** (one plugin per channel):

```
/plugin marketplace add oliverhees/social-agent-skills
/plugin install linkedin-agent-de-free
```

Then spend ten minutes on `~/.claude/social/voice.md` — **one voice file for all seven
packs**. Or paste three of your own posts and say "write my voice.md from these".

➡️ **Beginner guide, every step with "Done when":** [docs/START-HERE.md](docs/START-HERE.md)

## 🎬 Use

```
/li-post we cut proposal time from 5 hours to 20 minutes with one template
/ig-reel 3 prompts that write a client offer in 4 minutes
/tt-script how much should a freelancer put aside for taxes
/ys-script excel sorts itself — the hidden function
/fb-post the client who asked for a discount because "the competition is cheaper"
/pin-pin https://my-blog.de/invoice-template
/x-post fixed price or hourly rate — my take after 10 years
/li-human   ← paste any text: "does this sound like AI?"
```

Every skill shows hook options first, then one draft, then a receipt (score, fit check,
next step) and waits for your yes.

## 🆓 Free vs Pro

| | Free | Pro |
| --- | :---: | :---: |
| 7 channels | ✅ | ✅ |
| Post / script / pin writer + hook formula banks | ✅ | ✅ |
| Comment / reply writer | ✅ | ✅ |
| Humanizer DE + EN, 5-check panel, platform fit check | ✅ | ✅ |
| Algorithm 2026 | teaser | **full playbooks**, 10+ secret hacks each, sources |
| Carousels, stories, threads, trends, video pins, groups | | ✅ |
| Profile / channel / page score out of 100 | | ✅ |
| Weekly plans, repurposing, DMs & inbox, audits | | ✅ |
| Publish gate + scheduling via Zernio | | ✅ |
| Playbook updates every 90 days | | ✅ |
| Skills | **28** | **90** |

**Pro:** one-time purchase → [social-agent-skills.com](https://social-agent-skills.com/en/#preis)

## 🧪 Tests

`bash tests/smoke.sh` validates every skill's frontmatter and data files, runs all three
humanizer scripts in every pack on a synthetic AI-slop text (must be FLAGGED) and a
human text (must PASS), exercises `fit.py` on every field, and installs into a temp
folder. No network, no keys. CI runs it on Python 3.10 and 3.13.

## 🔧 Status

**v1.0** — honest checklist:

- [x] 28 skills in 7 packs, valid frontmatter, one plugin per channel
- [x] Humanizer DE + EN, `detect.py`, `fit.py` verified in every pack (CI)
- [x] Playbooks researched December 2026 with sources
- [ ] Long-term field test per channel (please report what works and what doesn't)
- [ ] English-language skill bodies (skills answer in English on request today)

## 🌍 The AIIANER universe

| | |
| --- | --- |
| 🏠 **Community** | [aiianer.de](https://aiianer.de) — courses, labs, tutorials, AI coaches |
| 📺 **YouTube** | [youtube.com/@aiianer](https://www.youtube.com/@aiianer) — tools, tests, deep dives |
| 🎬 **Hermes Motion Pack** | [github.com/oliverhees/hermes-motion-pack](https://github.com/oliverhees/hermes-motion-pack) — motion graphics as code |
| 🔒 **Datenschleuse** | [github.com/oliverhees/datenschleuse](https://github.com/oliverhees/datenschleuse) — GDPR filter for your AI |
| 🛡️ **coolify-shield** | [github.com/oliverhees/coolify-shield](https://github.com/oliverhees/coolify-shield) — lock down your server |

## 📜 License

**MIT.** Take it, change it, ship it. See [LICENSE](LICENSE) and [NOTICE](NOTICE)
(credit to the original linkedin-agent-skill by Jake Schincariol).

## Security

Please do **not** report vulnerabilities as public issues. See [SECURITY.md](SECURITY.md).

## Trademarks

"AIIANER" is a trademark of Oliver Hees aka Aiianer. The code license grants **no**
rights to this name or logo. Forks must use their own name.

LinkedIn, Instagram, Facebook, TikTok, YouTube, Pinterest and X are trademarks of
their respective owners. "Claude" and "Claude Code" are trademarks of Anthropic.
"Zernio" is a trademark of its owner. This project is independent and not affiliated
with, endorsed or sponsored by any of them.

---

<p align="center">
  © 2026 <strong>Oliver Hees aka Aiianer</strong> ·
  <a href="https://aiianer.de">aiianer.de</a> ·
  Made with 🖤 in the AIIANER universe
</p>
