"""Regression test for QA-LORE-7: no tracked file may be gitignored.

The local-scratch rule ``*.log`` shadowed 10 tracked evidence files under
``docs/qa/evidence/`` (run9 and run14). If one of those tracked files were
ever deleted, ``git add -A`` could never re-add it, because the ignore rule
blocks re-adding untracked paths that match — silently dropping product
evidence from every export that regenerates it.

The fix adds a negation ``!docs/qa/evidence/**/*.log`` immediately after the
scratch rule in .gitignore; this test proves NO tracked file is ignored, so
the shadowing shape can never recur for any tracked path.
"""

import shutil
import subprocess
from pathlib import Path

import pytest

REPO_ROOT = Path(__file__).resolve().parent.parent
EVIDENCE_PREFIX = "docs/qa/evidence/"
EVIDENCE_RUNS = ("docs/qa/evidence/run9/", "docs/qa/evidence/run14/")


def _git(
    *args: str, cwd: Path = REPO_ROOT, stdin: str | None = None
) -> subprocess.CompletedProcess[str]:
    """Run a git command (subprocess style of test_count_guard)."""
    try:
        return subprocess.run(
            ["git", *args],
            cwd=cwd,
            input=stdin,
            capture_output=True,
            text=True,
            timeout=60,
            check=False,
        )
    except FileNotFoundError:
        pytest.skip("git is genuinely unavailable on this box")


def test_no_tracked_file_is_gitignored() -> None:
    """QA-LORE-7 regression: git check-ignore must be empty over git ls-files.

    Feeds every tracked path to ``git check-ignore --stdin`` and asserts the
    ignored set is empty (exit code 1 = none of the input paths are ignored).
    A non-empty result means a tracked file is shadowed by an ignore rule:
    deletable and unrecoverable via ``git add -A``.
    """
    tracked = [
        line for line in (_git("ls-files").stdout or "").splitlines() if line.strip()
    ]
    assert tracked, "git ls-files returned no tracked files"

    proc = _git("check-ignore", "--stdin", stdin="\n".join(tracked) + "\n")
    # check-ignore exits 0 when at least one input path is ignored, 1 when
    # none are, 128 on usage/error.
    assert proc.returncode == 1, (
        f"git check-ignore rc={proc.returncode}; ignored tracked files: "
        f"{proc.stdout.strip()}\nstderr: {proc.stderr.strip()}"
    )
    ignored = [line for line in proc.stdout.splitlines() if line.strip()]
    assert ignored == [], f"tracked files shadowed by .gitignore rules: {ignored}"


def _make_evidence_replica(tmp_path: Path) -> Path:
    """Build a tmp git repo replicating the real .gitignore's log rules.

    One synthetic evidence log is committed (proving the negation rule
    unblocks ``git add`` for a fresh evidence path — the exact QA-LORE-7
    failure shape), a second stays untracked (proving a NEW evidence log
    is unignored too), and one control scratch log outside the evidence
    prefix stays ignored (proving the replica actually exercises the
    ``*.log`` scratch rule, so an "unignored" result is not vacuous).
    """
    repo = tmp_path / "evidence-replica"
    evidence_dir = repo / "docs" / "qa" / "evidence" / "run-synth"
    evidence_dir.mkdir(parents=True)
    shutil.copyfile(REPO_ROOT / ".gitignore", repo / ".gitignore")

    (evidence_dir / "tracked-synthetic.log").write_text(
        "committed synthetic evidence\n", encoding="utf-8"
    )
    (evidence_dir / "fresh-synthetic.log").write_text(
        "untracked synthetic evidence\n", encoding="utf-8"
    )
    (repo / "scratch.log").write_text("control scratch log\n", encoding="utf-8")

    _git("init", "-q", cwd=repo)
    add = _git("add", "docs/qa/evidence/run-synth/tracked-synthetic.log", cwd=repo)
    assert add.returncode == 0, (
        "git add rejected a synthetic evidence log — the negation rule is "
        f"not unblocking fresh evidence paths: {add.stderr.strip()}"
    )
    commit = _git(
        "-c",
        "commit.gpgsign=false",
        "-c",
        "user.name=lore-qa-test",
        "-c",
        "user.email=lore-qa-test@example.invalid",
        "commit",
        "-qm",
        "synthetic evidence log",
        cwd=repo,
    )
    assert commit.returncode == 0, (
        f"synthetic evidence commit failed: {commit.stderr.strip()}"
    )
    return repo


def test_qa_evidence_logs_tracked_and_not_ignored(tmp_path: Path) -> None:
    """Evidence logs exist, are unignored, and STAY unignored as they grow.

    QA-LORE-7 protects the ``docs/qa/evidence/*.log`` family: the ``*.log``
    scratch rule must never shadow a tracked evidence log (that makes it
    deletable and unre-addable via ``git add -A``). The tracked set is
    DERIVED from ``git ls-files`` and re-checked through ``git check-ignore
    --stdin`` — deliberately with no global count pin, so new evidence runs
    (a good thing) cannot turn this test red. run9/run14 — the runs the
    original shadowing hit — must keep at least one log each.

    The monotone property — a NEW evidence log is also unignored — is
    proven against a synthetic extra log in a tmp_path replica of the
    real .gitignore rules, so this test never writes docs/qa/evidence/.
    """
    tracked = [
        line for line in (_git("ls-files").stdout or "").splitlines() if line.strip()
    ]
    evidence_logs = sorted(
        path
        for path in tracked
        if path.startswith(EVIDENCE_PREFIX) and path.endswith(".log")
    )
    assert evidence_logs, (
        "no tracked evidence logs under docs/qa/evidence — QA-LORE-7 "
        "protection is vacuous with an empty protected set"
    )
    for run_dir in EVIDENCE_RUNS:
        assert any(path.startswith(run_dir) for path in evidence_logs), (
            f"no tracked evidence logs under {run_dir}: {evidence_logs}"
        )

    proc = _git("check-ignore", "--stdin", stdin="\n".join(evidence_logs) + "\n")
    assert proc.returncode == 1, (
        f"evidence logs still ignored (rc={proc.returncode}): {proc.stdout.strip()}"
    )
    ignored = [line for line in proc.stdout.splitlines() if line.strip()]
    assert ignored == [], f"evidence logs shadowed by .gitignore: {ignored}"

    # Monotone property: the negation rule must keep evidence logs
    # unignored no matter how many exist. Proven with a synthetic extra
    # log in a tmp replica — never by writing docs/qa/evidence/.
    replica = _make_evidence_replica(tmp_path)
    synthetic = (
        "docs/qa/evidence/run-synth/tracked-synthetic.log\n"
        "docs/qa/evidence/run-synth/fresh-synthetic.log\n"
    )
    synth_proc = _git("check-ignore", "--stdin", cwd=replica, stdin=synthetic)
    assert synth_proc.returncode == 1, (
        "synthetic evidence logs ignored in .gitignore replica "
        f"(rc={synth_proc.returncode}): {synth_proc.stdout.strip()}"
    )
    control = _git("check-ignore", "scratch.log", cwd=replica)
    assert control.returncode == 0 and control.stdout.strip() == "scratch.log", (
        f"control scratch log NOT ignored in replica (rc={control.returncode}, "
        f"stdout={control.stdout.strip()!r}): replica does not exercise the "
        "*.log scratch rule, so the unignored result above proves nothing"
    )
