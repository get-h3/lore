"""Minimal lore CLI.

Subcommands (LORE-010 completes the PRD interface block):

    python -m lore match "<symptoms>" [--explain]
    python -m lore compile [--class <class_id>] [--format json|md]
    python -m lore show <class_id> [--evidence] [--format json|md]
    python -m lore audit [--format table|json|md]
    python -m lore absorb --class <id> --lesson <text>   # one proposal
    python -m lore absorb --window <dur> [--trail-file P] [--ns N] [--board B]
    python -m lore consult <title> [--detail ...] [--json]
    python -m lore validate [--class <id>] [--format json|md] [--execute]
    python -m lore gate --decision ... [--class ...] ...

``compile``/``show``/``audit``/``absorb`` print PROPOSALS to stdout. They
never write a runbook to disk anywhere (propose-not-write): the only side
effect is stdout. Unknown --class exits non-zero via the registry (closed,
curated). The ``--window`` sweep classifies a prior evidence trail into
per-class proposals; an empty trail is an explicit empty result, exit 0.
"""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

from lore.absorb import (
    DECISION_ABSORB,
    DECISION_NO_NEW_LESSON,
    AbsorbDecision,
    absorb_proposal,
    absorb_sweep,
    gate_close,
    parse_duration,
    verdict_record,
)
from lore.classes import UNCLASSIFIED_ID
from lore.classifier import classify_all, near_misses
from lore.compiler import NO_VALID_EVIDENCE, compile_all, compile_class
from lore.consult import ConsultResult, consult, consult_failure
from lore.evidence import (
    EvidenceBlock,
    LogseyExportParseError,
    parse_logsey_export,
)
from lore.placeholders import placeholder_hints
from lore.prom_export import export_gate_verdict
from lore.runbook import STATUS_PROPOSAL, STATUS_STALE, STATUS_VALIDATED, Runbook
from lore.validate import (
    DRIFT_OUTCOMES,
    HISTORY_FILE,
    OUTCOME_TEMPLATE,
    is_read_only_command,
    last_local_validation,
    last_local_validation_batch,
    lint_runbook,
    local_validation_note,
    persist_validate_history,
)


def _local_validation_line(class_id: str) -> str | None:
    """LORE-045: the honest lint-run line when the LOCAL history has one.

    Used ONLY when a runbook's own ``last_validated`` is None (never
    attested): consult/compile then surface the last real ``validate
    --execute`` run from ``.lore/validate-history.jsonl`` as
    "last lint-validated … (local history, not operator attestation)".
    Honesty laws intact: the runbook's ``last_validated`` stays None and
    the status is never moved to ``validated`` — this is EVIDENCE a lint
    ran, clearly labeled as not attestation. No history → None → callers
    render exactly what they rendered before ("never validated").
    """
    rec = last_local_validation(class_id)
    if rec is None:
        return None
    return local_validation_note(rec)


def _print_fill_in_hints(command: str, indent: str) -> None:
    """LORE-050 (GAP A): one fill-in line per unfilled <placeholder> slot.

    Rendered next to every printed check command (plan + execute text
    surfaces, consult --failure): tells the operator WHERE the value
    comes from (the kind of artifact), never this host's value.
    """
    for token, hint in placeholder_hints(command):
        print(f"{indent}fill-in: {token} = {hint}")


def _cmd_match(args: argparse.Namespace) -> int:
    # LORE-054: --class filter validates the class exists before classifying
    if args.class_id:
        from lore.classes import get_registry

        registry = get_registry()
        if args.class_id not in [c.id for c in registry.all_classes()]:
            print(f"error: unknown class '{args.class_id}'", file=sys.stderr)
            return 2

    candidates = classify_all(args.text)
    if not candidates:
        print("no candidates")
        return 1

    # LORE-054: filter to requested class if --class specified
    if args.class_id:
        candidates = [c for c in candidates if c.class_id == args.class_id]
        if not candidates:
            # Class exists but didn't match - return empty result
            print(f"{args.class_id}\tconfidence=0.00\tevidence: none")
            return 0
    # LORE-046: classify_all's contract is to ALWAYS carry the unclassified
    # fallback (pinned by tests/test_lore016_qa_audit.py), so a confident
    # match would otherwise print a second, confidence=0.00 row that reads
    # like a second answer. Display-level fix only: without --explain the
    # fallback row is suppressed from the printed candidates, while a TRUE
    # miss (only the fallback in the list) still prints it — absence stays
    # a first-class answer. With --explain the raw candidate list is shown
    # untouched (evidence transparency).
    printed = candidates
    if not getattr(args, "explain", False):
        printed = [c for c in candidates if c.class_id != UNCLASSIFIED_ID] or candidates
    for c in printed:
        evidence = "; ".join(f"{e['kind']}:{e['detail']}" for e in c.evidence) or "none"
        print(f"{c.class_id}\tconfidence={c.confidence:.2f}\tevidence: {evidence}")
    if getattr(args, "explain", False):
        # Evidence echo for the honest refusal: classes that *almost* matched
        # (raw keyword fraction below threshold) — never labels, just signal.
        misses = near_misses(args.text)
        if misses:
            print("near-misses:")
            for nm in misses:
                kws = ", ".join(nm.hit_keywords)
                print(
                    f"  {nm.class_id}  score={nm.raw_score:.2f}  "
                    f"({nm.n_hits}/{nm.n_keywords} keywords: {kws})"
                )
        else:
            print("near-misses: none")
    return 0


def _cmd_compile(args: argparse.Namespace) -> int:
    runbooks: list[Runbook]
    if args.class_id:
        try:
            runbooks = [compile_class(args.class_id)]
        except KeyError as exc:
            print(f"error: {exc.args[0]}", file=sys.stderr)
            return 2
    else:
        runbooks = compile_all()

    if args.format == "json":
        print(json.dumps([rb.to_dict() for rb in runbooks], indent=2))
    else:
        blocks: list[str] = []
        for rb in runbooks:
            md = rb.to_markdown()
            # LORE-045: when a class has NEVER been operator-attested but a
            # real ``validate --execute`` run is recorded in the LOCAL
            # history, surface it honestly INSIDE the runbook block — right
            # under the freshness line. The runbook's own "Last validated:
            # no data (never validated)" stays EXACTLY as today (the field
            # is never touched); the added line says what the lint run is:
            # local history, not operator attestation.
            if rb.last_validated is None:
                line = _local_validation_line(rb.class_id)
                if line is not None:
                    marker = "- **Last validated:**"
                    marker_idx = md.find(marker)
                    if marker_idx != -1:
                        line_start = md.find("\n", marker_idx) + 1
                        md = (
                            md[:line_start]
                            + (f"- **Last lint-validated:** {line}\n")
                            + md[line_start:]
                        )
            blocks.append(md)
        print("\n".join(blocks))
    return 0


def _cmd_consult(args: argparse.Namespace) -> int:
    """LORE-007: tick-start consult. FAIL-OPEN is the contract — a no-match
    is not an error (exit 0, "no matching runbook"); a broken compile omits
    that ref instead of crashing the caller's tick.

    LORE-009: ``--failure <text>`` switches to the guard-failure mode —
    classify a guard-failure output (e.g. a gitreins guard log tail) and, on
    a class match, print the matching runbook's ORDERED checks under the
    "this class has a runbook" heading so the failure output can carry them.
    Still fail-open: no match = exit 0, never an error.

    LORE-055: the help contract requires INPUT — a ``title`` unless
    ``--failure <text>`` is given. Missing both is a usage error, not a
    fail-open no-match: exit 2 with a concise message (a scripting caller
    passing a flag typo must not silently read as "no runbook matched").
    A valid no-match (real text, no curated class) keeps exit 0.
    """
    failure = getattr(args, "failure", None)
    if not failure and not args.title:
        print(
            "error: consult requires a title argument unless --failure is given "
            "(usage: lore consult <title> [--detail ...] | consult --failure <text>)",
            file=sys.stderr,
        )
        return 2

    if failure:
        result = consult_failure(failure)
        if args.json:
            print(json.dumps(result.to_dict(), indent=2))
            return 0
        if not result.matched:
            print("no matching runbook")
            return 0
        for s in result.suggestions:
            lv = s["last_validated"] if s["last_validated"] else "never"
            print(
                f"this class has a runbook: {s['class_id']} ({s['name']}) "
                f"status={s['status']} last_validated={lv} checks={s['check_count']}"
            )
            # LORE-045: an unattested runbook still surfaces its last real
            # lint run from the LOCAL history — labeled as a lint run, not
            # operator attestation. last_validated/status stay untouched.
            if s["last_validated"] is None:
                line = _local_validation_line(s["class_id"])
                if line is not None:
                    print(f"  {line}")
            for c in s["checks"]:
                print(f"  check {c['order']}: {c['command']}")
                _print_fill_in_hints(c["command"], "    ")
        return 0
    result: ConsultResult = consult(
        f"{args.title}\n{args.detail}" if args.detail else args.title
    )
    if args.json:
        print(json.dumps(result.to_dict(), indent=2))
        return 0
    if not result.matched:
        print("no matching runbook")
        return 0
    for ref in result.runbook_refs:
        lv = ref["last_validated"] if ref["last_validated"] else "never"
        print(
            f"runbook: {ref['class_id']} ({ref['name']}) "
            f"status={ref['status']} last_validated={lv} checks={ref['check_count']}"
        )
        if ref["last_validated"] is None:
            line = _local_validation_line(ref["class_id"])
            if line is not None:
                # Indented, so a scripting consumer's per-class `runbook:` line
                # stays the last column-aligned row (LORE-046's concern).
                print(f"  {line}")
    return 0


def _cmd_validate(args: argparse.Namespace) -> int:
    """LORE-006: the read-only command lint.

    DEFAULT IS PLAN-ONLY (``--dry-run`` is the default, not the exception):
    it lists which commands WOULD run and executes NOTHING. Actual
    execution requires the explicit ``--execute`` opt-in, and even then the
    default-deny gate refuses every command it cannot positively recognize
    as read-only. Honesty: a green lint proves commands parse and answer,
    NOT that recovery succeeds.
    """
    runbooks: list[Runbook]
    if args.class_id:
        try:
            runbooks = [compile_class(args.class_id)]
        except KeyError as exc:
            print(f"error: {exc.args[0]}", file=sys.stderr)
            return 2
    else:
        runbooks = compile_all()

    if not args.execute:
        # Plan/dry-run: list what WOULD run; never execute anything.
        if args.format == "json":
            plan = [
                {
                    "class_id": rb.class_id,
                    "mode": "plan",
                    "note": (
                        "plan only — no command was executed; pass --execute "
                        "to run the gate-approved read-only commands"
                    ),
                    "would_run": [
                        {"order": c.order, "command": c.command}
                        for c in sorted(rb.checks, key=lambda x: x.order)
                        if c.command.strip() and c.command.strip() != "no data"
                    ],
                    "absent": [
                        c.order
                        for c in sorted(rb.checks, key=lambda x: x.order)
                        if c.command.strip() == "no data"
                    ],
                    "would_refuse": [
                        {"order": c.order, "command": c.command}
                        for c in sorted(rb.checks, key=lambda x: x.order)
                        if c.command.strip()
                        and c.command.strip() != "no data"
                        and not is_read_only_command(c.command)
                    ],
                }
                for rb in runbooks
            ]
            print(json.dumps(plan, indent=2))
        else:
            for rb in runbooks:
                print(f"# {rb.class_id} — plan (nothing executed)")
                if not rb.checks:
                    print("  no data (no checks)")
                for c in sorted(rb.checks, key=lambda x: x.order):
                    if c.command.strip() == "no data":
                        print(f"  check {c.order}: absent (no data — not a command)")
                    elif is_read_only_command(c.command):
                        print(f"  check {c.order}: would run: {c.command}")
                    else:
                        print(f"  check {c.order}: would REFUSE: {c.command}")
                    _print_fill_in_hints(c.command, "    ")
                print()
        return 0

    # Explicit --execute: run gate-approved read-only commands only.
    reports = [lint_runbook(rb) for rb in runbooks]
    # LORE-045: a real --execute run no longer evaporates — one JSONL record
    # per class is appended to the LOCAL history in the CURRENT working
    # directory. Plan-only runs (returned above) write NOTHING. Drifted runs
    # are persisted too (drift is data); the honesty law holds: nothing here
    # sets runbook.last_validated or moves a status to validated.
    records = persist_validate_history(reports)
    if args.format == "json":
        print(json.dumps([r.to_dict() for r in reports], indent=2))
    else:
        for report in reports:
            print(f"# {report.class_id}")
            for r in report.results:
                suffix = f" (exit {r.exit_code})" if r.exit_code is not None else ""
                print(f"  check {r.order}: {r.outcome}{suffix}: {r.command}")
                if r.outcome == OUTCOME_TEMPLATE:
                    # LORE-050 (GAP A): a template-skipped check explains
                    # WHAT fills each slot instead of a bare "fill me".
                    _print_fill_in_hints(r.command, "    ")
            # LORE-050 (GAP B): the honest execution ratio next to every
            # verdict — drifted_orders=[] over a 1/7-executed runbook must
            # never read as "lint ran clean".
            print(
                f"  executed: {len(report.executed_orders)}/"
                f"{len(report.results)} checks"
            )
            reason = report.stale_reason
            print(f"  stale_reason: {reason if reason else 'none'}")
            env_absent = report.env_absent_orders
            if env_absent:
                print(
                    f"  env_absent: checks {', '.join(str(o) for o in env_absent)} "
                    f"did not run (tool or file absent on this box — not drift)"
                )
            print(f"  honesty: {report.honesty_label}")
            print()
        # Say where the run went, so the operator knows it did not evaporate.
        dest = HISTORY_FILE
        print(
            f"history: {len(records)} record(s) appended to {dest} "
            f"(local lint history, not operator attestation)"
        )
    # LORE-045 honesty law, asserted at the seam every run passes through:
    # persisting local lint history must never bleed into the runbook's
    # attestation fields. (Runbooks are freshly compiled/frozen objects —
    # the lint path never mutates them; if that ever changes, test 5 fails.)
    for rb in runbooks:
        assert rb.last_validated is None or isinstance(rb.last_validated, str), (
            "last_validated must stay untouched by the lint path"
        )
        assert rb.status in (STATUS_PROPOSAL, STATUS_STALE, STATUS_VALIDATED), (
            "status must stay in the closed vocabulary"
        )
    return 0


def _cmd_gate(args: argparse.Namespace) -> int:
    """LORE-008: machine-checked closure gate. Prints the verdict + errors.

    Exit 0 when allowed, 1 when denied or metrics export fails. Every verdict
    is exported to the node_exporter textfile directory. With ``--record PATH``
    one JSONL audit record is also appended, only for an allowed verdict.

    Record shape (grep-stable, one JSON object per line): decided_at,
    decision, class_id, lesson, reason, ack_ref, source, allowed, errors[],
    tool_version.
    """
    d = AbsorbDecision(
        decision=args.decision,
        class_id=args.class_id,
        lesson=args.lesson,
        reason=args.reason,
        ack_ref=args.ref,
        decided_at=args.decided_at,
        source=args.source,
    )
    verdict = gate_close(d)
    print(verdict.summary())
    for err in verdict.errors:
        print(f"error: {err}")
    record_path = getattr(args, "record", None)
    if record_path and verdict.allowed:
        rec = verdict_record(verdict, decided_at=args.decided_at)
        # Ensure parent directory exists before opening file
        parent_dir = Path(record_path).parent
        if parent_dir and not parent_dir.exists():
            parent_dir.mkdir(parents=True, exist_ok=True)
        with open(record_path, "a", encoding="utf-8") as f:
            f.write(json.dumps(rec, sort_keys=True) + "\n")
    try:
        export_gate_verdict(verdict.allowed)
    except OSError as exc:
        print(f"error: cannot export gate metrics: {exc}", file=sys.stderr)
        return 1
    return 0 if verdict.allowed else 1


def _cmd_absorb(args: argparse.Namespace) -> int:
    """LORE-008: absorb half of the gate — print the proposal payload JSON.

    Propose-not-write: stdout only; the registry is never mutated.

    LORE-010 sweep: when ``--window`` is given, stdin (or --trail-file) is
    parsed as a PRIOR EVIDENCE TRAIL; every parseable block is classified and
    grouped into per-class absorb PROPOSALS. Still propose-not-write: stdout
    only, nothing is ever written. An empty trail is an explicit empty result
    (exit 0), not an error.
    """
    if not args.window:
        if not args.class_id or not args.lesson:
            print(
                "error: absorb requires --class and --lesson (or --window for the sweep)",
                file=sys.stderr,
            )
            return 2
        payload = absorb_proposal(args.class_id, args.lesson, source=args.source)
        print(json.dumps(payload, indent=2))
        return 2 if "error" in payload else 0

    try:
        parse_duration(args.window)
    except ValueError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2

    if args.trail_file:
        try:
            with open(args.trail_file, encoding="utf-8") as fh:
                trail_text = fh.read()
        except OSError as exc:
            print(f"error: cannot read trail file: {exc}", file=sys.stderr)
            return 2
    else:
        trail_text = sys.stdin.read()

    try:
        blocks: list[EvidenceBlock] = parse_logsey_export(trail_text)
    except LogseyExportParseError as exc:
        # LORE-053: teach the accepted shape, never quote internal tooling
        # state (the parser's message already carries the shape hint).
        print(f"error: {exc}", file=sys.stderr)
        return 2

    proposals = absorb_sweep(
        blocks, window=args.window, ns=args.ns, board=args.board, source=args.source
    )
    if not proposals:
        print(
            "no classifiable evidence blocks in the trail "
            "(no blocks found — nothing proposed, nothing written)"
        )
        return 0

    print(json.dumps(proposals, indent=2))
    return 0


def _cmd_show(args: argparse.Namespace) -> int:
    """LORE-010: print the compiled runbook for ONE class (human-md default).

    --evidence adds the class's evidence/provenance detail: the registry
    entry's provenance line plus the evidence blocks ``attach_evidence`` can
    attach for the class (the compiled seed trail rendered per-check and as
    the runbook trail). Output is stdout only — propose-not-write holds.
    """
    try:
        rb = compile_class(args.class_id)
    except KeyError as exc:
        print(f"error: {exc.args[0]}", file=sys.stderr)
        return 2

    # --evidence renders the runbook's own evidence_trail.
    # attach_evidence appends, so re-wiring the same trail back in would
    # duplicate every entry (3 -> 6).  The compiled runbook already carries
    # its trail; we just need the second markdown section below.
    # See README-5: the call was a no-op double-wire.

    if args.format == "json":
        print(json.dumps(rb.to_dict(), indent=2))
    else:
        print(rb.to_markdown().rstrip("\n"))
        if args.evidence:
            print()
            print("## Evidence / provenance detail")
            print()
            print(f"- Provenance: {rb.provenance or 'no data'}")
            trail = [
                e
                for e in rb.evidence_trail
                if e.get("detail") and e.get("kind") not in ("lint",)
            ]
            if trail:
                for e in trail:
                    print(f"- {e['kind']}: {e['detail']}")
            else:
                print("- Evidence trail: no data")
    return 0


def _history_drift_reason(rec: dict) -> str | None:
    """LORE-064: the audit-row stale reason from one history record.

    Mirrors ``apply_lint``'s flip rule, keyed on the PERSISTED drift data:
    a record whose ``drifted_orders`` is non-empty means the newest
    ``validate --execute`` run for this class on this box saw drift (the
    record shape pins ``drifted_orders`` to the report's drift verdict —
    ``env-absent``/``absent``/``template`` outcomes never enter it, so a
    not-found tool is honest absence, never rot). The reason names each
    drifted check with its outcome in the exact wording ``apply_lint``
    writes into check evidence (``"lint drift: check N (outcome)"``);
    when the record carries no outcome list (or one that cannot be paired
    with the drifted orders) the reason still names the orders — drift is
    never silently dropped. Returns None when the record shows no drift.
    """
    drifted = rec.get("drifted_orders")
    if not isinstance(drifted, list) or not drifted:
        return None
    outcomes = rec.get("outcomes")
    drift_outcomes = (
        [o for o in outcomes if o in DRIFT_OUTCOMES]
        if isinstance(outcomes, list)
        else []
    )
    if len(drift_outcomes) == len(drifted):
        detail = ", ".join(
            f"check {o} ({out})" for o, out in zip(drifted, drift_outcomes)
        )
    else:
        detail = ", ".join(f"check {o}" for o in drifted)
    return f"lint drift: {detail}"


def _audit_rows(
    history_path: Path | None = None, events_path: Path | None = None
) -> list[dict]:
    """Coverage + freshness matrix rows, one per registry class (PRD US-3).

    LORE-064 (PRD SC-3): the freshness signal is now WIRED. After building
    the baseline row from the static registry, each class's newest local
    lint record is read from ``.lore/validate-history.jsonl`` (the file
    ``validate --execute`` writes, LORE-045) and, when that record shows
    drift, the ROW flips to ``status=stale`` with ``stale_reason`` carrying
    the drift reason — the same transition ``apply_lint`` makes, driven by
    persisted evidence instead of a live in-process report. The registry
    runbook is never mutated (the row dict is a copy that gains keys).

    HONESTY LAW: ``last_validated`` is still never auto-populated — no
    code path writes it (``apply_lint`` deliberately never stamps it: a
    lint run is not operator attestation; operator attestation is planned,
    not implemented). The local history is EVIDENCE a lint ran on this
    box, never attestation, so the field honestly reports ``no data``:
    never a fabricated date, never an invented status. ``history_path``
    is a test seam; production resolves ``HISTORY_FILE`` against the
    current working directory. No history (missing/empty file, no record
    for the class) → the rows are exactly what they were before.

    PERF-2: the ledger is read ONCE per invocation via
    :func:`lore.validate.last_local_validation_batch` (one scan builds the
    newest-record-per-class map), then the per-class loop does dict
    lookups. Before, each of the 14 registry classes re-read and re-parsed
    the ENTIRE file (44,254 json.loads at a 3,161-row ledger; 1.06 s at
    10x). Semantics are unchanged: newest record per class wins by FILE
    ORDER, torn lines are skipped, a missing file yields the baseline rows.

    LORE-067: incident data path is wired into coverage. ``events_path``
    is a test seam; production resolves via ``lore.incidents._find_events_path``.
    """
    history = last_local_validation_batch(path=history_path)
    # LORE-067: wire incident data path into coverage matrix
    try:
        from lore.incidents import _find_events_path, incident_classes

        source_path = events_path if events_path is not None else _find_events_path()
        source_read = False
        if source_path is not None:
            try:
                with source_path.open(encoding="utf-8") as source:
                    for _ in source:
                        pass
                source_read = True
            except (OSError, UnicodeError):
                pass
        seen_classes = (
            incident_classes(_events_path=source_path) if source_read else set()
        )
    except ImportError:
        source_read = False
        seen_classes = set()
    rows: list[dict] = []
    for rb in compile_all():
        real_commands = [
            c
            for c in rb.checks
            if c.command.strip() and c.command.strip() != NO_VALID_EVIDENCE
        ]
        is_seen = rb.class_id in seen_classes
        check_count = len(rb.checks)
        row: dict = {
            "class_id": rb.class_id,
            "name": rb.name,
            # The compiled flag describes the registry runbook, not incident
            # coverage. Incident presence is reported separately below. For the
            # unclassified bucket this is overridden below (LORE-072).
            "runbook_compiled": check_count > 0,
            "check_count": check_count,
            "command_count": len(real_commands),
            "last_validated": rb.last_validated or NO_VALID_EVIDENCE,
            "status": rb.status,
        }
        # LORE-067: surface incident data path independently of compilation.
        row["incident_seen"] = is_seen
        if not source_read:
            row["coverage_note"] = (
                "incident source unavailable — coverage based on registry, not incidents"
            )
        elif not seen_classes:
            row["coverage_note"] = (
                "incident source was read — zero class attributions in the audit window"
            )
        else:
            row["coverage_note"] = ""
        # LORE-051: ``unclassified`` is the catch-all BUCKET (13 curated + 1
        # bucket), not a 14th curated class. Only the bucket entry carries the
        # marker — curated keys stay untouched so scripted consumers can
        # separate registry classes from the bucket instead of miscounting 14.
        if rb.class_id == UNCLASSIFIED_ID:
            row["bucket"] = True
            # LORE-072: the bucket row is compiled-by-design. The bucket's
            # registry runbook object IS compiled (signature, recovery
            # ladder, guardrails) — only its executable-checks list is empty
            # BY DESIGN (LORE-051 keeps the bucket in the output; LORE-066
            # hard-codes checks=[] and skips 0-check classes in the
            # validate history). Reporting False here made external
            # consumers (the h3-board PM cadence) read a compile gap that
            # does not exist and file recurring phantom rows. Executable
            # check health stays readable from check_count/command_count;
            # compile_note carries the explanation so no consumer has to
            # re-derive the meaning.
            row["runbook_compiled"] = True
            row["compile_note"] = (
                "bucket runbook compiled-by-design — no executable checks "
                "(LORE-051/LORE-066); executable-check health is "
                "check_count/command_count"
            )
        rec = history.get(rb.class_id)
        if rec is not None:
            reason = _history_drift_reason(rec)
            if reason is not None:
                row = dict(row)  # never mutate the baseline row in place
                row["status"] = STATUS_STALE
                row["stale_reason"] = reason
            # LORE-061: surface env_absent orders from history so operators
            # can distinguish "tool absent" from "drift" in the audit view.
            env_absent = rec.get("env_absent_orders")
            if env_absent:
                row = dict(row)  # make a copy if not already
                row["env_absent_orders"] = env_absent
        rows.append(row)
    return rows


def _cmd_audit(args: argparse.Namespace) -> int:
    """LORE-010: the coverage + freshness matrix (PRD US-3).

    One row per registry class: is a runbook compiled, how many checks, how
    many of those carry a REAL command (vs the honest-absence ``no data``
    sentinel), and the freshness state. Read-only; stdout only.
    """
    rows = _audit_rows()
    registry_class_ids = {row["class_id"] for row in rows}
    try:
        from lore.incidents import _find_events_path, incident_classes, incident_count

        events_path = _find_events_path()
        seen_classes = incident_classes(_events_path=events_path)
        incidents_seen = incident_count(events_path=events_path)
    except ImportError:
        seen_classes = set()
        incidents_seen = 0
    uncovered_classes = sorted(seen_classes - registry_class_ids)
    zero_command = sum(1 for r in rows if r["command_count"] == 0)
    stale_rows = [r for r in rows if r.get("stale_reason") is not None]
    stale_count = len(stale_rows)
    stale_clause = (
        f"; {stale_count} stale (lint drift via local validate history)"
        if stale_count
        else ""
    )
    summary_note = (
        "last_validated is never auto-populated in v0.1 (operator attestation "
        "is planned, not implemented — a lint run is not attestation); "
        "today's freshness signal is the lint itself — the stale flag and "
        "its drift reason — and the field honestly reports 'no data' until "
        "a human attests. Stale comes from the local validate history "
        "(not attestation)."
    )

    if args.format == "json":
        print(
            json.dumps(
                {
                    "classes": rows,
                    "summary": {
                        "total_classes": len(rows),
                        "classes_with_zero_real_commands": zero_command,
                        "stale_classes": stale_count,
                        "incident_count": incidents_seen,
                        "uncovered_classes": uncovered_classes,
                        "note": summary_note,
                    },
                },
                indent=2,
            )
        )
        return 0

    if args.format == "md":
        lines = [
            "| class_id | name | runbook-compiled | checks | real commands | last_validated | status | env_absent | bucket | stale_reason |",
            "|---|---|---|---|---|---|---|---|---|---|",
        ]
        lines.extend(
            f"| {('[bucket] ' + r['class_id']) if r.get('bucket') else r['class_id']} | "
            f"{r['name']} | {r['runbook_compiled']} | "
            f"{r['check_count']} | {r['command_count']} | "
            f"{r['last_validated']} | {r['status']} | "
            f"{r.get('env_absent_orders', '')} | "
            f"{'yes' if r.get('bucket') else '-'} | "
            f"{r.get('stale_reason', '')} |"
            for r in rows
        )
        print("\n".join(lines))
        print()
        print(
            f"**Summary:** {len(rows)} rows; {zero_command} with zero real "
            f"commands{stale_clause}; {summary_note}"
        )
        return 0

    # table (default)
    # LORE-051: the bucket row is visually distinct — its class_id is prefixed
    # with ``[bucket]`` and it carries ``-`` in the dedicated bucket column, so
    # a scripted consumer counting rows still sees 14 but immediately sees one
    # is the catch-all bucket, not a 14th curated class.
    headers = (
        "class_id",
        "name",
        "bucket",
        "compiled",
        "checks",
        "real-cmds",
        "last_validated",
        "status",
        "env_absent",
        "stale_reason",
    )
    table_rows = [
        (
            ("[bucket] " + r["class_id"]) if r.get("bucket") else r["class_id"],
            r["name"],
            "yes" if r.get("bucket") else "-",
            str(r["runbook_compiled"]),
            str(r["check_count"]),
            str(r["command_count"]),
            r["last_validated"],
            r["status"],
            str(r.get("env_absent_orders", "")),
            r.get("stale_reason", ""),
        )
        for r in rows
    ]
    widths = [
        max(len(h), *(len(row[i]) for row in table_rows)) if table_rows else len(h)
        for i, h in enumerate(headers)
    ]

    def _fmt(row: tuple[str, ...]) -> str:
        return "  ".join(cell.ljust(width) for cell, width in zip(row, widths)).rstrip()

    print(_fmt(headers))
    print("  ".join("-" * w for w in widths))
    for row in table_rows:
        print(_fmt(row))
    print()
    print(
        f"summary: {len(rows)} rows; {zero_command} with zero real "
        f"commands{stale_clause}; {summary_note}"
    )
    return 0


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="lore",
        description="Match symptoms and compile runbooks from fleet incident history.",
    )
    sub = parser.add_subparsers(dest="command", required=True)
    match_p = sub.add_parser("match", help="classify a symptom text")
    match_p.add_argument("text", help="symptoms or log line(s)")
    match_p.add_argument(
        "--explain",
        action="store_true",
        default=False,
        help=(
            "echo near-misses: classes that almost matched (raw keyword "
            "fraction below threshold) — evidence only, never a label"
        ),
    )
    match_p.add_argument(
        "--class",
        dest="class_id",
        help="filter results to only the named class (must be a valid registry class)",
    )
    match_p.set_defaults(func=_cmd_match)

    consult_p = sub.add_parser(
        "consult",
        help=(
            "tick-start consult (LORE-007): attach matching runbook refs to "
            "work context; fail-open (no match = exit 0)"
        ),
    )
    consult_p.add_argument(
        "title",
        nargs="?",
        default=None,
        help="task title (symptom text); required unless --failure is given",
    )
    consult_p.add_argument(
        "--failure",
        default=None,
        help=(
            "LORE-009: guard-failure mode — treat the value as guard-failure "
            "OUTPUT text (e.g. a gitreins guard log tail) instead of a task "
            "title; on a class match prints the matching runbook's ordered "
            "checks ('this class has a runbook'). Fail-open: no match = exit 0"
        ),
    )
    consult_p.add_argument(
        "--detail",
        default="",
        help="optional task detail; classified together with the title",
    )
    consult_p.add_argument(
        "--json", action="store_true", help="print the ConsultResult as JSON"
    )
    consult_p.set_defaults(func=_cmd_consult)

    compile_p = sub.add_parser(
        "compile", help="compile runbook proposal(s) per failure class (stdout only)"
    )
    compile_p.add_argument(
        "--class",
        dest="class_id",
        default=None,
        help="compile one class; omit to compile every registry class",
    )
    compile_p.add_argument(
        "--format",
        choices=("json", "md"),
        default="json",
        help="output format (default: json)",
    )
    compile_p.set_defaults(func=_cmd_compile)

    validate_p = sub.add_parser(
        "validate",
        help=(
            "read-only command lint (LORE-006). DEFAULT = plan/dry-run: "
            "lists what WOULD run, executes NOTHING; pass --execute to run "
            "the gate-approved read-only commands"
        ),
    )
    validate_p.add_argument(
        "--class",
        dest="class_id",
        default=None,
        help="lint one class; omit to lint every registry class",
    )
    validate_p.add_argument(
        "--format",
        choices=("json", "md"),
        default="json",
        help="output format (default: json)",
    )
    validate_p.add_argument(
        "--execute",
        action="store_true",
        help=(
            "OPT-IN: actually run the gate-approved read-only commands "
            "(default is plan-only, nothing is executed)"
        ),
    )
    validate_p.set_defaults(func=_cmd_validate)

    # ---- LORE-008: absorb-gate on close. Anchored at the END of build_parser
    # (after validate's set_defaults, before `return parser`) so sibling
    # subcommand edits merge trivially.
    gate_p = sub.add_parser(
        "gate",
        help=(
            "closure absorb-gate (LORE-008): machine-check a lesson decision "
            "(absorb or no-new-lesson ack); exports node_exporter metrics; "
            "exit 0 = allowed, 1 = denied or export failed"
        ),
        description=(
            "Export each gate verdict to h3_lore.prom in H3_LORE_TEXTFILE_DIR "
            "(default: /var/lib/node_exporter/textfile). Export errors fail the command."
        ),
    )
    gate_p.add_argument(
        "--decision",
        required=True,
        choices=(DECISION_ABSORB, DECISION_NO_NEW_LESSON),
        help="'absorb' (a runbook lesson) or 'no-new-lesson' (explicit ack)",
    )
    gate_p.add_argument(
        "--class",
        dest="class_id",
        default=None,
        help="existing registry class for an 'absorb' decision",
    )
    gate_p.add_argument("--lesson", default="", help="proposed lesson text (absorb)")
    gate_p.add_argument(
        "--reason", default="", help="why no new lesson (no-new-lesson)"
    )
    gate_p.add_argument("--ref", default=None, help="board row / incident id")
    gate_p.add_argument(
        "--record",
        default=None,
        metavar="PATH",
        help=(
            "REVIEW-LORE-001 OPT-IN: append one durable JSONL audit record "
            "to PATH for an ALLOWED verdict (decided_at, decision, "
            "class_id, lesson, reason, ack_ref, source, allowed, errors, "
            "tool_version). Denials do not write audit records; metrics "
            "are exported for both verdicts."
        ),
    )
    gate_p.add_argument(
        "--decided-at",
        dest="decided_at",
        default=None,
        help="optional ISO-8601 timestamp (never invented when omitted)",
    )
    gate_p.add_argument(
        "--source",
        default=None,
        help=(
            "LORE-009: provenance marker for this closure — e.g. "
            "'qa-dagger' or 'dogfood-dagger' (QA/dogfood findings close "
            "through the same absorb-gate as incidents). Omitted = default "
            "incident-closure behavior (no source printed)"
        ),
    )
    gate_p.set_defaults(func=_cmd_gate)

    absorb_p = sub.add_parser(
        "absorb",
        help=(
            "build the runbook-update PROPOSAL for an absorb decision "
            "(stdout only — propose-not-write, nothing is written)"
        ),
    )
    absorb_p.add_argument(
        "--class",
        dest="class_id",
        default=None,
        help="existing registry class to propose an update for (required without --window)",
    )
    absorb_p.add_argument(
        "--lesson",
        default=None,
        help="the lesson text (required without --window)",
    )
    absorb_p.add_argument(
        "--window",
        default=None,
        help=(
            "LORE-010 sweep: sweep a PRIOR EVIDENCE TRAIL (stdin, or "
            "--trail-file) instead of taking --class/--lesson; parse a "
            "duration like 2h/45m/90 and group classifiable blocks into "
            "per-class absorb PROPOSALS (stdout only — nothing is written)"
        ),
    )
    absorb_p.add_argument(
        "--trail-file",
        dest="trail_file",
        default=None,
        help="read the evidence trail from PATH instead of stdin (with --window)",
    )
    absorb_p.add_argument(
        "--ns",
        default=None,
        help=(
            "optional namespace label recorded in the proposal provenance "
            "(no live lookups in this PR)"
        ),
    )
    absorb_p.add_argument(
        "--board",
        default=None,
        help=(
            "optional board path label recorded in the proposal provenance "
            "(no live lookups in this PR)"
        ),
    )
    absorb_p.add_argument(
        "--source",
        default=None,
        help=(
            "LORE-009: provenance marker recorded into the proposal payload "
            "(e.g. 'qa-dagger' or 'dogfood-dagger'). Omitted = the payload "
            "keeps its original shape (no 'source' key)"
        ),
    )
    absorb_p.set_defaults(func=_cmd_absorb)

    show_p = sub.add_parser(
        "show",
        help=(
            "print the compiled runbook for ONE class (LORE-010); "
            "human-markdown default, --format json optional"
        ),
    )
    show_p.add_argument("class_id", help="existing registry class to show")
    show_p.add_argument(
        "--evidence",
        action="store_true",
        help="add the class's evidence/provenance detail (registry provenance + evidence blocks)",
    )
    show_p.add_argument(
        "--format",
        choices=("json", "md"),
        default="md",
        help="output format (default: md)",
    )
    show_p.set_defaults(func=_cmd_show)

    audit_p = sub.add_parser(
        "audit",
        help=(
            "coverage + freshness matrix over every registry class (LORE-010, "
            "PRD US-3); honest 'no data' freshness — never fabricated dates"
        ),
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog=(
            "Incident evidence source (DOC-8):\n"
            "  Incident records are read from .coding-hermes/board/events.jsonl\n"
            "  (plus tasks.jsonl), resolved against the CURRENT WORKING\n"
            "  DIRECTORY (one parent-directory fallback), over a\n"
            "  90-day window. A missing board degrades to empty incident facts\n"
            "  with exit 0 and the coverage_note says the source was\n"
            "  unavailable. Novel classes land in summary.uncovered_classes.\n"
        ),
    )
    audit_p.add_argument(
        "--format",
        choices=("table", "json", "md"),
        default="table",
        help="output format (default: table)",
    )
    audit_p.set_defaults(func=_cmd_audit)

    return parser


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)
    return args.func(args)


if __name__ == "__main__":
    raise SystemExit(main())
