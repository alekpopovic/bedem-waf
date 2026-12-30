# v0.1 · Start clean

Isolate a fresh implementation and preserve the running gateway as a reference.

**Phase suite** (from repository root, once the phase has built its prerequisites)

```sh
python3 scripts/build-docs-site.py && python3 codex/bedem.py check
```

Follow [the execution contract](../RUN.md). Use targeted checks during implementation and the complete suite at the phase gate. Paths below are planned locations. Create missing targets and tests as needed.

## BW-001 · Map the existing contract

**Target** `next/docs/legacy-map.md`

Inspect the Go entrypoints, Compose, API routes and dashboard. Record implemented, disabled, planned and ambiguous behavior with file references. Include the disabled demo WAF and required origin field.

**Acceptance** — Trace one harmless request from demo.localhost to demo-app and one count event using source. Record version and unknowns explicitly.

## BW-002 · Define product boundaries

**Target** `next/docs/product.md`

Write operator journeys for module only, self-managed fleet and gateway only. Separate the HTTP trust boundary from control, storage and network capacity.

**Acceptance** — A new operator can select exactly one enforcement point and see which processes run offline in each topology.

## BW-003 · Create the clean workspace

**Target** `next/README.md`

Bootstrap next/ as the only new runtime root. Document ownership of native, core, services, web, contracts, packaging and tests. Add a boundary check against legacy imports and external runtime calls.

**Acceptance** — An isolated fixture importing a legacy service fails the check. Existing Docker contexts and default commands remain intact.

## BW-004 · Pin an offline toolchain

**Target** `next/build/toolchain`

Record supported Rust stable, C, Go, Node, NGINX source and Linux build profiles after checking available tools. Specify cached inputs, lockfiles, licenses and a network-disabled build entry.

**Acceptance** — A warm cache succeeds on the empty workspace. Missing artifacts name the exact input and fail without fetching.

## BW-005 · Describe request ownership

**Target** `next/contracts/request.md`

Define raw bytes, normalized view, authority, client address provenance, tenant, application, route and protocol metadata. Preserve duplicates and distinguish absent, partial and empty input.

**Acceptance** — Map benign repeated fields and an empty body through both adapters without lossy joins.

## BW-006 · Model decision outcomes

**Target** `next/contracts/decision.md`

Specify proposed and applied action, reason, safe labels, score, budget, policy generation and stable IDs. Separate native HTTP failures from policy effects.

**Acceptance** — Count would deny but sends an allowed request onward once. Transport errors and unavailable policy never become fabricated success.

## BW-007 · Set initial resource budgets

**Target** `next/tests/budgets`

Version targets for inspection bytes, rule count, allocations, wall time, queues and cardinality. Define machine metadata, idle comparator and p50/p95/p99 collection with synthetic traffic.

**Acceptance** — A sample dataset computes percentiles and marks unmeasured budgets unknown. A budget breach fails comparison.

## BW-008 · Design the migration ledger

**Target** `next/docs/migration.md`

Crosswalk legacy app, origin, event, policy and mode fields to new contracts. Classify unsupported rules explicitly. Plan no-write import preview, route switch and rollback.

**Acceptance** — A fictional two-host migration distinguishes gateway origin from NGINX-owned upstream and records untranslatable fields.

## BW-009 · Create the evidence harness

**Target** `next/tests/harness`

Add an offline runner for named suites, benign fixtures and sanitized evidence. Track tool versions, source revision, test count and skipped requirements without raw traffic.

**Acceptance** — Empty suites, skipped prerequisites and intentionally failed assertions cannot produce a green report.

## BW-010 · Gate the baseline

**Target** `next/docs/releases/0.1.md`

Review the inventory against repository paths. Run the boundary, budget and harness checks and record unresolved environment constraints.

**Acceptance** — The baseline is reproducible offline with explicit rollback to the untouched original stack.
