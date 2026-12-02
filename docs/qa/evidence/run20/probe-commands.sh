#!/bin/sh
# Run 20 probe commands, exactly as executed on 2026-12-02 (-05 host).
# Scratch root: /home/kara/.hermes/cache/scratch/lore-dogfood-20261202
# Measured tree: 3c36efa31725bb650ad1ae5f2bb832371d026647
#
# Consumer build (documented path), from the repo root:
#   git archive HEAD | tar -x -C "$ROOT"
#   uv venv .venv && VIRTUAL_ENV=.venv uv pip install -e '.[dev]'
#
# Producer, default form (24h window):
#   logsey export --window 24h --format md > export-fresh.md
# Consumer on it:
#   .venv/bin/python -m lore absorb --window 24h --source dogfood-dagger \
#       --trail-file export-fresh.md
#
# Producer, absolute range covering a real gateway drain window:
#   logsey export --window "2026-10-03 22:20-22:30" --format md > export-drain.md
# Consumer, file form and stdin form:
#   .venv/bin/python -m lore absorb --window 10m --source dogfood-dagger \
#       --trail-file export-drain.md
#   cat export-drain.md | .venv/bin/python -m lore absorb --window 10m \
#       --source dogfood-dagger
#
# Producer, machine-consumer JSON form, and the consumer on it:
#   logsey export --window "2026-10-03 22:20-22:30" --format json > export-drain.json
#   .venv/bin/python -m lore absorb --window 10m --source dogfood-dagger \
#       --trail-file export-drain.json
#
# Producer, custom --sql projection (non-vocabulary column names), and the consumer:
#   logsey export --window "2026-10-03 22:20-22:30" --format md \
#       --sql "SELECT class, count(*) FROM logs GROUP BY class" > export-classes.md
#   .venv/bin/python -m lore absorb --window 10m --source dogfood-dagger \
#       --trail-file export-classes.md
#
# Headline op timing (warm):
#   hyperfine --warmup 3 --runs 10 '.venv/bin/python -m lore match "drain 503"'
#   hyperfine --warmup 2 --runs 10 '.venv/bin/python -m lore absorb --window 24h \
#       --source dogfood-dagger --trail-file export-fresh.md'
#
# Fresh-machine battery (identity = the remote-resolved repo identity, not the lane name):
#   BUNKER_QA_PROJECT_IDENTITY=lore \
#       /home/kara/.hermes/scripts/bunker-qa.sh launch /home/kara/get-h3/lore
#   /home/kara/.hermes/scripts/bunker-qa.sh collect --evidence <ledger.jsonl>
exit 0
