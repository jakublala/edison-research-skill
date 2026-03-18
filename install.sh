#!/usr/bin/env bash
set -e
DEST="$HOME/.claude/skills/edison-research"
mkdir -p "$DEST/scripts"
cp SKILL.md "$DEST/SKILL.md"
cp scripts/edison_query.py "$DEST/scripts/edison_query.py"
echo "Installed to $DEST"
echo ""
echo "Add your API key to ~/.claude/settings.json under \"env\":"
echo '  "EDISON_PLATFORM_API_KEY": "your-key-here"'
