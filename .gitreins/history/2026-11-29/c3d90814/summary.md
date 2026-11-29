# Verdict: README-12

**Task:** README Quickstart compile sample fidelity
**Evaluated:** 2026-11-29T10:29:04.500183
**Result:** ✓ PASS

## Criteria

- ✓ **PROOF: README.md Quickstart compile sample uses the same fenced check-command rendering as `uv run python -m lore compile --class gateway-drain-window --format md`; FAILIF: a check command remains as a bare four-space-indented line without the renderer fence, or the README keeps an unconditional pasted-verbatim claim over reformatted output.**
  - Live probe `uv run python -m lore compile --class gateway-drain-window --format md` prints Check 1's command inside a ```sh fenced block; README.md:117-120 now renders the byte-identical command in the identical ```sh fence (README.md:118 '```sh', 119 the logsey query, 120 '```'). The pre-fix bare 4-space-indented line shown in the task diff is gone; `grep -n '^    ' README.md` returns ONLY lines 312-318, which are pretty-printed JSON inside the ```json consult fence (opens :307, closes :322) — no bare indented check command remains anywhere in the file. Verbatim-claim side: README.md:27's unconditional 'pasted verbatim' claim holds for the match samples (live `uv run python -m lore match "drain 503"` output 'gateway-drain-window\tconfidence=0.90\tevidence: signature:drain 503; keyword:503; keyword:drain' byte-matches README.md:43), while the compile sample carries only the conditional 'Abridged real output' label (README.md:103) and its check-command fence now matches binary output — docs/qa/evidence/run-README-12/README.md documents exactly this defect ('the fence lines are gone and the command is indented') as the row this commit (3ac2c65 'docs: compile sample renders Check 1 in the sh fence the binary prints', confirmed in `git log -- README.md`; `git diff -- README.md` empty → committed, tree clean) closes. Tests: configured command `uv run pytest -x --tb=short` (.gitreins/config.yaml:14) exit_code=0, '588 passed in 5.41s'.
- ✓ **The 4-backtick outer sample fence correctly nests the inner 3-backtick renderer fence so the sample renders as literal text instead of breaking out at the first inner ```sh**
  - README.md:106 opens the outer ````text fence; README.md:118-120 contain the inner ```sh/command/``` (3 backticks < outer 4, valid CommonMark nesting); README.md:124 closes with ````. Without the 4-backtick upgrade the inner fence at :118 would terminate the sample block mid-check — verified present.

## Pipeline Stages

- ✓ **tier1**
  -   ✓ lint: scanners: nice=nice -n 10
  ✓ secrets: secrets: scanners=gitleaks+builtin cross-check
  ✓ tests: scanners: nice=nice -n 10
- ✓ **tier2**
  - COMPLETE
  ✓ PROOF: README.md Quickstart compile sample uses the same fenced check-command rendering as `uv run python -m lore compile --class gateway-drain-window --format md`; FAILIF: a check command remains as a bare four-space-indented line without the renderer fence, or the README keeps an unconditional pasted-verbatim claim over reformatted output.: Live probe `uv run python -m lore compile --class gateway-drain-window --format md` prints Check 1's command inside a ```sh fenced block; README.md:117-120 now renders the byte-identical command in the identical ```sh fence (README.md:118 '```sh', 119 the logsey query, 120 '```'). The pre-fix bare 4-space-indented line shown in the task diff is gone; `grep -n '^    ' README.md` returns ONLY lines 312-318, which are pretty-printed JSON inside the ```json consult fence (opens :307, closes :322) — no bare indented check command remains anywhere in the file. Verbatim-claim side: README.md:27's unconditional 'pasted verbatim' claim holds for the match samples (live `uv run python -m lore match "drain 503"` output 'gateway-drain-window\tconfidence=0.90\tevidence: signature:drain 503; keyword:503; keyword:drain' byte-matches README.md:43), while the compile sample carries only the conditional 'Abridged real output' label (README.md:103) and its check-command fence now matches binary output — docs/qa/evidence/run-README-12/README.md documents exactly this defect ('the fence lines are gone and the command is indented') as the row this commit (3ac2c65 'docs: compile sample renders Check 1 in the sh fence the binary prints', confirmed in `git log -- README.md`; `git diff -- README.md` empty → committed, tree clean) closes. Tests: configured command `uv run pytest -x --tb=short` (.gitreins/config.yaml:14) exit_code=0, '588 passed in 5.41s'.
  ✓ The 4-backtick outer sample fence correctly nests the inner 3-backtick renderer fence so the sample renders as literal text instead of breaking out at the first inner ```sh: README.md:106 opens the outer ````text fence; README.md:118-120 contain the inner ```sh/command/``` (3 backticks < outer 4, valid CommonMark nesting); README.md:124 closes with ````. Without the 4-backtick upgrade the inner fence at :118 would terminate the sample block mid-check — verified present.
README.md:117-120 now renders the compile sample's Check 1 command in the same ```sh fence the binary prints (verified byte-identical against a live `lore compile --class gateway-drain-window --format md` run), no bare four-space-indented check command remains anywhere (the only indented lines 312-318 are JSON inside a proper ```json fence), the unconditional verbatim claim covers only unmodified match samples while the abridged compile sample's fence now matches live output, and the guard suite passes fresh (exit 0, 588 passed).
- ✓ **fix_verification**
  - fix_verification: 0 finding(s) verified

## Summary

Stage tier1: PASS
    ✓ lint: scanners: nice=nice -n 10
  ✓ secrets: secrets: scanners=gitleaks+builtin cross-check
  ✓ tests: scanners: nice=nice -n 10

Stage tier2: PASS
  COMPLETE
  ✓ PROOF: README.md Quickstart compile sample uses the same fenced check-command rendering as `uv run python -m lore compile --class gateway-drain-window --format md`; FAILIF: a check command remains as a bare four-space-indented line without the renderer fence, or the README keeps an unconditional pasted-verbatim claim over reformatted output.: Live probe `uv run python -m lore compile --class gateway-drain-window --format md` prints Check 1's command inside a ```sh fenced block; README.md:117-120 now renders the byte-identical command in the identical ```sh fence (README.md:118 '```sh', 119 the logsey query, 120 '```'). The pre-fix bare 4-space-indented line shown in the task diff is gone; `grep -n '^    ' README.md` returns ONLY lines 312-318, which are pretty-printed JSON inside the ```json consult fence (opens :307, closes :322) — no bare indented check command remains anywhere in the file. Verbatim-claim side: README.md:27's unconditional 'pasted verbatim' claim holds for the match samples (live `uv run python -m lore match "drain 503"` output 'gateway-drain-window\tconfidence=0.90\tevidence: signature:drain 503; keyword:503; keyword:drain' byte-matches README.md:43), while the compile sample carries only the conditional 'Abridged real output' label (README.md:103) and its check-command fence now matches binary output — docs/qa/evidence/run-README-12/README.md documents exactly this defect ('the fence lines are gone and the command is indented') as the row this commit (3ac2c65 'docs: compile sample renders Check 1 in the sh fence the binary prints', confirmed in `git log -- README.md`; `git diff -- README.md` empty → committed, tree clean) closes. Tests: configured command `uv run pytest -x --tb=short` (.gitreins/config.yaml:14) exit_code=0, '588 passed in 5.41s'.
  ✓ The 4-backtick outer sample fence correctly nests the inner 3-backtick renderer fence so the sample renders as literal text instead of breaking out at the first inner ```sh: README.md:106 opens the outer ````text fence; README.md:118-120 contain the inner ```sh/command/``` (3 backticks < outer 4, valid CommonMark nesting); README.md:124 closes with ````. Without the 4-backtick upgrade the inner fence at :118 would terminate the sample block mid-check — verified present.
README.md:117-120 now renders the compile sample's Check 1 command in the same ```sh fence the binary prints (verified byte-identical against a live `lore compile --class gateway-drain-window --format md` run), no bare four-space-indented check command remains anywhere (the only indented lines 312-318 are JSON inside a proper ```json fence), the unconditional verbatim claim covers only unmodified match samples while the abridged compile sample's fence now matches live output, and the guard suite passes fresh (exit 0, 588 passed).

Stage fix_verification: PASS
  fix_verification: 0 finding(s) verified

Overall: PASS ✓
