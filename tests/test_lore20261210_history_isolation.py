"""Regression: the QA audit must not write lint history to its checkout."""

import os
import shutil
import subprocess
import sys
from pathlib import Path


def test_qa_audit_does_not_write_checkout_history(tmp_path):
    source = Path(__file__).resolve().parents[1]
    clone = tmp_path / "clone"
    subprocess.run(
        ["git", "clone", "--quiet", "--no-hardlinks", str(source), str(clone)],
        check=True,
    )
    # Include uncommitted changes to the module under test, as well as committed
    # ones, so this guard also works before the fix is committed.
    module = Path("tests/test_lore016_qa_audit.py")
    shutil.copyfile(source / module, clone / module)
    env = os.environ.copy()
    env["PYTHONPATH"] = str(clone)
    result = subprocess.run(
        [sys.executable, "-m", "pytest", "-q", str(module)],
        cwd=clone,
        env=env,
        capture_output=True,
        text=True,
        check=False,
    )
    assert result.returncode == 0, result.stdout + result.stderr
    assert not (clone / ".lore/validate-history.jsonl").exists(), (
        "QA audit wrote stub validation history into the checkout"
    )
