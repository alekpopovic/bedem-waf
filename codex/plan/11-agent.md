# v0.11 · Local agent and safe activation

Make fleet management optional. Keep a complete local profile available without a daemon or database.

**Phase suite** (from repository root, once the phase has built its prerequisites)

```sh
cd next && (cd services/agent && go test -race ./...) && sh tests/nginx/run.sh
```

Follow [the execution contract](../RUN.md). Use targeted checks during implementation and the complete suite at the phase gate. Paths below are planned locations. Create missing targets and tests as needed.

## BW-101 · Specify bundle format

**Target** `next/contracts/bundle/v1`

Define a versioned manifest for policy, original rules, bounded local lists, compatibility, generation, digest and previous revision. Exclude executable content and remote references.

**Acceptance** — An identical bundle has identical canonical metadata. Incompatible versions and unknown required features cannot activate.

## BW-102 · Build the publisher CLI

**Target** `next/cli/bundle`

Package validated operator files with provenance, checksums and standard library signatures using local keys. Keep private keys outside artifacts and logs.

**Acceptance** — Offline verification succeeds against configured public trust. A changed file and wrong trust root fail cleanly.

## BW-103 · Install atomically

**Target** `next/services/agent/internal/store`

Stage only validated regular files under an owned directory. Bound paths and sizes, sync data and atomically rotate current and previous generations.

**Acceptance** — A simulated interrupted write leaves a complete usable generation. Unexpected file types and path escapes are rejected.

## BW-104 · Add worker generation updates

**Target** `next/nginx/src/generation.c`

Load compiled candidates off the request path and switch immutable handles at safe worker points. Use prepare, ack, commit and timeout states with observable partial convergence.

**Acceptance** — Multiworker benign requests each use a single version. A failed prepare keeps the prior version and worker stalls surface as degraded.

## BW-105 · Add independent gateway updates

**Target** `next/services/gateway/internal/generation`

Apply the same protocol to gateway snapshots. Validate route and policy compatibility as a unit. Keep a local file-only activation command.

**Acceptance** — During a reload no request sees a mixed origin and policy generation. A corrupt candidate leaves the old snapshot serving.

## BW-106 · Build the local agent

**Target** `next/services/agent/cmd/bedem-agent`

Implement a least-privileged Go process for owned-file distribution, bounded notifications, status and explicit rollback. Limit local IPC by permissions and peer identity.

**Acceptance** — A stopped agent does not interrupt enforcement. A second untrusted local process cannot activate a generation.

## BW-107 · Implement last-known-good

**Target** `next/services/agent/internal/recovery`

Persist previous validated state and rollout intent. Define cold start without policy, maximum stale age and explicit error policy for unavailable protection.

**Acceptance** — Restart with corrupt current data recovers a valid older snapshot or fails readiness. It never creates silent allow-all.

## BW-108 · Record activation status

**Target** `next/services/agent/internal/status`

Expose active and intended generation, worker acknowledgements, warnings, stale age and rollback reason over restricted local status. Keep metadata bounded.

**Acceptance** — A partially acknowledged update cannot be reported as fully active. Status contains no secret material.

## BW-109 · Test update compatibility

**Target** `next/tests/activation`

Exercise compatible policy-only updates, directive changes requiring NGINX reload and binary upgrades requiring replacement. Document each path with a cutback command.

**Acceptance** — A rule-only update leaves NGINX worker PIDs unchanged. A binary change cannot be mislabeled as hot-swappable.

## BW-110 · Gate offline operation

**Target** `next/docs/releases/0.11.md`

Demonstrate bootstrap, offline policy change, failed activation, process restart and rollback with no control service. Capture generation timeline and latency impact.

**Acceptance** — Both adapters work with an isolated app and local files. Loss of optional management never disables inspection.
