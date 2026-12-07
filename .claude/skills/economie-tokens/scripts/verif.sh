#!/usr/bin/env bash
# Contrôle compact d'un projet HyperFrames : check + seam gate, résumé en quelques lignes.
# Usage : verif.sh <dossier-projet>      (ex. verif.sh zeroh)
set -uo pipefail
here="$(cd "$(dirname "$0")" && pwd)"
repo="$(cd "$here/../../../.." && pwd)"
proj="$(cd "${1:?dossier du projet}" && pwd)"
tmp="$(mktemp -d)"
cd "$proj"
npx --yes hyperframes@0.10.15 check --json > "$tmp/check.json" 2>/dev/null
jq -r '"check : ok=\(.ok) · " + ([.. | objects | select(has("severity")) | .severity] | group_by(.) | map("\(length) \(.[0])") | join(", "))' "$tmp/check.json"
jq -r '[.. | objects | select(has("severity") and .severity != "info") | .code] | group_by(.) | map("  \(.[0]) ×\(length)") | .[]' "$tmp/check.json"
jq -r '[.. | objects | select(.severity == "error")] | .[:10][] | "  ERREUR \(.code) \(.selector // "") : \(.message)"' "$tmp/check.json"
if [ -f ledger.json ]; then
  node "$repo/.claude/skills/motion-doctrine/scripts/seam-gate.mjs" verify --ledger ledger.json --project . > "$tmp/gate.txt" 2>&1
  grep -E '^\s+FAIL' "$tmp/gate.txt" | head -10
  grep -E '^SEAM GATE' "$tmp/gate.txt" || tail -3 "$tmp/gate.txt"
fi
echo "détails : $tmp"
