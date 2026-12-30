# Architecture decision · one local engine, two delivery paths

**Status** — Proposed for the new implementation. The starting point is the [existing gateway tree](https://github.com/alekpopovic/bedem-waf/tree/bb8854443bbf10012b809b74615b3acb099f1409). Version numbers in this kit identify objectives, not released artifacts.

## Decision

Make the native NGINX HTTP module the first supported integration. A second, independently deployable Go gateway makes sense when operators cannot install modules, when a Kubernetes Service is the simplest boundary, or when the origin does not use NGINX. Both must link the same Rust decision core through a small C ABI. Never route a request through both by default. One enforcement point owns one decision, one rate charge and one event.

| Option | Benefits | Cost and decision |
| --- | --- | --- |
| Module only | Uses the existing proxy and routing. No additional proxy hop. | Tied to NGINX build and process lifetime. Would exclude other deployments. |
| Gateway only | Portable process, straightforward service isolation. | Adds a proxy when NGINX is already the edge and misses the primary goal. |
| Module plus optional gateway | Native default and a route for other environments. Shared behavior and fixtures. | Two adapters and packaging matrices. Accept the cost only with conformance gates. |

## Source ownership

| Planned root | Responsibility |
| --- | --- |
| `next/core` | Safe Rust evaluation, policy compiler, first-party detection, classification, resource accounting and immutable snapshots |
| `next/ffi` | Audited Rust boundary, versioned C header, lengths and lifetimes, local errors and native tests |
| `next/nginx` | Thin NGINX C adapter, shared memory, body callbacks, phase hooks and filters |
| `next/services/gateway` | New Go HTTP proxy with cgo adapter and local origin mapping |
| `next/services/agent` | Optional local installation, generation coordination, health and rollback |
| `next/services/control` | New Go control API, local identity, tenant boundaries, releases and PostgreSQL |
| `next/services/worker` | New Go retention, aggregation, offline analysis and regional coordination jobs |
| `next/web` | Self-hosted Next.js Community console and static challenge pages |
| `next/contracts`, `next/rules`, `next/cli` | Schemas, owned packs and local operator commands |
| `next/packaging`, `next/build`, `next/tests` | Images, Helm, native packages, cached builds, fixtures and evidence |

Existing top-level services, UI, database and Compose stay available for comparison and cutback. A new installation has its own schema, identifiers, ports, secrets and caches. Use the legacy tree as behavioral evidence only. Do not link its packages, transplant its implementation or import rules from Coraza, ModSecurity or OWASP CRS. A legacy conversion creates a draft and a gap report. Replacement of the old default is a separate operational decision after verified migration.

## Deployment boundaries

**Standalone module.** NGINX terminates HTTP, handles upstream selection, and calls the local Rust library inside its worker. Package the PIC library with the C module. No network hop to a decision service, Go runtime in the worker, database, daemon or remote rules. Operators can load a validated local policy, start in count mode and inspect sanitized local events.

**Standalone gateway.** Use the new Go binary plus the same compiled Rust library and a separate host-to-origin map. Trusted downstream TLS and origin verification belong to the adapter. The cgo build is an explicit distribution cost. Unsupported targets fail the build or startup. No silent no-op engine.

**Managed installation.** The optional private agent stages versioned bundles. The API, console, worker and PostgreSQL share an operator-controlled network. Optional local ClickHouse serves large event stores. A single host can use files alone. Keep local counters as the default. Fleet limits can use preallocated quota leases with bounded uncertainty. Never perform synchronous network lookups inside a native request handler.

**Kubernetes.** Use an independently packaged Service in either mode. See [Kubernetes](KUBERNETES.md). The selected mode and managed flag are orthogonal.

## Request contract

1. Validate configured listener, host and app before selecting a policy. Trust forwarding metadata only from configured transport peers. Never route using an untrusted field supplied by a client.
2. Pin one policy generation and stable request ID. Preserve the original bytes and a bounded normalized view. The server owns HTTP framing. Mandatory checks must precede origin delivery and must remain effective with rewrites, other access handlers, internal redirects and error pages.
3. Evaluate hard limits, rate budgets, rule groups, contextual detectors and opt-in bot and API logic. Record skipped coverage and partial bodies explicitly. Keep scarce work bounded by route and global policy. No unbounded expression engine, arbitrary script or public lookup.
4. Compute proposed and applied outcomes separately. Count records would-block and leaves application delivery unchanged. Independent transport, identity, invalid binding and safety failures still apply. Allow continues normal authorization. Deny returns a generic 403, quota uses 429 and policy-unavailable uses explicit failure, typically 503. A challenge is restricted to enabled browser routes.
5. Send allowed requests upstream once. Preserve body, headers, streaming and cancellation. Apply response checks before commitment only. After commitment record observations and preserve protocol semantics.
6. Emit one privacy-minimized event with bounded identifiers, mode, proposed and applied decisions, reason, status, latency, deployment and inspection coverage. Exclude credentials, query values, raw bodies and persistent fingerprints. Count telemetry drops explicitly.

## Native risk controls

- Validate the NGINX module against each binary version, build signature, architecture and libc. Keep nonblocking operations on worker threads. Use worker-safe offload for expensive loads or mark unsupported. A stall in the Rust library can stall the NGINX worker. Validate worst-case latency and memory before each support claim.
- The adapter owns NGINX pools. A Rust borrow must end before the foreign buffer expires. Explicit constructors, destructors and size negotiation cover shared ABI data. Never unwind across the C boundary. Keep mutable counters behind bounded adapter interfaces.
- Validate and stage immutable policy generations outside requests. Require prepare and activation acknowledgements, track partial convergence, retain a bounded prior generation and release it after readers drain. No policy on cold start means failed readiness for protected routes. Last-known-good service has an explicit age limit.
- Policy-only activation should work without restarting NGINX. Listener and module changes still follow validated NGINX reload or replacement procedures. Keep generation and binary rollback distinct.

## Offline boundary

Write the application-specific engine, language, rules, dashboard, challenges, fleet protocol and adapters from scratch. Use reviewed local standard libraries and pinned dependencies for cryptography, TLS, authentication primitives, parsers and storage. Keep licenses and offline build inputs auditable. No hand-written cryptography. No external identity provider, hosted CAPTCHA, cloud WAF, public ACME, third-party bot feed, geolocation API, remote rules, webhooks, analytics SaaS, telemetry beacon, CDN or vendor account. Network labels come from owner-maintained files and may be unknown. Certificates come from operator files or Secrets. Management uses only operator-owned services. Validate outbound isolation in runtime tests, including the browser and disconnected cold starts.

## Qualification

Advance from observation to enforcement using labeled benign fixtures, bounded synthetic policy violations, measured latency and explicit operator approval. Track false positives and unknown coverage. Every release gate records exact tested versions, rollback, limitations and evidence. Local HTTP controls cannot absorb upstream link saturation. Cloud product capabilities are design references only. Detection quality, performance and resilience remain unmeasured until qualified.

## Engineering references

Read-only design references. These are not runtime integrations.

- [NGINX phases and request processing](https://nginx.org/en/docs/dev/development_guide.html) and [core directives](https://nginx.org/en/docs/ngx_core_module.html)
- [NGINX modules](https://nginx.org/en/docs/), [client address trust](https://nginx.org/en/docs/http/ngx_http_realip_module.html), [TLS](https://nginx.org/en/docs/http/ngx_http_ssl_module.html) and [rate limiting](https://nginx.org/en/docs/http/ngx_http_limit_req_module.html)
- [AWS bot control concepts](https://docs.aws.amazon.com/waf/latest/developerguide/waf-bot-control.html), [Cloudflare schema validation](https://developers.cloudflare.com/api-shield/security/schema-validation/) and [Google adaptive protection](https://cloud.google.com/armor/docs/adaptive-protection-overview)
