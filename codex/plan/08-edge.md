# v0.8 · NGINX security profiles

Generate opt-in, version-aware NGINX Open Source profiles. Never rewrite operator configuration implicitly.

**Phase suite** (from repository root, once the phase has built its prerequisites)

```sh
cd next && sh tests/nginx/run.sh && sh tests/edge/run.sh
```

Follow [the execution contract](../RUN.md). Use targeted checks during implementation and the complete suite at the phase gate. Paths below are planned locations. Create missing targets and tests as needed.

## BW-071 · Detect build capabilities

**Target** `next/cli/nginx/capabilities`

Parse captured nginx -V data for modules, version and build flags. Require explicit runtime confirmation where flags alone are inconclusive. Build a fixture runner for rendering and nginx -t.

**Acceptance** — Two different builds yield distinct manifests. Unsupported optional modules produce actionable configuration errors.

## BW-072 · Harden TLS listeners

**Target** `next/packaging/nginx/tls`

Create a local certificate profile for supported TLS versions, named listeners, session settings and explicit default-server behavior. Disable external certificate fetching. Document rotation from mounted files.

**Acceptance** — Local handshake tests verify expected names, certificate replacement and invalid-file rollback using a private test CA.

## BW-073 · Support mutual TLS

**Target** `next/packaging/nginx/mtls`

Separate downstream client verification from upstream server verification. Support local CA and revocation files, verification depth, identity metadata and controlled failure responses.

**Acceptance** — Valid clients succeed. Missing or expired credentials fail on protected routes. Forwarded identity from an untrusted peer is ignored.

## BW-074 · Constrain the origin

**Target** `next/packaging/nginx/upstream`

Use explicit upstream names, TLS verification, bounded retries for safe methods, internal routes and restricted listeners. Preserve original origin lockdown guidance.

**Acceptance** — An invalid origin identity fails safely. A non-idempotent test request is never duplicated after a transport error.

## BW-075 · Preserve client provenance

**Target** `next/packaging/nginx/realip`

Generate trusted-peer configuration for direct, private proxy and optional PROXY protocol listeners. Assign identity normalization to one component and document source ranges.

**Acceptance** — Peer-based and trusted-hop fixtures agree with kernel identity. A direct listener never consumes proxy-only metadata.

## BW-076 · Protect server defaults

**Target** `next/packaging/nginx/server`

Define allowed methods, host mapping, static file roots, hidden file handling, directory listing, symlink policy, server token minimization and private status routes.

**Acceptance** — A synthetic site serves intended public assets. Unknown hosts and private metadata do not reach the application.

## BW-077 · Set resource ceilings

**Target** `next/packaging/nginx/limits`

Bound header buffers, body sizes, connection idle times, request read deadlines, upstream waits and temporary file use. Provide separate upload and long-poll profiles.

**Acceptance** — A normal upload and long poll work in their profile. Ceiling violations are separately counted as native failures.

## BW-078 · Manage browser headers

**Target** `next/packaging/nginx/headers`

Generate CSP report-only first, frame controls, MIME sniffing protection, referrer and permissions policy. Enable HSTS only with explicit host approval. Evaluate inheritance and upstream duplicates.

**Acceptance** — Success, redirect and error responses have one intended value per managed header. Parent-domain HSTS remains opt-in.

## BW-079 · Handle access controls

**Target** `next/packaging/nginx/access`

Compose address ACLs, local password file authentication and verified client identities. Exclude remote auth calls. Explain phase order, satisfy behavior and protected locations.

**Acceptance** — Each required check independently prevents origin delivery. A valid local user cannot override a mandatory WAF deny.

## BW-080 · Gate hardened profiles

**Target** `next/docs/releases/0.8.md`

Run config validation, local handshake and HTTP fixtures across all declared builds. Attach a before/after diff and rollback instructions per snippet.

**Acceptance** — Missing native capabilities fail clearly. No profile needs an external identity, DNS reputation or certificate service.
