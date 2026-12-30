# v0.3 · Policy language and compiler

Own the rule format and evaluation model. Keep rule authoring declarative and bounded.

**Phase suite** (from repository root, once the phase has built its prerequisites)

```sh
cd next && cargo test --offline --locked --workspace
```

Follow [the execution contract](../RUN.md). Use targeted checks during implementation and the complete suite at the phase gate. Paths below are planned locations. Create missing targets and tests as needed.

## BW-021 · Write a versioned schema

**Target** `next/contracts/policy/v1`

Define strict local YAML with IDs, scopes, selectors, allowed operators, mode, exception expiry and defaults. Reject duplicate definitions, unbounded expansion, unknown options and URLs.

**Acceptance** — Round-trip a two-route policy. A misspelled mode and a remote include produce located diagnostics.

## BW-022 · Build typed selectors

**Target** `next/core/src/policy/fields.rs`

Implement path, method, host, media type, header, cookie name, query, CIDR and metadata access with explicit any/all semantics.

**Acceptance** — Absent values do not equal empty. Repeated names and case-insensitive headers match the contract.

## BW-023 · Limit operator cost

**Target** `next/core/src/policy/operators.rs`

Implement exact, prefix, range, set, bounded pattern and CIDR matching. Precompile patterns with a linear-time library and memory limits. Exclude user scripts.

**Acceptance** — Unsupported constructs fail compilation. Equivalent literal and set policies agree on a small fixture set.

## BW-024 · Compose conditions

**Target** `next/core/src/policy/tree.rs`

Support all, any, negation and scoped labels with bounded nesting, branch count and short circuiting. Validate label dependencies and reject cycles.

**Acceptance** — Truth tables include missing fields. A cycle and over-depth tree fail before activation.

## BW-025 · Order groups and actions

**Target** `next/core/src/policy/order.rs`

Define numeric group priority, stable rule tie handling, terminal actions, skip-by-ID constraints and per-rule count. Reserve immutable mandatory checks.

**Acceptance** — Reshuffling YAML map keys preserves decisions. A scoped skip leaves other rules and mandatory checks active.

## BW-026 · Compile immutable plans

**Target** `next/core/src/policy/compiler.rs`

Turn validated policies into indexed plans by application, route and phase. Include version, digest, build limits and normalized diffs.

**Acceptance** — Semantically equivalent documents compile identically. A changed action appears in the diff without leaking field values.

## BW-027 · Implement local policy CLI

**Target** `next/cli/policy`

Provide lint, explain, diff and dry-run for synthetic request descriptions. Return distinct exit codes for invalid plans, denied cases and incompatible versions.

**Acceptance** — A user can identify the deciding rule from a fixture without printing a sensitive header or starting a server.

## BW-028 · Manage exceptions

**Target** `next/core/src/policy/exceptions.rs`

Require reason, owner, expiry and exact rule or field scope. Emit expiry warnings and reject overly broad exceptions by default.

**Acceptance** — Time-controlled tests show expiry restores one rule while unrelated apps and fields stay protected.

## BW-029 · Build profile inheritance

**Target** `next/core/src/policy/merge.rs`

Merge fleet baseline, site and route overrides with protected minimums. Report final values and the source of each value without secrets.

**Acceptance** — A location can tighten request size. A forbidden relaxation fails with a clear source path.

## BW-030 · Gate the policy contract

**Target** `next/docs/releases/0.3.md`

Freeze initial fixtures and CLI examples. Compare reference and indexed execution across each rule family with deterministic synthetic data.

**Acceptance** — No unexplained mismatches, unbounded patterns or hidden network dependencies remain. Record schema change procedure.
