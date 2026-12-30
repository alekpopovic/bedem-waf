# v1.2 · Account and business abuse

Protect sensitive workflows using application-approved local signals. Avoid collection of passwords, payment data or durable fingerprints.

**Phase suite** (from repository root, once the phase has built its prerequisites)

```sh
cd next && cargo test --offline --locked --workspace && sh tests/abuse/run.sh
```

Follow [the execution contract](../RUN.md). Use targeted checks during implementation and the complete suite at the phase gate. Paths below are planned locations. Create missing targets and tests as needed.

## BW-171 · Declare sensitive routes

**Target** `next/rules/workflows`

Define login, signup, reset, OTP, search, checkout and inventory actions by route and method. Bind each to explicit success and failure signals. Create a local workflow fixture runner.

**Acceptance** — A generic 200 response is never interpreted as a successful login without approved semantics.

## BW-172 · Associate local outcomes

**Target** `next/core/src/abuse/outcome.rs`

Consume trusted origin status classes and configured internal response markers. Remove private markers before delivery and expire incomplete transactions.

**Acceptance** — Cancelled or ambiguous origin responses contribute to unknown outcomes only. Client-supplied assertions do not affect reputation.

## BW-173 · Detect login bursts

**Target** `next/core/src/abuse/login.rs`

Use expiring pseudonymous account and network counters for repeated failures. Apply per-route windows, cooldowns, reason codes and progressive actions.

**Acceptance** — Normal retries and a busy shared address stay under agreed false-positive bounds. Test data contains no credentials.

## BW-174 · Identify distributed patterns

**Target** `next/core/src/abuse/cohort.rs`

Model distinct account and network fan-out with bounded summaries, minimum samples and an uncertainty band. Keep recommendations in observation until reviewed.

**Acceptance** — Low-volume cohorts do not trigger automatic bans. Synthetic distributed failures yield an interpretable signal and expire.

## BW-175 · Protect registration flows

**Target** `next/core/src/abuse/signup.rs`

Apply local velocity policies and completion ratios for registration, verification and resets. Limit repeated challenge cycles and minimize disclosure in public responses.

**Acceptance** — Different account states return equivalent public error templates. A valid retry works after cooldown.

## BW-176 · Apply business quotas

**Target** `next/core/src/abuse/business.rs`

Support route-weighted quotas for expensive reads, reservations and checkout with scoped service exceptions. Keep authoritative stock, payment and identity decisions in the application.

**Acceptance** — Synthetic retries consume only the declared budget. No financial or inventory mutation is performed by the WAF.

## BW-177 · Manage scrape policy

**Target** `next/core/src/abuse/navigation.rs`

Use bounded navigation diversity, response volumes and rate shape to distinguish excessive collection from ordinary browsing. Support allowlisted owner automation and API clients.

**Acceptance** — A legitimate long reading session and an approved local crawler do not receive indistinguishable penalties.

## BW-178 · Review temporary restrictions

**Target** `next/web/console/src/abuse`

Add reason history, remaining TTL, local acknowledgement, manual release and policy-specific exceptions. Preserve privacy across aggregated subjects.

**Acceptance** — A reviewer can remove one mistaken restriction without clearing unrelated rate counters or revealing account data.

## BW-179 · Measure intervention cost

**Target** `next/tests/abuse/quality`

Report challenge friction, abandonment, retry success, false restriction and unknown outcome fractions by workflow and supported client class.

**Acceptance** — A synthetic cohort reconciles to raw counts. Tiny cohorts are suppressed and no fabricated success rate is displayed.

## BW-180 · Gate abuse controls

**Target** `next/docs/releases/1.2.md`

Evaluate false positives, shared networks, accessibility and resilience to missing outcome information. Demonstrate instant count-only rollback.

**Acceptance** — The protections remain optional, explainable and local. The release makes no claim to validate ownership of an application account.
