# v0.6 · Bedem first-party rules

Author original defensive detectors and policy packs. No Coraza, ModSecurity, imported CRS or remote feeds.

**Phase suite** (from repository root, once the phase has built its prerequisites)

```sh
cd next && cargo test --offline --locked --workspace && sh tests/nginx/run.sh
```

Follow [the execution contract](../RUN.md). Use targeted checks during implementation and the complete suite at the phase gate. Paths below are planned locations. Create missing targets and tests as needed.

## BW-051 · Create rule registry

**Target** `next/rules/registry`

Define Bedem IDs, descriptions, owner, confidence, cost, revision, applicable fields and false-positive notes. Validate metadata and reserve ranges per family.

**Acceptance** — Duplicate IDs, missing tests and invalid confidence fail the registry check. Every entry traces to an original rule.

## BW-052 · Check protocol consistency

**Target** `next/core/src/detect/protocol.rs`

Classify inconsistent HTTP metadata, declared media types, application method restrictions and unexpected parameter shape using the parsed contract. Delegate wire parsing to the server.

**Acceptance** — Normal proxy metadata stays clean. Synthetic inconsistent metadata yields a specific count label without altering forwarding.

## BW-053 · Score query-language indicators

**Target** `next/core/src/detect/query.rs`

Build a bounded contextual classifier for SQL and document-query syntax using abstract token categories and expected field types. Keep free-text inputs separate.

**Acceptance** — Benign search text, apostrophes and developer prose stay within the false-positive budget. Synthetic token categories exercise every decision branch.

## BW-054 · Classify markup contexts

**Target** `next/core/src/detect/markup.rs`

Use a bounded state model for unexpected active markup in plain-text fields. Respect declared rich text, encoded content and structured input contexts.

**Acceptance** — Documentation and rich-text fixtures remain usable. Abstract disallowed-context fixtures produce a stable evidence label.

## BW-055 · Guard filesystem semantics

**Target** `next/core/src/detect/path.rs`

Apply route-specific path and file reference constraints on normalized views, including restricted internal paths and allowed extensions. Avoid filesystem access.

**Acceptance** — Legitimate Unicode filenames and public assets match expected policy. Out-of-scope path classifications produce a count event.

## BW-056 · Protect command and template fields

**Target** `next/core/src/detect/context.rs`

Model restricted identifiers, template controls and interpreter-like token sequences for configured fields. Never execute or render customer input.

**Acceptance** — Ordinary punctuation and technical documentation pass. A synthetic forbidden token class affects only the selected field.

## BW-057 · Constrain destination fields

**Target** `next/core/src/detect/destination.rs`

Respect configured scheme, host and network allowlists for URL-bearing inputs. Classify unexpected destinations without making DNS or HTTP requests.

**Acceptance** — Local test labels exercise accepted, unknown and forbidden classes. The evaluator opens no socket and makes no claims about final application resolution.

## BW-058 · Combine signals transparently

**Target** `next/core/src/detect/score.rs`

Add per-family caps, stable reason order, weights, sensitivity profiles and route thresholds. Prevent repeated labels from inflating the same signal.

**Acceptance** — At-threshold and below-threshold fixtures explain score contributions. Count mode records the same proposal as block mode.

## BW-059 · Ship the baseline ruleset

**Target** `next/rules/baseline`

Assemble versioned conservative, balanced and strict profiles with count first, granular exclusions and documented coverage gaps. Provide an offline update diff.

**Acceptance** — Golden business fixtures measure each profile separately. Reverting a ruleset restores previous IDs and decisions.

## BW-060 · Gate original detections

**Target** `next/docs/releases/0.6.md`

Record authorship, evaluated categories, benign false-positive denominators, synthetic label coverage and limits. Run full policy and native suites.

**Acceptance** — No third-party rule files ship. No unmeasured detection or cloud-equivalence claims appear in the release report.
