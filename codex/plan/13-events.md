# v0.13 · Events and rollout intelligence

Explain decisions locally, with optional self-hosted storage and controlled policy rollout. No traffic replay or external collectors.

**Phase suite** (from repository root, once the phase has built its prerequisites)

```sh
cd next && (cd services/worker && go test -race ./...) && sh tests/events/run.sh
```

Follow [the execution contract](../RUN.md). Use targeted checks during implementation and the complete suite at the phase gate. Paths below are planned locations. Create missing targets and tests as needed.

## BW-121 · Define minimal events

**Target** `next/contracts/events/v1`

Version proposed and applied action, request ID, route template, tenant, generation, timing, score and coverage. Use allowlisted fields and separate aggregate dimensions.

**Acceptance** — A sentinel secret in query, cookie, body and error detail is absent from serialized events.

## BW-122 · Implement private logging

**Target** `next/core/src/event`

Build a bounded redaction and encoding path shared by both adapters. Support reduced IP precision and short retention by default. Include classification for dropped detail.

**Acceptance** — Oversized metadata stays within budget. Identical decisions yield compatible events without raw user input.

## BW-123 · Decouple event delivery

**Target** `next/services/worker/internal/ingest`

Implement bounded local batches with backpressure, explicit losses and idempotent IDs. Provide a single-host file option and an optional private agent channel.

**Acceptance** — A slow consumer increases a drop metric without increasing request-path queue memory beyond its cap.

## BW-124 · Store local history

**Target** `next/services/worker/internal/store`

Implement indexed PostgreSQL summaries and an optional self-hosted ClickHouse profile for high-volume events. Partition by site and time. Add disposable store tests.

**Acceptance** — Duplicate delivery does not double-count decisions. Queries, retention and exports respect tenant boundaries in both profiles.

## BW-125 · Run maintenance jobs

**Target** `next/services/worker/internal/jobs`

Implement bounded leases, periodic retention, orphan cleanup, summary rollups, retry limits and operator-visible failures. Store UTC boundaries explicitly.

**Acceptance** — Restart after a partial job yields the same result as one complete run. Expired records disappear from indexes and exports.

## BW-126 · Measure what would change

**Target** `next/services/control/internal/simulation`

Evaluate candidate rules only on retained safe metadata or synthetic fixtures. Mark missing fields unknown and report evaluated, changed and unknown denominators separately.

**Acceptance** — A body-dependent rule cannot claim zero impact from metadata alone. No request is transmitted or reconstructed.

## BW-127 · Build live shadow mode

**Target** `next/core/src/shadow`

Evaluate one opt-in candidate on sampled in-memory traffic with strict extra work and time limits. Do not mutate counters, challenge state or upstream decisions twice.

**Acceptance** — A candidate deny never changes the active result. Skipped evaluations count toward explicit coverage metrics.

## BW-128 · Orchestrate gradual rollout

**Target** `next/services/control/internal/rollout`

Implement deterministic node cohorts, pause, promote and rollback by generation. Guard on error rate, sample sufficiency, false-positive feedback and node convergence.

**Acceptance** — A simulated unhealthy cohort halts promotion. Recovery returns nodes to the prior generation and retains the audit history.

## BW-129 · Serve private operations metrics

**Target** `next/services/worker/internal/metrics`

Aggregate latency, reasons, body coverage, queue pressure, dropped events, stale snapshots and worker health for a built-in local view. Cap cardinality.

**Acceptance** — Random route values do not create unbounded labels. Private metrics are unavailable on public application listeners.

## BW-130 · Gate event integrity

**Target** `next/docs/releases/0.13.md`

Reconcile synthetic request totals, status, proposed action, applied decisions and explicit losses through shadow and rollout scenarios.

**Acceptance** — No misleading zero-impact simulation, hidden delivery loss or raw request retention remains. Document retention defaults.
