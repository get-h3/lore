# Verdict: QA-LORE-9

**Task:** chaos-errorpath false green: argparse missing-subcommand output graded as missing-config OK
**Evaluated:** 2026-12-11T08:31:23.963990
**Result:** ✓ PASS (DEGRADED — skipped checks)

## Pipeline Stages

- ✓ **tier1**
  -   ✓ secrets: secrets: scanners=gitleaks+builtin cross-check
  ✓ tests: scanners: nice=nice -n 10
- ✓ **tier2**
  - INCOMPLETE
  ✗ Coverage FAILED — ungraded: PROOF: bash tests/test_bunker_qa_errorpath.sh (new fixture battery in the graded tree) exits 0 and proves, against the graded tree's bunker-qa.sh: (a) the exact argparse ep.log bytes from QA-LORE-9 evidence qa-20261126T183124Z ("usage: lore [-h] {match,consult,compile,validate,gate,absorb,show,audit} ..." + "lore: error: the following arguments are required: command", rc=2, probe_started=yes) grade INFO as a CLI-usage arm, never OK; (b) a genuine missing-config stderr naming the artifact (rc=1, no usage line) still grades OK; (c) panic/traceback grades FAIL; (d) toolchain refusal grades INFO; (e) usage-line {a,b,c} choice extraction yields the first choice for the stage-2 probe. FAILIF: the argparse fixture grades OK, any listed grade regresses, or the battery is edited to mute expectations. PROOF: bash -n bunker-qa.sh exits 0 on the graded tree and the chaos-errorpath harvest mapping includes ep2.log while the cell token stays exactly chaos-errorpath. FAILIF: bash -n fails, ep2.log is absent from the mapping, or the cell token is renamed (owed-cell accounting breaks). PROOF: the bare-BIN stage-1 grade arm that emitted OK "clean error on missing config (rc=2)" for usage-arm output is reachable only for logs that are NOT usage arms (fixture 1b). FAILIF: grep of the graded ep_grade shows the OK branch can still fire when cli_usage_arm matches.
Evaluator error: LLM call failed: LLM request failed after 3 attempts (provider=openai model=glm-5.3-flash url=https://api.z.ai/api/coding/paas/v4/chat/completions key=<GITREINS_LLM_API_KEY>) — last error: 429 Client Error: Too Many Requests for url: https://api.z.ai/api/coding/paas/v4/chat/completions
- ✓ **fix_verification**
  - fix_verification: 0 finding(s) verified

## Summary

Stage tier1: PASS
    ✓ secrets: secrets: scanners=gitleaks+builtin cross-check
  ✓ tests: scanners: nice=nice -n 10

Stage tier2: PASS
  INCOMPLETE
  ✗ Coverage FAILED — ungraded: PROOF: bash tests/test_bunker_qa_errorpath.sh (new fixture battery in the graded tree) exits 0 and proves, against the graded tree's bunker-qa.sh: (a) the exact argparse ep.log bytes from QA-LORE-9 evidence qa-20261126T183124Z ("usage: lore [-h] {match,consult,compile,validate,gate,absorb,show,audit} ..." + "lore: error: the following arguments are required: command", rc=2, probe_started=yes) grade INFO as a CLI-usage arm, never OK; (b) a genuine missing-config stderr naming the artifact (rc=1, no usage line) still grades OK; (c) panic/traceback grades FAIL; (d) toolchain refusal grades INFO; (e) usage-line {a,b,c} choice extraction yields the first choice for the stage-2 probe. FAILIF: the argparse fixture grades OK, any listed grade regresses, or the battery is edited to mute expectations. PROOF: bash -n bunker-qa.sh exits 0 on the graded tree and the chaos-errorpath harvest mapping includes ep2.log while the cell token stays exactly chaos-errorpath. FAILIF: bash -n fails, ep2.log is absent from the mapping, or the cell token is renamed (owed-cell accounting breaks). PROOF: the bare-BIN stage-1 grade arm that emitted OK "clean error on missing config (rc=2)" for usage-arm output is reachable only for logs that are NOT usage arms (fixture 1b). FAILIF: grep of the graded ep_grade shows the OK branch can still fire when cli_usage_arm matches.
Evaluator error: LLM call failed: LLM request failed after 3 attempts (provider=openai model=glm-5.3-flash url=https://api.z.ai/api/coding/paas/v4/chat/completions key=<GITREINS_LLM_API_KEY>) — last error: 429 Client Error: Too Many Requests for url: https://api.z.ai/api/coding/paas/v4/chat/completions

Stage fix_verification: PASS
  fix_verification: 0 finding(s) verified

Review scope: repo-read (whole worktree; criteria source: task)

Overall: PASS ✓
