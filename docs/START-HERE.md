# Start here — Social Agent Skills in 15 minutes

Every step ends with **Done when**. If a step isn't done, don't go on.

## 1. Install
Paste the install prompt from the README into Claude Code, or run `bash install.sh`.
**Done when:** `ls ~/.claude/skills` shows folders like `li-post`, `ig-reel`, `x-post`.

## 2. Test
`bash tests/smoke.sh`
**Done when:** the last line says `0 failed`.

## 3. Your voice (the important part)
Open `~/.claude/social/voice.md`. Fill in who you write for, three of your own posts,
words you use and never use, and real numbers you may share.
Shortcut: paste three of your posts into Claude and say "write my voice.md from these".
**Done when:** the "Proof I can use" section has at least two real numbers.

## 4. First post
`/li-post <one thing that actually happened this week>` (or `/ig-reel`, `/tt-script` …)
**Done when:** you see 3 hooks, one draft and a receipt with a human score.

## 5. Check any text
`/li-human` and paste something you wrote with AI before.
**Done when:** you see the before/after score and know which lines to rewrite.

## Common pitfalls
- **No voice.md** → everything sounds like everyone else.
- **Thin idea** ("post about AI") → the skill asks one question. Answer it with something real.
- **Missing numbers** → drafts contain `{{your number}}`. The skills never invent one.
