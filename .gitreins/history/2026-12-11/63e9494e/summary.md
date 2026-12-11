# Verdict: RELEASE-LORE-016

**Task:** Host uv-tool re-pin of get-h3-lore to v0.3.2
**Evaluated:** 2026-12-11T07:27:44.614847
**Result:** ✓ PASS

## Criteria

- ✓ **PROOF: uv-receipt.toml for get-h3-lore names v0.3.2 and the installed dist-info METADATA reads Version: 0.3.2; a live lore command run from /tmp with the installed tool exits 0 and its output is recorded. FAILIF: the receipt or dist-info still names v0.3.1, or the live command errors, or any tag/release/version-stamp in the repository changed.**
  - Host re-pin verified live. (1) ~/.local/share/uv/tools/get-h3-lore/uv-receipt.toml pins `git = "https://github.com/get-h3/lore?rev=v0.3.2"` — names v0.3.2. (2) .../get_h3_lore-0.3.2.dist-info/METADATA reads `Version: 0.3.2`. (3) direct_url.json shows commit_id=988ea4b7c39bdc6dd4911da8ea64f311c2117aef (the v0.3.2 tag peel) + requested_revision=v0.3.2, proving the install resolved to the v0.3.2 tag, not the default branch. (4) live `cd /tmp && ~/.local/bin/lore match "disk pressure corrupted the sqlite database"` -> exit 0, output `disk-pressure-corruption	confidence=0.90	evidence: signature:disk pressure corrupt; keyword:disk pressure; keyword:corrupt`. (5) importlib.metadata.version('get-h3-lore')=0.3.2; `uv tool list` -> get-h3-lore v0.3.2. FAILIF all clear: receipt/dist-info name v0.3.2 (not v0.3.1); live command exits 0 (no error); version stamps unchanged (pyproject.toml version=0.3.3, lore/__init__.py __version__=0.3.3 — the post-cut dev stamp set in 65f695a before this task); tags unchanged (v0.3.2 pre-existing from RELEASE-LORE-015).

## Pipeline Stages

- ✓ **tier1**
  -   ✓ lint: scanners: nice=nice -n 10
  ✓ secrets: secrets: scanners=gitleaks+builtin cross-check
  ✓ tests: scanners: nice=nice -n 10
- ✓ **tier2**
  - COMPLETE
  ✓ PROOF: uv-receipt.toml for get-h3-lore names v0.3.2 and the installed dist-info METADATA reads Version: 0.3.2; a live lore command run from /tmp with the installed tool exits 0 and its output is recorded. FAILIF: the receipt or dist-info still names v0.3.1, or the live command errors, or any tag/release/version-stamp in the repository changed. [band: pass]: Host re-pin verified live. (1) ~/.local/share/uv/tools/get-h3-lore/uv-receipt.toml pins `git = "https://github.com/get-h3/lore?rev=v0.3.2"` — names v0.3.2. (2) .../get_h3_lore-0.3.2.dist-info/METADATA reads `Version: 0.3.2`. (3) direct_url.json shows commit_id=988ea4b7c39bdc6dd4911da8ea64f311c2117aef (the v0.3.2 tag peel) + requested_revision=v0.3.2, proving the install resolved to the v0.3.2 tag, not the default branch. (4) live `cd /tmp && ~/.local/bin/lore match "disk pressure corrupted the sqlite database"` -> exit 0, output `disk-pressure-corruption	confidence=0.90	evidence: signature:disk pressure corrupt; keyword:disk pressure; keyword:corrupt`. (5) importlib.metadata.version('get-h3-lore')=0.3.2; `uv tool list` -> get-h3-lore v0.3.2. FAILIF all clear: receipt/dist-info name v0.3.2 (not v0.3.1); live command exits 0 (no error); version stamps unchanged (pyproject.toml version=0.3.3, lore/__init__.py __version__=0.3.3 — the post-cut dev stamp set in 65f695a before this task); tags unchanged (v0.3.2 pre-existing from RELEASE-LORE-015).
The host uv-tool re-pin of get-h3-lore to v0.3.2 is genuinely done and correct (receipt, dist-info, and direct_url.json all confirm v0.3.2 at tag commit 988ea4b, live command exits 0), with no tag/release/version-stamp changed — though the board row remains status=pending with no close note recording the proof.
- ✓ **fix_verification**
  - fix_verification: 0 finding(s) verified

## Summary

Stage tier1: PASS
    ✓ lint: scanners: nice=nice -n 10
  ✓ secrets: secrets: scanners=gitleaks+builtin cross-check
  ✓ tests: scanners: nice=nice -n 10

Stage tier2: PASS
  COMPLETE
  ✓ PROOF: uv-receipt.toml for get-h3-lore names v0.3.2 and the installed dist-info METADATA reads Version: 0.3.2; a live lore command run from /tmp with the installed tool exits 0 and its output is recorded. FAILIF: the receipt or dist-info still names v0.3.1, or the live command errors, or any tag/release/version-stamp in the repository changed. [band: pass]: Host re-pin verified live. (1) ~/.local/share/uv/tools/get-h3-lore/uv-receipt.toml pins `git = "https://github.com/get-h3/lore?rev=v0.3.2"` — names v0.3.2. (2) .../get_h3_lore-0.3.2.dist-info/METADATA reads `Version: 0.3.2`. (3) direct_url.json shows commit_id=988ea4b7c39bdc6dd4911da8ea64f311c2117aef (the v0.3.2 tag peel) + requested_revision=v0.3.2, proving the install resolved to the v0.3.2 tag, not the default branch. (4) live `cd /tmp && ~/.local/bin/lore match "disk pressure corrupted the sqlite database"` -> exit 0, output `disk-pressure-corruption	confidence=0.90	evidence: signature:disk pressure corrupt; keyword:disk pressure; keyword:corrupt`. (5) importlib.metadata.version('get-h3-lore')=0.3.2; `uv tool list` -> get-h3-lore v0.3.2. FAILIF all clear: receipt/dist-info name v0.3.2 (not v0.3.1); live command exits 0 (no error); version stamps unchanged (pyproject.toml version=0.3.3, lore/__init__.py __version__=0.3.3 — the post-cut dev stamp set in 65f695a before this task); tags unchanged (v0.3.2 pre-existing from RELEASE-LORE-015).
The host uv-tool re-pin of get-h3-lore to v0.3.2 is genuinely done and correct (receipt, dist-info, and direct_url.json all confirm v0.3.2 at tag commit 988ea4b, live command exits 0), with no tag/release/version-stamp changed — though the board row remains status=pending with no close note recording the proof.

Stage fix_verification: PASS
  fix_verification: 0 finding(s) verified

Review scope: repo-read (whole worktree; criteria source: task)

Overall: PASS ✓
