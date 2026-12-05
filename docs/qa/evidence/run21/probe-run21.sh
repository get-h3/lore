#!/usr/bin/env bash
# Dogfood run 21 probes at tested tree dcb42cc (origin/main 2026-12-05).
# Read-only: every command targets the scratch archive; writes go to evidence/.
set -u
TREE=/home/kara/.hermes/cache/scratch/lore-dogfood-20261205/tree
EV=/home/kara/.hermes/cache/scratch/lore-dogfood-20261205/evidence
LORE="$TREE/.venv/bin/lore"
cd "$EV" || exit 1

run() { # name, then command
  local name=$1; shift
  local out="$EV/probe-$name.out" err="$EV/probe-$name.err"
  "$@" >"$out" 2>"$err"
  local rc=$?
  echo "== $name rc=$rc"
  echo "--- stdout (first 6)"; head -6 "$out"
  echo "--- stderr (first 6)"; head -6 "$err"
}

echo "### A. documented README examples"
for s in "drain 503" "secret .env clobber" "coffee machine" "gateway drain 503" "key rotation expired"; do
  "$LORE" match "$s" >"$EV/match-$(echo "$s" | tr ' .' '__').out" 2>&1
  echo "match [$s] rc=$? :: $(head -1 "$EV/match-$(echo "$s" | tr ' .' '__').out")"
done

echo "### B. unknown class exit ladder"
"$LORE" match --class nope "drain 503" >"$EV/ladder-match.out" 2>"$EV/ladder-match.err"; echo "match --class nope rc=$?"
"$LORE" show nope >"$EV/ladder-show.out" 2>"$EV/ladder-show.err"; echo "show nope rc=$?"
"$LORE" compile --class nope >"$EV/ladder-compile.out" 2>"$EV/ladder-compile.err"; echo "compile --class nope rc=$?"

echo "### C. absorb negative shapes"
printf 'just some prose, no export marker at all\n' > "$EV/noise.txt"
"$LORE" absorb --window 10m --trail-file "$EV/noise.txt" >"$EV/absorb-noise.out" 2>"$EV/absorb-noise.err"; echo "noise rc=$? :: $(head -1 "$EV/absorb-noise.out")"

head -c 1200 "$EV/export-drain.json" > "$EV/truncated.json"
"$LORE" absorb --window 10m --trail-file "$EV/truncated.json" >"$EV/absorb-truncated.out" 2>"$EV/absorb-truncated.err"; echo "truncated-json rc=$? :: $(head -1 "$EV/absorb-truncated.out"); err=$(head -1 "$EV/absorb-truncated.err")"

printf '{"columns": ["class", "count"], "rows": [["gateway-drain-window", 7]]}\n' > "$EV/aggregate.json"
"$LORE" absorb --window 10m --trail-file "$EV/aggregate.json" >"$EV/absorb-aggregate.out" 2>"$EV/absorb-aggregate.err"; echo "aggregate-json rc=$? :: out=$(head -1 "$EV/absorb-aggregate.out"); err=$(head -1 "$EV/absorb-aggregate.err")"

printf '{"columns": ["message"], "rows": [["a"], ["b"]]}\n' > "$EV/minimal.json"
"$LORE" absorb --window 10m --trail-file "$EV/minimal.json" >"$EV/absorb-minimal.out" 2>"$EV/absorb-minimal.err"; echo "minimal-json rc=$? :: $(head -1 "$EV/absorb-minimal.out")"

echo "### D. stdin paths"
cat "$EV/export-drain.md" | "$LORE" absorb --window 10m --source dogfood-dagger >"$EV/absorb-md-stdin.out" 2>"$EV/absorb-md-stdin.err"; echo "md-stdin rc=$?"
cat "$EV/export-drain.json" | "$LORE" absorb --window 10m --source dogfood-dagger >"$EV/absorb-json-stdin.out" 2>"$EV/absorb-json-stdin.err"; echo "json-stdin rc=$?"

echo "### E. other verbs"
"$LORE" consult --failure "gitleaks gate rejected commit" >"$EV/consult.out" 2>"$EV/consult.err"; echo "consult rc=$? :: $(head -2 "$EV/consult.out" | tr '\n' ' ')"
"$LORE" compile --class gateway-drain-window --format json >"$EV/compile.json" 2>"$EV/compile.err"; echo "compile-json rc=$?"
"$LORE" show gateway-drain-window --format json >"$EV/show.json" 2>"$EV/show.err"; echo "show-json rc=$?"
"$LORE" validate >"$EV/validate-plan.out" 2>"$EV/validate-plan.err"; echo "validate-plan rc=$?"
"$LORE" audit --format json >"$EV/audit.json" 2>"$EV/audit.err"; echo "audit-json rc=$?"

echo "### F. gate ALLOW / DENY"
"$LORE" gate --lesson "added a check to gateway-drain-window runbook" --source dogfood-run21 --ref LORE-20261205 >"$EV/gate-allow.out" 2>"$EV/gate-allow.err"; echo "gate-allow rc=$?"
"$LORE" gate --lesson "lesson with no runbook change at all, just a note" --source dogfood-run21 >"$EV/gate-deny.out" 2>"$EV/gate-deny.err"; echo "gate-deny rc=$?"

echo "### G. parse-shape cross checks"
python3 - "$EV" <<'PY'
import json, sys
ev = sys.argv[1]
md = json.load(open(f"{ev}/absorb-md.out"))
js = json.load(open(f"{ev}/absorb-json.out"))
def tally(ps): return [(p["class_id"], len(p.get("added", {}).get("evidence_trail", []))) for p in ps]
print("md proposals", tally(md), "total", sum(n for _, n in tally(md)))
print("json proposals", tally(js), "total", sum(n for _, n in tally(js)))
first = md[0]["added"]["evidence_trail"][0]["detail"]
print("md first detail:", first[:120])
print("audit keys:", list(json.load(open(f"{ev}/audit.json")).keys()))
PY

echo "### DONE"
