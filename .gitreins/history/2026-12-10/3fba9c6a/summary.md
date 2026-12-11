# Verdict: RELEASE-LORE-014

**Task:** Host uv-tool install of get-h3-lore pinned at published latest v0.3.1
**Evaluated:** 2026-12-10T23:52:40.915501
**Result:** ✓ PASS

## Criteria

- ✓ **PROOF: On the kara host, the uv tool receipt for get-h3-lore pins rev=v0.3.1, the installed dist-info reads Version 0.3.1, and gateway-drain-window	confidence=0.90	evidence: signature:drain 503; keyword:503; keyword:drain answers from the installed CLI. No release cut, tag, publish, or version bump occurs. FAILIF: the receipt pins any rev other than v0.3.1, the installed version is not 0.3.1, or the CLI fails its smoke.**
  - Receipt ~/.local/share/uv/tools/get-h3-lore/uv-receipt.toml pins git = "https://github.com/get-h3/lore?rev=v0.3.1". Installed dist-info get_h3_lore-0.3.1.dist-info/METADATA reads "Version: 0.3.1"; importlib.metadata from /tmp confirms version 0.3.1 (path .../get_h3_lore-0.3.1.dist-info). CLI smoke `~/.local/bin/lore match "drain 503"` outputs exactly "gateway-drain-window	confidence=0.90	evidence: signature:drain 503; keyword:503; keyword:drain" (tabs confirmed via cat -A). No release action: latest remote tag is v0.3.1 (a963bd3), no v0.3.2 tag exists; working-tree 0.3.2 is the pre-existing post-cut dev-cycle bump (commit f3263b5).
- ✓ **The installed CLI binary (~/.local/bin/lore) resolves to the uv-tool install (get-h3-lore/bin/lore), not the repo's dev checkout, so the smoke test exercises the installed v0.3.1 tool.**
  - readlink -f ~/.local/bin/lore -> /home/kara/.local/share/uv/tools/get-h3-lore/bin/lore; shebang is the tool's own python; smoke run from /tmp (neutral cwd) still returns the expected gateway-drain-window line, ruling out the repo's 0.3.2 egg-info shadowing.

## Pipeline Stages

- ✓ **tier1**
  -   ✓ lint: scanners: nice=nice -n 10
  ✓ secrets: secrets: scanners=gitleaks+builtin cross-check
  ✓ tests: scanners: nice=nice -n 10
- ✓ **tier2**
  - COMPLETE
  ✓ PROOF: On the kara host, the uv tool receipt for get-h3-lore pins rev=v0.3.1, the installed dist-info reads Version 0.3.1, and gateway-drain-window	confidence=0.90	evidence: signature:drain 503; keyword:503; keyword:drain answers from the installed CLI. No release cut, tag, publish, or version bump occurs. FAILIF: the receipt pins any rev other than v0.3.1, the installed version is not 0.3.1, or the CLI fails its smoke. [band: pass]: Receipt ~/.local/share/uv/tools/get-h3-lore/uv-receipt.toml pins git = "https://github.com/get-h3/lore?rev=v0.3.1". Installed dist-info get_h3_lore-0.3.1.dist-info/METADATA reads "Version: 0.3.1"; importlib.metadata from /tmp confirms version 0.3.1 (path .../get_h3_lore-0.3.1.dist-info). CLI smoke `~/.local/bin/lore match "drain 503"` outputs exactly "gateway-drain-window	confidence=0.90	evidence: signature:drain 503; keyword:503; keyword:drain" (tabs confirmed via cat -A). No release action: latest remote tag is v0.3.1 (a963bd3), no v0.3.2 tag exists; working-tree 0.3.2 is the pre-existing post-cut dev-cycle bump (commit f3263b5).
  ✓ The installed CLI binary (~/.local/bin/lore) resolves to the uv-tool install (get-h3-lore/bin/lore), not the repo's dev checkout, so the smoke test exercises the installed v0.3.1 tool. [band: pass]: readlink -f ~/.local/bin/lore -> /home/kara/.local/share/uv/tools/get-h3-lore/bin/lore; shebang is the tool's own python; smoke run from /tmp (neutral cwd) still returns the expected gateway-drain-window line, ruling out the repo's 0.3.2 egg-info shadowing.
The kara host's uv-tool install of get-h3-lore is correctly pinned at published v0.3.1 with matching dist-info version and a passing CLI smoke, and no release cut/tag/publish/version bump occurred.
- ✓ **fix_verification**
  - fix_verification: 0 finding(s) verified

## Summary

Stage tier1: PASS
    ✓ lint: scanners: nice=nice -n 10
  ✓ secrets: secrets: scanners=gitleaks+builtin cross-check
  ✓ tests: scanners: nice=nice -n 10

Stage tier2: PASS
  COMPLETE
  ✓ PROOF: On the kara host, the uv tool receipt for get-h3-lore pins rev=v0.3.1, the installed dist-info reads Version 0.3.1, and gateway-drain-window	confidence=0.90	evidence: signature:drain 503; keyword:503; keyword:drain answers from the installed CLI. No release cut, tag, publish, or version bump occurs. FAILIF: the receipt pins any rev other than v0.3.1, the installed version is not 0.3.1, or the CLI fails its smoke. [band: pass]: Receipt ~/.local/share/uv/tools/get-h3-lore/uv-receipt.toml pins git = "https://github.com/get-h3/lore?rev=v0.3.1". Installed dist-info get_h3_lore-0.3.1.dist-info/METADATA reads "Version: 0.3.1"; importlib.metadata from /tmp confirms version 0.3.1 (path .../get_h3_lore-0.3.1.dist-info). CLI smoke `~/.local/bin/lore match "drain 503"` outputs exactly "gateway-drain-window	confidence=0.90	evidence: signature:drain 503; keyword:503; keyword:drain" (tabs confirmed via cat -A). No release action: latest remote tag is v0.3.1 (a963bd3), no v0.3.2 tag exists; working-tree 0.3.2 is the pre-existing post-cut dev-cycle bump (commit f3263b5).
  ✓ The installed CLI binary (~/.local/bin/lore) resolves to the uv-tool install (get-h3-lore/bin/lore), not the repo's dev checkout, so the smoke test exercises the installed v0.3.1 tool. [band: pass]: readlink -f ~/.local/bin/lore -> /home/kara/.local/share/uv/tools/get-h3-lore/bin/lore; shebang is the tool's own python; smoke run from /tmp (neutral cwd) still returns the expected gateway-drain-window line, ruling out the repo's 0.3.2 egg-info shadowing.
The kara host's uv-tool install of get-h3-lore is correctly pinned at published v0.3.1 with matching dist-info version and a passing CLI smoke, and no release cut/tag/publish/version bump occurred.

Stage fix_verification: PASS
  fix_verification: 0 finding(s) verified

Review scope: repo-read (whole worktree; criteria source: task+derived)

Overall: PASS ✓
