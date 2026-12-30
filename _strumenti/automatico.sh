#!/bin/zsh
# Lo lancia il Mac da solo (launchd) ogni 3 ore e quando la Scorciatoia aggiunge un link.
# Fa tutto il giro: legge i salvati -> scarica -> trascrive -> Claude scrive le note al posto giusto.
setopt null_glob
export PATH="/opt/homebrew/bin:/usr/local/bin:$HOME/.local/bin:$HOME/.claude/local:$PATH"
VAULT="${0:A:h:h}"
mkdir -p "$VAULT/_trascrizioni/_debug"
LOG="$VAULT/_trascrizioni/_debug/log.txt"     # nel vault, così Claude può leggerlo
LOCK="/tmp/trascrivi-video.lock"

mkdir "$LOCK" 2>/dev/null || { echo "Un giro è già in corso (lock in $LOCK)."; exit 0; }
trap 'rmdir "$LOCK"' EXIT
cd "$VAULT" || exit 1
# Trova il comando claude anche quando lo lancia launchd (che non carica il tuo .zshrc)
CLAUDE_BIN="$(command -v claude)"
[ -z "$CLAUDE_BIN" ] && CLAUDE_BIN="$(zsh -lic 'command -v claude' 2>/dev/null | tail -1)"
echo "\n===== $(date '+%Y-%m-%d %H:%M') =====" >> "$LOG"

# Aggiorna le skill di Claude con le versioni in _strumenti/skills (Claude non può scrivere in .claude/)
for f in _strumenti/skills/*/SKILL.md; do
  d=".claude/skills/$(basename "$(dirname "$f")")"; mkdir -p "$d"; cp "$f" "$d/SKILL.md"
done

[ -z "$SOLO_NOTE" ] && PYTHONUNBUFFERED=1 uv run --quiet _strumenti/trascrivi.py >> "$LOG" 2>&1

da_fare() { local n=0; for d in _trascrizioni/*/; do
  [ -f "$d/info.json" ] && [ ! -f "$d/fatto.txt" ] && n=$((n+1))
  [ -f "$d/fatto.txt" ] && [ -f "$d/messaggio.txt" ] && [ ! -f "$d/messaggio-fatto.txt" ] && n=$((n+1))
done; echo $n; }
ripasso_da_fare() { local n=0; for d in _trascrizioni/*/ripasso/; do [ -f "$d/pronto.txt" ] && [ ! -f "$d/fatto.txt" ] && n=$((n+1)); done; echo $n; }

# Token di lunga durata (claude setup-token): evita che il login di Claude scada.
TOKEN_FILE="$HOME/.trascrivi-video/claude-token"
[ -s "$TOKEN_FILE" ] && export CLAUDE_CODE_OAUTH_TOKEN="$(tr -d '[:space:]' < "$TOKEN_FILE")"
claude_fa() {
  "$CLAUDE_BIN" -p "$1" --permission-mode acceptEdits \
    --allowedTools "Read,Write,Edit,Glob,Grep,Edit(./**)" >> "$LOG" 2>&1
  echo "Claude ha finito (codice $?)" >> "$LOG"
}

# 1) Contenuti nuovi
DA_FARE=$(da_fare)
if [ "$DA_FARE" -gt 0 ]; then
  echo "Claude ($CLAUDE_BIN) scrive le note di $DA_FARE video..." >> "$LOG"
  claude_fa "/trascrivi-video --solo-note"
  RIMASTI=$(da_fare)
  FATTI=$((DA_FARE - RIMASTI))
  [ "$FATTI" -gt 0 ] && osascript -e "display notification \"$FATTI video sistemati nel vault. Dettagli in 02 Registro video.\" with title \"WEBDEV-WORLD\""
  [ "$RIMASTI" -gt 0 ] && echo "! $RIMASTI video senza nota: riprovo al prossimo giro" >> "$LOG"
fi

# 2) Ripasso dei contenuti vecchi (più fotogrammi, slide pulite): solo quando i nuovi sono in pari
if [ "$(da_fare)" -eq 0 ]; then
  [ -z "$SOLO_NOTE" ] && PYTHONUNBUFFERED=1 uv run --quiet _strumenti/trascrivi.py --ripasso >> "$LOG" 2>&1
  for giro in 1 2; do
    R=$(ripasso_da_fare); [ "$R" -eq 0 ] && break
    echo "Claude ripassa i contenuti vecchi ($R pronti)..." >> "$LOG"
    claude_fa "/ripasso-video"
  done
fi
exit 0
