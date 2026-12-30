# v1.4 · Response and cache protection

Extend inspection to selected responses with explicit pre-commit limits and streaming guarantees.

**Phase suite** (from repository root, once the phase has built its prerequisites)

```sh
cd next && cargo test --offline --locked --workspace && sh tests/response/run.sh
```

Follow [the execution contract](../RUN.md). Use targeted checks during implementation and the complete suite at the phase gate. Paths below are planned locations. Create missing targets and tests as needed.

## BW-191 · Model response phases

**Target** `next/contracts/response.md`

Describe headers, buffered bytes, stream boundaries, committed state and trailer ownership. Restrict disruptive actions to pre-commit decisions. Add a local response harness.

**Acceptance** — Tests distinguish a permitted pre-commit refusal from a post-commit observation with no invented status change.

## BW-192 · Connect NGINX filters

**Target** `next/nginx/src/response.c`

Register native header and body filters with compatible ordering, bounded state and correct backpressure. Respect HEAD, internal errors, ranges and final buffers.

**Acceptance** — A benign streamed response arrives intact exactly once. Abort, reload and empty responses release context.

## BW-193 · Connect gateway responses

**Target** `next/services/gateway/internal/response`

Mirror supported filter behavior on the Go transport. Preserve cancellation, trailer semantics, compressed bytes and content length for unmodified bodies.

**Acceptance** — The two adapters agree on headers and body coverage for supported fixtures. Streaming latency stays within budget.

## BW-194 · Detect sensitive categories

**Target** `next/core/src/response/privacy.rs`

Apply opt-in metadata and bounded structured-field checks for confidential classifications and accidental diagnostics. Emit category counts only. Keep default response inspection disabled.

**Acceptance** — Synthetic marked fields trigger safe evidence. No matched fragment, private field value or raw response enters storage.

## BW-195 · Enforce browser policy

**Target** `next/core/src/response/browser.rs`

Validate origin-specific CORS allowlists, credential rules, preflight behavior, Vary and cookie security attributes. Coordinate header ownership with native profiles.

**Acceptance** — A trusted origin receives consistent preflight and actual responses. Unapproved origins receive no permission headers.

## BW-196 · Guard shared caches

**Target** `next/packaging/nginx/cache`

Generate explicit cache keys and bypass rules for authenticated, cookie-varying, private, error and tenant-specific responses. Avoid cross-site cache sharing.

**Acceptance** — Two fictional tenants using the same route never receive each other’s data. Private pages are never shared.

## BW-197 · Protect redirects and downloads

**Target** `next/core/src/response/links.rs`

Constrain redirect destinations and download metadata using configured local policy. Respect relative paths and internal redirects. Avoid blind response rewriting.

**Acceptance** — Valid same-site navigation and filenames survive unchanged. A forbidden destination yields the selected pre-commit action.

## BW-198 · Support long-lived traffic

**Target** `next/tests/response/streams`

Cover WebSocket handshake policy, server-sent events, long polls, gRPC trailers and HTTP upgrades. Keep unsupported frame inspection explicitly out of scope.

**Acceptance** — The first event is not delayed by whole-body buffering. Coverage shows handshake-only where the payload is opaque.

## BW-199 · Control diagnostic exposure

**Target** `next/web/console/src/response`

Show inspection scope, sampling, response costs, cache policy and skipped streams. Add a time-limited route disable path for response checks.

**Acceptance** — Response checks can be disabled without affecting request-side protection. Operators can see how much traffic was uninspected.

## BW-200 · Gate response integrity

**Target** `next/docs/releases/1.4.md`

Run filter ordering, body hash, backpressure, privacy and cancellation checks. Document response compatibility for both adapters.

**Acceptance** — No disruptive action occurs after headers are committed. No response content is retained by default.
