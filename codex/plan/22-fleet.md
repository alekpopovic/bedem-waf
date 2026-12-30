# v1.6 · Fleet resilience and operations

Scale self-hosted installations without a vendor control plane or synchronous remote calls from NGINX.

**Phase suite** (from repository root, once the phase has built its prerequisites)

```sh
cd next && sh tests/fleet/run.sh && sh tests/kubernetes/run.sh
```

Follow [the execution contract](../RUN.md). Use targeted checks during implementation and the complete suite at the phase gate. Paths below are planned locations. Create missing targets and tests as needed.

## BW-211 · Add managed chart mode

**Target** `next/packaging/helm/bedem/templates/managed`

Deploy optional private API, worker, console, agent and operator-managed storage references. Use local credentials, bounded jobs and separate services. Add isolated fleet tests.

**Acceptance** — Disabling managed values removes all control workloads and unused permissions. Standalone still renders and runs.

## BW-212 · Design regional groups

**Target** `next/services/control/internal/fleet`

Organize nodes by operator-defined site, zone and environment. Track desired and applied versions, compatibility and last contact without public discovery.

**Acceptance** — Two disconnected groups can remain on different intended versions. Partial deployment is never shown as complete.

## BW-213 · Coordinate local quotas

**Target** `next/services/agent/internal/quotas`

Implement optional private quota leases via a transactional self-hosted store. Keep request decisions local. Document lease expiry, partition limits and maximum overshoot.

**Acceptance** — Simulated agent disconnection falls back to the declared per-node allowance. Bound consumed quota under concurrent leases.

## BW-214 · Scale control instances

**Target** `next/services/control/internal/coordination`

Use database-backed transactional coordination for concurrent publish, membership changes and durable work claims. Avoid wall-clock leadership assumptions.

**Acceptance** — Two API replicas racing to publish one revision create a single rollout. Worker recovery preserves progress.

## BW-215 · Survive storage failure

**Target** `next/services/worker/internal/spool`

Implement bounded disk buffering for minimized events with retention, disk watermarks, retry jitter and drop accounting. Prevent an unavailable store from blocking enforcement.

**Acceptance** — A controlled local storage outage fills only the reserved budget. Recovery honors event IDs and retention windows.

## BW-216 · Exercise backup and restore

**Target** `next/packaging/operations/restore`

Document offline backups for policy, identities, trust references, agent state and optional analytics. Restore into a disposable instance with explicit recovery point and time targets.

**Acceptance** — A restored installation authenticates locally, compiles the same generation and accounts for known event loss. No private keys appear in reports.

## BW-217 · Harden cluster upgrades

**Target** `next/packaging/helm/upgrade`

Define backward-compatible schema expansion, mixed-version agents, controlled drains, compatible rollback and delayed destructive cleanup. Include certificate rollover.

**Acceptance** — A mixed-version test cluster keeps serving during upgrades and reverts safely before any irreversible migration.

## BW-218 · Automate local configuration

**Target** `next/cli/fleet`

Implement validate, plan, diff, apply, status and revert for checked-in desired state against the private control API only. Require explicit target and revision preconditions.

**Acceptance** — A repeated apply is idempotent. An out-of-date plan is refused and a dry run makes no mutation.

## BW-219 · Measure capacity

**Target** `next/tests/fleet/capacity`

Compare lean and HA topologies under steady and burst workloads. Include three-node maintenance headroom, storage growth, cohort convergence and event lag.

**Acceptance** — Reports separate actual measurements from projections. Capacity recommendations include overload and scale-down behavior.

## BW-220 · Gate fleet resilience

**Target** `next/docs/releases/1.6.md`

Run partitions, clock shifts, certificate rotation, node drain, spool recovery and full restore. Document data consistency and regional limitations.

**Acceptance** — Live serving remains independent of control availability within the stated stale policy. Every degraded state is surfaced.
