# v0.9 · Traffic control and local reputation

Bound application-layer load and abuse using local state with explicit scope and fairness.

**Phase suite** (from repository root, once the phase has built its prerequisites)

```sh
cd next && cargo test --offline --locked --workspace && sh tests/parity/run.sh
```

Follow [the execution contract](../RUN.md). Use targeted checks during implementation and the complete suite at the phase gate. Paths below are planned locations. Create missing targets and tests as needed.

## BW-081 · Define rate policy keys

**Target** `next/core/src/rate/key.rs`

Compose tenant, route, method, trusted IP prefix and optional authenticated subject into bounded private keys. Support IPv4 and IPv6 aggregation and shared-network exceptions.

**Acceptance** — Unrelated tenants never share counts. Raw identifiers never enter metrics, logs or user-visible errors.

## BW-082 · Implement window algorithms

**Target** `next/core/src/rate/bucket.rs`

Build deterministic token bucket and bounded sliding-window counters with monotonic time, checked rates and an injectable clock.

**Acceptance** — Burst, sustained quota, idle refill and backwards clock cases obey explicit limits. No wall-clock jump grants extra quota.

## BW-083 · Share state across workers

**Target** `next/nginx/src/zone.c`

Implement a bounded NGINX shared memory zone with versioned layout, short critical sections and safe generation reuse. Never share process-local pointers to Rust objects.

**Acceptance** — Two workers consume one site budget. Reload preserves compatible state and rejects incompatible layouts predictably.

## BW-084 · Support gateway counters

**Target** `next/services/gateway/internal/counters`

Provide an equivalent bounded sharded local store through the engine counter interface. Keep algorithm and action semantics in Rust.

**Acceptance** — Concurrent updates pass race tests and agree with native decisions under a controlled sequential clock.

## BW-085 · Enforce connection budgets

**Target** `next/packaging/nginx/traffic`

Combine native request and connection zones, dry-run options, concurrency caps and slow client controls. Assign a single owner per limit to avoid double charging.

**Acceptance** — Native-only and Bedem-only examples each produce a single quota event and documented Retry-After behavior.

## BW-086 · Bound state pressure

**Target** `next/core/src/rate/eviction.rs`

Reserve per-tenant entry caps, lazily expire idle keys and expose eviction pressure. Specify conservative treatment when new state cannot be allocated.

**Acceptance** — A synthetic many-key workload remains bounded and one tenant cannot exhaust another tenant’s reserved space.

## BW-087 · Track local reputation

**Target** `next/core/src/reputation`

Use reason-weighted local observations with time decay, evidence minimums and transparent TTL bans. Keep IP allowlists scoped and support manual unban.

**Acceptance** — With a fake clock, penalties decay and expiry restores access. A single low-confidence observation never creates a lasting ban.

## BW-088 · Implement local network labels

**Target** `next/core/src/network_sets`

Load owner-supplied CIDRs with optional country, ASN and site labels from a bounded local file. Reject remote sources. Country is unknown when unmapped.

**Acceptance** — Longest-prefix selection and invalid-import rollback work for IPv4 and IPv6. No public lookup or bundled geolocation claim is required.

## BW-089 · Control overload mode

**Target** `next/core/src/overload`

Add local load indicators, hysteresis, per-route budgets and a time-limited operator switch for expensive checks. Distinguish overload from a clean verdict.

**Acceptance** — Controlled pressure activates and then clears the documented mode. Mandatory checks remain active and gaps are visible.

## BW-090 · Gate traffic budgets

**Target** `next/docs/releases/0.9.md`

Measure memory at configured capacity and compare decisions under worker reload, bursts and recovery. Document per-instance scope and upstream capacity requirements.

**Acceptance** — Limit semantics are reproducible with fake time. No claim of volumetric network DDoS mitigation is made.
