#!/bin/zsh
# Installazione, da lanciare UNA volta:  zsh _strumenti/installa.sh
set -e
VAULT="${0:A:h:h}"
cd "$VAULT"
echo "1/5  Programmi necessari (ffmpeg, uv)"
command -v brew >/dev/null || { echo "Serve Homebrew: https://brew.sh"; exit 1; }
command -v ffmpeg >/dev/null || brew install ffmpeg
command -v uv >/dev/null || brew install uv
command -v claude >/dev/null || { echo "Serve Claude Code nel Terminale (comando 'claude')."; exit 1; }

echo "2/5  Skill per Claude e .gitignore (i video non vanno su GitHub)"
mkdir -p .claude/skills/trascrivi-video
cp -n _strumenti/skill-trascrivi-video/SKILL.md .claude/skills/trascrivi-video/SKILL.md || true
touch .gitignore
for r in "_trascrizioni/**/*.mp4" "_trascrizioni/**/*.jpg"; do
  grep -qxF "$r" .gitignore || echo "$r" >> .gitignore
done

echo "3/5  Login (una volta sola): si apre Chrome"
uv run _strumenti/leggi_salvati.py --login

echo "4/5  Primo giro di prova (scarica anche il modello Whisper, ~1,5 GB)"
zsh _strumenti/automatico.sh || true
tail -n 30 "$HOME/Library/Logs/trascrivi-video.log"

echo "5/5  Avvio automatico ogni 3 ore e a ogni link nuovo dalla Scorciatoia"
PLIST="$HOME/Library/LaunchAgents/it.webdevworld.trascrivi-video.plist"
mkdir -p "$HOME/Library/LaunchAgents"
ICLOUD_FILE="$HOME/Library/Mobile Documents/com~apple~CloudDocs/video-da-trascrivere.txt"
touch "$ICLOUD_FILE"
cat > "$PLIST" <<PL
<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE plist PUBLIC "-//Apple//DTD PLIST 1.0//EN" "http://www.apple.com/DTDs/PropertyList-1.0.dtd">
<plist version="1.0"><dict>
  <key>Label</key><string>it.webdevworld.trascrivi-video</string>
  <key>ProgramArguments</key><array><string>/bin/zsh</string><string>$VAULT/_strumenti/automatico.sh</string></array>
  <key>StartInterval</key><integer>10800</integer>
  <key>WatchPaths</key><array><string>$ICLOUD_FILE</string></array>
  <key>StandardOutPath</key><string>$HOME/Library/Logs/trascrivi-video.launchd.log</string>
  <key>StandardErrorPath</key><string>$HOME/Library/Logs/trascrivi-video.launchd.log</string>
</dict></plist>
PL
launchctl bootout gui/$(id -u) "$PLIST" 2>/dev/null || true
launchctl bootstrap gui/$(id -u) "$PLIST"
echo "Fatto. Da ora gira da solo. Log: ~/Library/Logs/trascrivi-video.log"
