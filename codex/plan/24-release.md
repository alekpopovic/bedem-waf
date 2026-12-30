# v2.0 · Second stable distribution

Prove end-to-end behavior, document limitations and prepare a reversible local v2.0 candidate with all Community features.

**Phase suite** (from repository root, once the phase has built its prerequisites)

```sh
cd next && sh tests/release/qualify.sh && sh tests/release/v2.sh
```

Follow [the execution contract](../RUN.md). Use targeted checks during implementation and the complete suite at the phase gate. Paths below are planned locations. Create missing targets and tests as needed.

## BW-231 · Reconcile the product matrix

**Target** `next/docs/coverage-v2.md`

Map every feature promised in the plan to source, runnable test, package, support status, deployment modes and operational owner. Create a v2 evidence runner.

**Acceptance** — Missing mandatory references make the runner fail. Experimental and unsupported features are named honestly.

## BW-232 · Check clean implementation

**Target** `next/build/provenance`

Verify new source boundaries, licenses, provenance and rule authorship across all deliverables. Ensure no legacy runtime, Coraza, imported rule packs, remote providers, trackers or CDN dependencies enter the distribution.

**Acceptance** — Inspect compiled dependency trees and packaged files. Offline boot and UI tests detect attempted outbound connections.

## BW-233 · Migrate from v1 and legacy

**Target** `next/tests/release/migrations`

Exercise supported v1 policy and database upgrades, legacy dry-run import and staged site cutover. Document blocked conversions and dual-run costs without double enforcement.

**Acceptance** — Both source environments remain recoverable. A rollback restores prior routes, decisions, data access and verified credentials.

## BW-234 · Qualify security boundaries

**Target** `next/tests/release/boundaries`

Run defensive authorization, isolation, redaction, key rotation, fail behavior, concurrency and resource-limit suites using local synthetic fixtures. Review error paths and FFI ownership.

**Acceptance** — No unresolved release-blocking safety failure remains. Results include skipped checks and reviewer-visible limitations.

## BW-235 · Qualify platform matrix

**Target** `next/tests/release/platforms`

Exercise Linux packages, AMD64, ARM64, NGINX module, standalone gateway, optional management, Kubernetes and recovery with pinned builds. Record exact versions.

**Acceptance** — A failing required architecture blocks qualification. Every supported platform has install, upgrade, offline start and removal evidence.

## BW-236 · Run sustained reliability

**Target** `next/tests/release/soak`

Run a bounded local 24-hour soak on dedicated test hardware with policy changes, worker turnover, degraded storage and benign mixed traffic. Compare to v1 under equal conditions.

**Acceptance** — Attach duration, measured latency, memory slope, dropped events and origin integrity counts. A shorter run remains explicitly incomplete.

## BW-237 · Complete operator materials

**Target** `next/docs/handbook`

Write a searchable offline guide for individuals and fleet operators, troubleshooting, threat boundaries, known limits, accessibility and recovery. Apply the provided GitHub brand and include local examples.

**Acceptance** — A clean environment follows install, investigate, tune and revert without internet. Links and commands resolve against the candidate.

## BW-238 · Assemble verifiable artifacts

**Target** `next/packaging/release`

Build reproducible local archives, support manifest, source and license records, checksums, upgrade notes and a private signing handoff. Keep secrets out of all artifacts.

**Acceptance** — Rebuild equivalent inputs and explain any nondeterminism. A changed artifact fails verification and no publish operation runs.

## BW-239 · Rehearse release rollback

**Target** `next/tests/release/rehearsal`

Stage a synthetic fleet promotion, pause under degraded conditions, restore the prior generation and previous binaries and reconcile any irreversible schema boundaries.

**Acceptance** — Measure recovery time and confirm requests remain protected. Document exact stop conditions and manual recovery actions.

## BW-240 · Gate v2.0 candidate

**Target** `next/docs/releases/2.0.md`

Collect the complete release dossier, open limitations, supported versions, benchmark evidence, migration paths and operator sign-off fields. Rebuild the tracker and distribution inventory.

**Acceptance** — All prior prompts have evidence. The final report distinguishes candidate readiness from publication. No production traffic, tag or public release changes automatically.
