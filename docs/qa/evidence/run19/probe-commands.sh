#!/usr/bin/env bash
set -u
ROOT="$(CDPATH= cd -- "$(dirname -- "$0")/../.." && pwd)"
OUT="${1:?output-dir}"
mkdir -p "$OUT"
run() { name="$1"; shift; /usr/bin/time -p "$@" >"$OUT/$name.out" 2>"$OUT/$name.err"; printf '%s\n' "$?" >"$OUT/$name.rc"; }
run producer logsey export --window 1h --format md
run consumer "$ROOT/.venv/bin/python" -m lore absorb --window 1h --source dogfood-dagger --trail-file "$OUT/producer.out"
