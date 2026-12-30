# v0.2 · Native decision kernel

Implement a deterministic Rust library that has no network or filesystem work during evaluation.

**Phase suite** (from repository root, once the phase has built its prerequisites)

```sh
cd next && cargo test --locked --offline --workspace
```

Follow [the execution contract](../RUN.md). Use targeted checks during implementation and the complete suite at the phase gate. Paths below are planned locations. Create missing targets and tests as needed.

## BW-011 · Bootstrap the Rust core

**Target** `next/core/Cargo.toml`

Create a locked workspace, a library crate and a tiny local conformance runner. Forbid unsafe code in the decision crate. Pin a minimum tested toolchain.

**Acceptance** — An offline build runs a deterministic allow decision with no service dependencies.

## BW-012 · Borrow request data

**Target** `next/core/src/request.rs`

Use lifetime-bound byte slices for immutable request fields. Validate total lengths and duplicate counts before allocation. Expose explicit truncation flags.

**Acceptance** — Empty, non-text and capped fields return typed outcomes without conversion panics.

## BW-013 · Resolve authority

**Target** `next/core/src/authority.rs`

Separate listener identity, validated host, port and optional SNI. Normalize host case and trailing dots by policy, with documented IPv6 handling.

**Acceptance** — Two aliases resolve to one configured app. Ambiguous authorities and unknown hosts never select a default tenant.

## BW-014 · Track client identity

**Target** `next/core/src/client.rs`

Parse trusted hop metadata using validated network ranges. Preserve transport peer separately and expose a provenance enum to enforcement.

**Acceptance** — Untrusted forwarded metadata leaves the peer unchanged. Trusted IPv4 and IPv6 chains yield the expected first untrusted client.

## BW-015 · Normalize without rewriting

**Target** `next/core/src/normalize.rs`

Bound path and query normalization. Preserve original octets for forwarding, repeated keys and explicit parse failures. Declare which view each selector reads.

**Acceptance** — A benign international path, repeated filters and invalid input have stable documented outcomes. Original bytes survive evaluation.

## BW-016 · Implement the action lattice

**Target** `next/core/src/decision.rs`

Resolve hard safety checks, rule observations, terminal actions, defaults and final count projection. Keep authentication and parser safety independent of WAF mode.

**Acceptance** — An earlier count cannot suppress a later deny. An allow cannot undo a mandatory safety failure. Observed and applied fields differ correctly.

## BW-017 · Enforce resource accounting

**Target** `next/core/src/budget.rs`

Debit parsing, match work and bounded labels per request. Use checked arithmetic and typed exhaustion, with no silently successful partial evaluation.

**Acceptance** — Boundary values at limit minus one, limit and limit plus one return exact costs and outcomes.

## BW-018 · Pin immutable generations

**Target** `next/core/src/snapshot.rs`

Model compiled policy lifetimes with shared immutable handles. Retain the active generation for in-flight requests and bound retired memory.

**Acceptance** — A held request sees generation A throughout a change to B. Failed replacement preserves A without leaking references.

## BW-019 · Ship a conformance corpus

**Target** `next/tests/conformance`

Create original synthetic JSON fixtures with expected normalized views, actions, audit labels and processing limits. Add deterministic sorting for comparisons.

**Acceptance** — Run the same fixtures twice with a controlled clock and compare canonical outputs byte for byte.

## BW-020 · Gate the kernel

**Target** `next/docs/releases/0.2.md`

Review panic paths, resource accounting and all non-text inputs. Record latency and allocations against the baseline on a named host.

**Acceptance** — All core fixtures pass offline and the measured budget table and conservative fallback behavior are documented.
