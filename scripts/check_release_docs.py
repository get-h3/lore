"""Check current release documentation against version stamps and local git tags.

Fetch all tags first. Git tags do not establish that GitHub Release objects exist.
--self-test exercises stale README, missing inventory, and wrong commit controls.
"""

from __future__ import annotations

import ast
import re
import subprocess
import sys
import tomllib
from datetime import UTC, datetime
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
TAG = re.compile(r"v(\d+)\.(\d+)\.(\d+)")
ENTRY = re.compile(
    r"^- `(v\d+\.\d+\.\d+)` \((\d{4}-\d{2}-\d{2}), commit `([0-9a-f]{7,40})`\)$",
    re.MULTILINE,
)


def section(text: str, title: str) -> str:
    match = re.search(
        rf"^## {re.escape(title)}\s*\n(.*?)(?=^## |\Z)", text, re.MULTILINE | re.DOTALL
    )
    if not match:
        raise ValueError(f"missing {title} section")
    return match.group(1)


def check(
    readme: str, release: str, project: str, init: str, tags: dict[str, tuple[str, str]]
) -> list[str]:
    errors = []
    if project != init:
        errors.append("pyproject.toml and lore/__init__.py version stamps disagree")
    if not tags:
        raise ValueError("no numeric release tags found; fetch tags before checking")
    latest = max(tags, key=lambda tag: tuple(map(int, TAG.fullmatch(tag).groups())))
    status = section(readme, "Status")
    state = "released" if f"v{project}" in tags else "unreleased"
    if f"Development version stamp **{project}** is {state}." not in status:
        errors.append(
            f"README development stamp or release state does not match {project} ({state})"
        )
    if f"Latest release tag: **{latest}**" not in status:
        errors.append(f"README latest release tag does not match {latest}")
    inventory = ENTRY.findall(section(release, "Tag namespace"))
    names = [tag for tag, _, _ in inventory]
    if len(names) != len(set(names)):
        errors.append("release inventory contains duplicate tags")
    if set(names) != set(tags):
        errors.append(
            f"release inventory tags differ from git tags: documented={sorted(set(names))}, git={sorted(tags)}"
        )
    for tag, date, commit in inventory:
        if tag in tags and (
            date != tags[tag][1] or not tags[tag][0].startswith(commit)
        ):
            errors.append(f"release inventory date or commit does not match {tag}")
    return errors


def git(*args: str) -> str:
    return subprocess.run(
        ["git", *args], cwd=ROOT, check=True, capture_output=True, text=True
    ).stdout.strip()


def main() -> int:
    if sys.argv[1:] not in ([], ["--self-test"]):
        print(
            "usage: python scripts/check_release_docs.py [--self-test]", file=sys.stderr
        )
        return 2
    try:
        project = tomllib.loads((ROOT / "pyproject.toml").read_text())["project"][
            "version"
        ]
        tree = ast.parse((ROOT / "lore/__init__.py").read_text())
        init = next(
            ast.literal_eval(node.value)
            for node in tree.body
            if isinstance(node, ast.Assign)
            and any(
                isinstance(target, ast.Name) and target.id == "__version__"
                for target in node.targets
            )
        )
        tags = {}
        for tag in git("tag", "-l", "v*").splitlines():
            if TAG.fullmatch(tag):
                commit = git("rev-parse", "--verify", f"refs/tags/{tag}^{{commit}}")
                date = git(
                    "for-each-ref",
                    "--format=%(taggerdate:iso-strict)",
                    f"refs/tags/{tag}",
                )
                if not date:
                    raise ValueError(
                        f"{tag} is not an annotated tag with a tagger date"
                    )
                tags[tag] = (
                    commit,
                    datetime.fromisoformat(date).astimezone(UTC).date().isoformat(),
                )
        readme = (ROOT / "README.md").read_text()
        release = (ROOT / "docs/RELEASE.md").read_text()
        errors = check(readme, release, project, init, tags)
        if sys.argv[1:]:
            latest = max(
                tags, key=lambda tag: tuple(map(int, TAG.fullmatch(tag).groups()))
            )
            stale_readme = readme.replace(
                f"Development version stamp **{project}**",
                "Development version stamp **0.0.0**",
            )
            wrong_state = readme.replace(
                f"Development version stamp **{project}** is {'released' if f'v{project}' in tags else 'unreleased'}.",
                f"Development version stamp **{project}** is {'unreleased' if f'v{project}' in tags else 'released'}.",
            )
            stale_latest = readme.replace(
                f"Latest release tag: **{latest}**", "Latest release tag: **v0.0.0**"
            )
            stale_release = re.sub(
                rf"^- `{re.escape(latest)}`.*\n", "", release, flags=re.MULTILINE
            )
            wrong_commit = re.sub(
                rf"(^- `{re.escape(latest)}` \(\d{{4}}-\d{{2}}-\d{{2}}, commit `)[0-9a-f]+",
                r"\g<1>0000000",
                release,
                flags=re.MULTILINE,
            )
            for label, fixture_readme, fixture_release in (
                ("stale README", stale_readme, release),
                ("incorrect release state", wrong_state, release),
                ("stale latest release", stale_latest, release),
                ("missing latest tag", readme, stale_release),
                ("wrong tag commit", readme, wrong_commit),
            ):
                failures = check(fixture_readme, fixture_release, project, init, tags)
                if not failures:
                    raise ValueError(f"negative control unexpectedly passed: {label}")
                print(f"PASS: {label} fixture rejected: {'; '.join(failures)}")
    except (
        OSError,
        ValueError,
        KeyError,
        StopIteration,
        subprocess.SubprocessError,
    ) as exc:
        print(f"ERROR: cannot check release documentation: {exc}", file=sys.stderr)
        return 2
    if errors:
        for error in errors:
            print(f"FAIL: {error}", file=sys.stderr)
        return 1
    print(
        "PASS: README and release inventory match version stamps and local git tags (GitHub Release objects not checked)"
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
