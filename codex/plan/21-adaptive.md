# v1.5 · Adaptive protection and rule operations

Learn local baselines from aggregates and recommend narrowly scoped changes. Keep operator control over enforcement.

**Phase suite** (from repository root, once the phase has built its prerequisites)

```sh
cd next && (cd services/worker && go test -race ./...) && sh tests/adaptive/run.sh
```

Follow [the execution contract](../RUN.md). Use targeted checks during implementation and the complete suite at the phase gate. Paths below are planned locations. Create missing targets and tests as needed.

## BW-201 · Collect safe baselines

**Target** `next/services/worker/internal/baseline`

Build per-site route and time-bucket aggregates for volume, error ratio, media mix and quota hits. Version the input schema and create synthetic timeseries tests.

**Acceptance** — No user-level record is required. Missing intervals, cold starts and DST transitions remain distinguishable from zero traffic.

## BW-202 · Model expected variation

**Target** `next/services/worker/internal/trends`

Estimate robust local ranges with seasonal windows, minimum history, outlier caps and configurable decay. Expose raw counts and confidence boundaries.

**Acceptance** — Recurring daily peaks remain normal. A sustained synthetic shift produces a reproducible change with reason and confidence.

## BW-203 · Protect learning quality

**Target** `next/services/worker/internal/quality`

Exclude known incidents, incomplete periods and suspect data from baseline updates. Pause learning on high event loss. Add reset and rollback.

**Acceptance** — A simulated incident cannot silently become the new normal. Rebuilding from the same accepted buckets yields identical output.

## BW-204 · Suggest narrow policies

**Target** `next/services/control/internal/suggestions`

Propose scoped limits or rule adjustments with affected routes, expected legitimate impact, sample sufficiency and expiry. Never directly mutate active policies.

**Acceptance** — A suggestion with inadequate data stays informational. Acceptance creates only a draft requiring ordinary validation.

## BW-205 · Group local incidents

**Target** `next/services/worker/internal/incidents`

Group temporally related safe reason labels by tenant, route and generation. Deduplicate repeated notifications and expire resolved episodes locally.

**Acceptance** — One synthetic burst yields one episode with consistent counts. Tenant and policy changes establish explicit group boundaries.

## BW-206 · Build a local inbox

**Target** `next/web/console/src/incidents`

Show reasons, confidence, timeline, related deploys, affected sites, acknowledgement and review assignments. Keep all notifications in the console.

**Acceptance** — An operator can acknowledge, mute temporarily and reopen an incident with an audit trail. No message leaves the deployment.

## BW-207 · Tune managed packs

**Target** `next/services/control/internal/packs`

Add version channels for internally authored local bundles, staged activation, signed offline import, conflict handling and rollback. Require explicit operator selection.

**Acceptance** — An unsupported pack cannot replace the active generation. The preceding verified package remains usable offline.

## BW-208 · Estimate false positives

**Target** `next/web/console/src/tuning`

Add operator labels, sampling bias notes, confidence intervals and a candidate comparison report. Separate reviewed cases, unknowns and all observations.

**Acceptance** — A tiny reviewed sample never appears as a fleet-wide accuracy guarantee. Analysts cannot activate changes.

## BW-209 · Run historical evaluations

**Target** `next/tests/adaptive/history`

Generate local synthetic seasonal cohorts for ordinary shifts, release effects, burst response and recovery. Compare detector cost and time to signal against documented targets.

**Acceptance** — Evaluation is reproducible with a fixed seed and never sends historical traffic. The report includes missed and false alerts.

## BW-210 · Gate adaptive behavior

**Target** `next/docs/releases/1.5.md`

Review baseline inputs, expiry, resource use and every write path from recommendation to activation. Verify no automatic block is possible from unreviewed learning.

**Acceptance** — A standalone installation continues unchanged with learning disabled. A rollback restores the prior model and policy independently.
