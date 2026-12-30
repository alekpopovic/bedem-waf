# v0.10 · First-party bot controls

Offer explainable local challenges with accessible and non-browser fallbacks. No third-party script or telemetry.

**Phase suite** (from repository root, once the phase has built its prerequisites)

```sh
cd next && cargo test --offline --locked --workspace && sh tests/parity/run.sh && sh tests/bots/run.sh
```

Follow [the execution contract](../RUN.md). Use targeted checks during implementation and the complete suite at the phase gate. Paths below are planned locations. Create missing targets and tests as needed.

## BW-091 · Classify automation signals

**Target** `next/core/src/bot/signals.rs`

Combine short-lived request cadence, route sequences, bounded header consistency and explicit local client identities. Document weak and strong categories.

**Acceptance** — A crawler user agent alone never proves identity. Synthetic browsers and shared-network users receive interpretable labels.

## BW-092 · Design bot actions

**Target** `next/core/src/bot/policy.rs`

Choose log, limit, interstitial, deny or exempt-a-single-check by route type and confidence. Separate human-facing pages from APIs and service calls.

**Acceptance** — In count mode no client sees a challenge. An API consumer never receives an unexpected HTML document.

## BW-093 · Define challenge state

**Target** `next/core/src/challenge/state.rs`

Bind short-lived state to site, policy generation and permitted destination using a reviewed library and operator-managed key material. Define expiry, rotation and single-use limits.

**Acceptance** — Expired, already used and wrong-site test tokens fail verification. A rotation overlap preserves only documented valid tokens.

## BW-094 · Render a local interstitial

**Target** `next/web/challenge`

Serve a minimal same-origin challenge with no remote scripts, fonts, pixels or trackers. Add a browser smoke runner and confine return navigation to validated routes.

**Acceptance** — The page renders offline under a strict CSP, supports keyboard navigation and never redirects off-site.

## BW-095 · Handle completion safely

**Target** `next/core/src/challenge/finish.rs`

Issue a short-lived, scoped secure clearance cookie after a valid interaction with explicit cache and CSRF policy. Prevent loops and preserve unsafe method semantics.

**Acceptance** — A valid GET can continue once. A pending POST is never automatically retried and no request body is stored.

## BW-096 · Offer accessible alternatives

**Target** `next/web/challenge/accessible`

Provide a no-script, non-visual path, localized instructions, bounded retries and a local operator exception workflow. Describe the limited assurance of interaction checks.

**Acceptance** — Keyboard and screen-reader checks pass. Unsupported clients get a clear next action without revealing rule internals.

## BW-097 · Recognize owned automation

**Target** `next/core/src/bot/identities.rs`

Create a local registry for operator jobs, verified service clients and private health checks using trusted transport identity. Add expiry and narrow route grants.

**Acceptance** — Copying a display name never grants privileged trust. An expired exception returns to baseline policy.

## BW-098 · Measure challenge quality

**Target** `next/tests/bots/quality`

Record issued, completed, failed, abandoned and repeated challenges by bounded cohort. Include a false-challenge review report using synthetic sessions.

**Acceptance** — All sessions reconcile to a known state. No persistent browser fingerprint, external URL or raw cookie appears.

## BW-099 · Implement emergency disable

**Target** `next/core/src/bot/rollout.rs`

Allow a time-bounded return to observation for challenge policies only. Require a reason and record who changed local configuration.

**Acceptance** — A challenge loop simulation clears immediately after rollback. Other protective checks remain enforced.

## BW-100 · Gate bot protections

**Target** `next/docs/releases/0.10.md`

Run browser, no-script, non-browser API and cross-adapter session suites in an isolated environment. Review retention, accessibility and false positives.

**Acceptance** — No remote requests occur. The documentation states what local interaction can and cannot establish about human identity.
