# Execution contract

Use Python 3.10+ on Linux or macOS and start at the Git repository root. The tracker uses the standard library. It never runs commands stored in prompts or evidence. It does not call a model, push code or deploy services. Codex performs the work and records evidence. A successful tracker check verifies record consistency only.

## One task at a time

1. Read `AGENTS.md`, [architecture](ARCHITECTURE.md), [coverage](COVERAGE.md) and the current phase file. Check `git status --short --branch` and the latest remote progress. Preserve unrelated changes. Inspect actual code and adapt planned paths if justified.
2. Run `python3 codex/bedem.py check` and `python3 codex/bedem.py next`. For a ready ID run `start` before editing. For an active ID read `log ID` and the working diff, then continue without starting again. For a blocked ID resolve the cause, then use `resume`. Stop when the queue says complete.
3. Implement only that ID under `next/` with its focused local tests, public docs and migration notes where relevant. Build missing prerequisites in the task that introduces them. Use the existing deployment only to inventory expected behavior. Keep the original stack available. Do not copy implementation, rules or external provider assets.
4. Verify the specific acceptance statement. Include positive and negative cases, limits, rollback and effects on both adapters where applicable. For design tasks, trace the contract against sources and fixtures. A phase suite lists the final commands for that phase. During earlier tasks run the applicable subset. At each tenth ID run the complete suite, all added phase-specific tests and prior impacted regression suites. A gate requires an evidence report at its target path. A missing required tool or skipped result blocks the gate.
5. Record `done` with the actual outcome, commands and rollback only after verification. Update affected documentation and run `python3 scripts/build-docs-site.py` when required. Run `python3 codex/bedem.py check`, review `git diff --check`, inspect the staged diff and commit the task with both tracking files in the same commit. Follow the remote workflow in AGENTS.md. Include the ID at the start of the commit subject. Verify remote success separately.
6. Return the ID, changes, tests and limitations, commit SHA, push status and next ID. Default to one task. For a user-requested batch, repeat these steps once per ID. Stop on a failed required check, unresolved blocker, remote conflict or batch boundary. Never tag, publish artifacts or change live infrastructure on the strength of a roadmap entry.

## Command reference

```sh
python3 codex/bedem.py status
python3 codex/bedem.py show BW-001
python3 codex/bedem.py start BW-001
python3 codex/bedem.py log BW-001
```

Replace the example text below with real evidence. Use a note for a checkpoint or block and resume for a real interruption. Never enter credentials, customer payloads or private operational data. The history is part of the public repository.

```sh
python3 codex/bedem.py note BW-001 --note "Work completed so far and the remaining verification"
python3 codex/bedem.py block BW-001 --note "Observed blocker and exact step needed to continue"
python3 codex/bedem.py resume BW-001 --note "How the cause was resolved and checked"
python3 codex/bedem.py done BW-001 --note "Files changed and observed outcome" \
  --checks "Commands or source checks with actual results and evidence paths" \
  --rollback "Concrete procedure for restoring the previous state"
python3 codex/bedem.py check
git log --oneline --grep='^BW-001'
```

## Durable state and recovery

- `plan/*.md` is the catalog. Each prompt depends on its immediate predecessor. `history.json` is the ordered event log in UTC. `PROGRESS.md` is a derived snapshot. Commit both. Associate evidence with commits by ID to avoid a circular self-reference.
- Each mutation takes a local file lock and atomically replaces each output. If interrupted between files, verify history, run `python3 codex/bedem.py sync`, then `check`. Never delete real progress to unblock a task. If a completion was recorded incorrectly, restore the last valid journal through a reviewed Git correction with the associated work, regenerate progress and revalidate downstream evidence.
- A local lock cannot coordinate different clones. Pull before starting. On a conflict reconcile by ID and reviewed commits, never concatenate divergent histories. A failed push leaves the verified commit local. Retry delivery before working ahead. Keep blocked work local when validation failed, as AGENTS.md requires.
- Run `python3 codex/tools/test_bedem.py` after tracker changes. `board` renders a read-only offline view. `export` produces a reproducible ZIP with `All-Prompts.md`, `Board.html` and `SHA256SUMS`. Neither command advances the queue.

## Definition of done

Name the change, measurable result, failure behavior and recovery. For security logic record decision and actual upstream effect separately. For asynchronous paths include cancellation, ownership, saturation and shutdown. For a parser include resource ceilings, benign edge cases and no sensitive output. For customer-facing changes include accessible error and loading states. For migration work record dry run, data boundaries and reversibility. Use controlled defensive fixtures and disposable environments only. No exploitation, scanning, attack payload generation, live customer replay or testing of third-party targets.
