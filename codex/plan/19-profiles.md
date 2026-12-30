# v1.3 · Application and upload profiles

Create operator-selectable profiles with real examples and explicit compatibility boundaries.

**Phase suite** (from repository root, once the phase has built its prerequisites)

```sh
cd next && cargo test --offline --locked --workspace && sh tests/profiles/run.sh
```

Follow [the execution contract](../RUN.md). Use targeted checks during implementation and the complete suite at the phase gate. Paths below are planned locations. Create missing targets and tests as needed.

## BW-181 · Package WordPress defaults

**Target** `next/rules/profiles/wordpress`

Map login, admin, REST, cron, XML-RPC and upload routes. Keep XML-RPC and automation restrictions opt-in. Provide a local synthetic WordPress flow runner.

**Acceptance** — An editor can save a rich article and upload an image. A private management route remains restricted.

## BW-182 · Protect commerce workflows

**Target** `next/rules/profiles/commerce`

Separate catalog, search, cart, checkout and authenticated account pages. Exclude personalized responses from caching and provide conservative form inspection limits.

**Acceptance** — Navigation and a synthetic cart update work without repeated challenges. No real payment data enters tests.

## BW-183 · Support Rails applications

**Target** `next/rules/profiles/rails`

Model authenticity headers, nested form fields, method overrides, direct uploads and Action Cable upgrade paths. Document application-side CSRF ownership.

**Acceptance** — A normal Rails form and allowed WebSocket upgrade pass. Undeclared override methods are flagged in count mode.

## BW-184 · Support JSON services

**Target** `next/rules/profiles/json`

Create bounded policies for Go, Node and typed REST applications. Distinguish public health, internal admin, bulk requests and private diagnostics.

**Acceptance** — A normal JSON write succeeds. Oversized bulk input has a different policy outcome from malformed content.

## BW-185 · Inspect upload metadata

**Target** `next/core/src/files/metadata.rs`

Collect minimal extension, declared type, size and bounded signature class. Detect type disagreement locally without executing, unpacking or retaining files.

**Acceptance** — A benign image, empty file and mismatched synthetic descriptor produce three stable reason classes.

## BW-186 · Limit archive processing

**Target** `next/core/src/files/archive.rs`

Support narrow metadata inspection for declared archive types with size, nesting, entry and time bounds. Do not extract files to disk. Mark opaque and encrypted content unknown.

**Acceptance** — A small synthetic archive is classified within budget. Unsupported containers are never described as malware-free.

## BW-187 · Protect XML operations

**Target** `next/core/src/body/xml.rs`

Support bounded, non-resolving structural parsing for configured XML and SOAP routes. Disable external resources, network and file expansion. Validate element and namespace allowlists.

**Acceptance** — A local valid document passes. Unsupported constructs are classified without any external I/O.

## BW-188 · Guide profile tuning

**Target** `next/web/console/src/profiles`

Provide profile install preview, route conflict detection, local exceptions, upgrade diff and revert. Persist the source revision of every derived policy.

**Acceptance** — An operator upgrades one site while preserving a scoped exception and leaves a second site unchanged.

## BW-189 · Exercise compatibility upgrades

**Target** `next/tests/profiles/compatibility`

Maintain small fictional application flows per profile. Evaluate conservative and strict versions with release-specific expected reasons and compare prior results.

**Acceptance** — A changed outcome must reference a documented reason. Unaffected fixture counts and response bytes remain stable.

## BW-190 · Gate application packs

**Target** `next/docs/releases/1.3.md`

Document each profile’s limits, expected application responsibilities, false-positive notes and safe removal. Run both adapters against the fixture set.

**Acceptance** — No pack implies antivirus scanning or application-level authorization. Local uninstall restores the underlying baseline.
