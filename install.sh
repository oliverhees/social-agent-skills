#!/usr/bin/env bash
# Social Agent Skills installer
#   bash install.sh                      -> all 7 channels into ~/.claude/skills
#   bash install.sh linkedin x           -> only these channels
#   bash install.sh --target .claude/skills linkedin
#   bash install.sh --agent codex        -> ~/.codex/skills   (claude | codex | gemini | copilot | cursor | agents)
set -euo pipefail
HERE="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
TARGET="${HOME}/.claude/skills"
CHANNELS=()
while [ $# -gt 0 ]; do
  case "$1" in
    --target) TARGET="$2"; shift 2 ;;
    --agent)
      case "$2" in
        claude) TARGET="${HOME}/.claude/skills" ;;
        codex) TARGET="${HOME}/.codex/skills" ;;
        gemini) TARGET="${HOME}/.gemini/skills" ;;
        copilot) TARGET="${HOME}/.copilot/skills" ;;
        cursor|agents|other) TARGET="${HOME}/.agents/skills" ;;
        *) echo "Unbekannter Agent / unknown agent: $2 (claude|codex|gemini|copilot|cursor|agents)"; exit 1 ;;
      esac
      shift 2 ;;
    -h|--help) sed -n 2,6p "$0"; exit 0 ;;
    *) CHANNELS+=("$1"); shift ;;
  esac
done
if [ ${#CHANNELS[@]} -eq 0 ]; then
  CHANNELS=(linkedin instagram tiktok youtube-shorts facebook pinterest x)
fi
command -v python3 >/dev/null || { echo "python3 fehlt / missing (needed for the humanizer)"; exit 1; }
mkdir -p "$TARGET"
n=0
for c in "${CHANNELS[@]}"; do
  src="$HERE/packs/$c/skills"
  [ -d "$src" ] || { echo "Unbekannter Kanal / unknown channel: $c"; exit 1; }
  for s in "$src"/*/; do
    name="$(basename "$s")"
    rm -rf "${TARGET:?}/$name"
    cp -r "$s" "$TARGET/$name"
    n=$((n+1))
  done
  echo "  ✅ $c"
done
mkdir -p "$HOME/.claude/social"
if [ ! -f "$HOME/.claude/social/voice.md" ]; then
  cp "$HERE/packs/voice.md" "$HOME/.claude/social/voice.md"
  echo "  📝 voice.md -> ~/.claude/social/voice.md (bitte ausfüllen / please fill in)"
fi
echo "Fertig / done: $n skills -> $TARGET"
