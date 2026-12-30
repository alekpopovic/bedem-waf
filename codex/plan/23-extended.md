# v1.7 · NGINX extended coverage

Audit effective edge configuration offline, including optional protocols. Expose boundaries between HTTP WAF and transport hardening.

**Phase suite** (from repository root, once the phase has built its prerequisites)

```sh
cd next && sh tests/edge/run.sh && sh tests/extended/run.sh
```

Follow [the execution contract](../RUN.md). Use targeted checks during implementation and the complete suite at the phase gate. Paths below are planned locations. Create missing targets and tests as needed.

## BW-221 · Inventory effective configuration

**Target** `next/cli/nginx/audit`

Read local effective configuration through a bounded parser, map includes and inheritance and summarize effective controls by server and route. Never persist raw configuration. Create synthetic snippet tests.

**Acceptance** — Nested overrides resolve correctly. Unknown syntax yields an incomplete finding and secrets are absent from reports.

## BW-222 · Assess HTTP protocol coverage

**Target** `next/packaging/nginx/protocols`

Add capability-gated HTTP/2 and HTTP/3 guidance for local TLS, stream ceilings, transport timeouts, body budgets and fallback listeners. Avoid assumptions about compiled support.

**Acceptance** — Every declared protocol is tested against a matching build or listed unsupported. A missing QUIC build cannot earn a green check.

## BW-223 · Protect internal handoffs

**Target** `next/packaging/nginx/handoffs`

Review proxy, FastCGI, uWSGI, SCGI and gRPC forwarding ownership, timeouts, methods, identity propagation and internal redirect restrictions. Use isolated examples.

**Acceptance** — A local fixture for each claimed backend preserves the application identity contract. Unsupported handoffs raise a specific warning.

## BW-224 · Review secure resources

**Target** `next/packaging/nginx/resources`

Add opt-in local file authorization and time-limited resource policies using reviewed signing libraries. Inventory native secure-link capability separately. Protect keys and enforce expiry.

**Acceptance** — Expired resources, wrong-site grants and wrong routes are refused. Public assets remain cacheable where configured.

## BW-225 · Harden stream services

**Target** `next/packaging/nginx/stream`

Generate optional TCP/UDP address ACL, connection, timeout, proxy identity, SNI routing and TLS examples using installed native capabilities. Keep HTTP parsing disabled for opaque streams.

**Acceptance** — NGINX validates a supported stream profile. Reports mark passthrough traffic as transport-only with no body coverage.

## BW-226 · Review mail listeners

**Target** `next/cli/nginx/mail`

Provide read-only local checks for configured mail TLS, STARTTLS requirements, trust boundaries and credential logging. Do not add an authentication provider or a mail proxy service.

**Acceptance** — A synthetic mail configuration produces risk findings only. An installation without mail support remains unaffected.

## BW-227 · Check process isolation

**Target** `next/cli/nginx/host`

Audit local file ownership, writable paths, key permissions, worker identity, core dumps, logs, temporary files, package manifest and module search paths using read-only checks.

**Acceptance** — A fictional filesystem fixture reports unsafe permissions with safe remediation advice. No host mutation or outbound lookup occurs.

## BW-228 · Detect configuration drift

**Target** `next/services/agent/internal/drift`

Compare sanitized effective control fingerprints to approved versions. Surface unprotected locations, early returns, missing modules, permission changes and unexpected exceptions.

**Acceptance** — A changed nested location triggers an actionable finding. Restoring it clears drift without sending raw configuration to the console.

## BW-229 · Explain coverage locally

**Target** `next/web/console/src/coverage`

Create a per-site matrix for native controls, Bedem rules, limited inspection, exceptions and unknowns. Link each finding to local guidance and policy version.

**Acceptance** — An operator can tell when TLS terminates elsewhere and which requests were inspected. Unknown support is never displayed as enabled.

## BW-230 · Gate edge coverage

**Target** `next/docs/releases/1.7.md`

Run all optional profiles on applicable builds and compare findings to the coverage inventory. Verify that audit is local, read-only and restricted to operator-provided inputs.

**Acceptance** — The release lists each supported native control and prerequisite, without claiming all vendor modules or non-HTTP WAF support.
