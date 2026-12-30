# Security coverage and ownership

All targets below are planned. A feature becomes supported only after measured evidence on a named build. The matrix is scoped to defensive features usable on operator-controlled infrastructure. No open-ended claim of coverage for every NGINX build, vendor extension or cloud product is implied.

| Control | Owner and phase | Acceptance evidence |
| --- | --- | --- |
| Trusted peer, Host, SNI and canonical request view | [Rust](plan/02-core.md) and [NGINX](plan/08-edge.md) | Direct versus trusted peer, IPv6 and two-site tests |
| Local DSL, conditions, rule groups, allow/count/block, exclusions and labels | [Compiler](plan/03-policy.md) | Stable ordering, scoped exceptions, strict bounds and diff |
| Dynamic module, worker lifecycle and protected routes | [Native C](plan/04-nginx.md) | Native build matrix, reload under traffic and origin counts |
| Body size, forms, JSON, multipart, content coding and opaque inputs | [Body](plan/05-body.md) | Per-state outcome, cancellation, exact forwarding and resource use |
| SQL and document-query indicators, markup, paths, command and template fields, destination constraints | [Original local rules](plan/06-detection.md) | Authorship, reason labels, benign regressions, no automatic remote requests |
| Standalone proxy, upstream validation, errors and timeouts | [Go gateway](plan/07-gateway.md) | Shared fixtures with the native module |
| TLS, mutual TLS, session handling, local revocation and trusted upstream TLS | [Native profiles](plan/08-edge.md) | Local CA fixtures and mounted certificate rotation |
| ACLs, local basic auth, real IP, PROXY protocol, internal routes, method and filesystem restrictions | [Native profiles](plan/08-edge.md) | Build-specific nginx -t and request delivery checks |
| CSP, HSTS, frame policy, MIME, referrer, permissions, cookies, CORS | [Edge](plan/08-edge.md) and [response](plan/20-response.md) | Header inheritance, preflight and error cases |
| Header and slow-client limits, rate, connections, concurrency, load shedding | [Native plus local budgets](plan/09-limits.md) | Measured memory, bounded keys and fair expiry |
| Local bans, IP reputation, manual CIDR, geographic and ASN classifications | [Local sets](plan/09-limits.md) | Unknown without data, deterministic refresh and expiry |
| Automation scoring, local challenge and accessibility, exception registry | [Bot controls](plan/10-bots.md) | No-script and API outcomes, false challenges and no public requests |
| Versioning, last-known-good, hot rule changes and offline bundles | [Agent](plan/11-agent.md) | Crash recovery and per-worker generation timeline |
| Local MFA, tenant scoping, roles, change approvals, private node identity | [Control](plan/12-control.md) | Cross-tenant denials, key rotation and restore |
| Shadow decisions, simulation, gradual rollout and automatic pause | [Rollout](plan/13-events.md) | Coverage denominator, no double charge and cutback |
| Event privacy, local metrics, analytics, search and reports | [Events](plan/13-events.md) and [console](plan/14-console.md) | Reconciled counts, bounded storage and authorized export |
| Monitor, tune and roll back all Community functions | [Console](plan/14-console.md) | Local sessions, keyboard navigation and no external browser calls |
| Kubernetes, Helm, existing routing, pod isolation and origin lockdown | [Cluster](plan/15-kubernetes.md) | Disposable cluster, actual CNI isolation and rollback |
| Linux native builds, containers, multi-architecture and offline installation | [v1.0](plan/16-stable.md) | Native runs on AMD64 and ARM64, package removal and restoration |
| API inventory, OpenAPI, GraphQL cost, JWT, API keys and gRPC | [API](plan/17-api.md) | Schema drift, unsupported coverage and bounded evaluation |
| Login, signup, reset, scraping, inventory and business quotas | [Abuse](plan/18-abuse.md) | Local synthetic outcomes, false restrictions and cooldown |
| WordPress, commerce, Rails, JSON, XML and uploads | [Profiles](plan/19-profiles.md) | Profile journeys, file bounds and no content retention |
| Response privacy, redirects, cache isolation, WebSocket handshake and SSE | [Filters](plan/20-response.md) | Pre-commit decisions, stream preservation and cache isolation |
| Adaptive local baselines, tuning, recommendations and incident inbox | [Adaptive](plan/21-adaptive.md) | Cold start, data gaps, human review and recovery |
| Quota leases, fleet consistency, HA, private backup and recovery | [Fleet](plan/22-fleet.md) | Partitions, bounded drift and restore exercises |
| HTTP/2, HTTP/3, FastCGI, SCGI, uWSGI, secure resources, stream ACLs and mail TLS review | [Extended](plan/23-extended.md) | Per-build capability matrix with explicit transport-only limits |
| Drift, local permissions, effective configuration and version provenance | [Extended](plan/23-extended.md) and [v2.0](plan/24-release.md) | Read-only operator input, disabled controls and reproducibility report |

## Explicit limits

The HTTP module does not inspect encrypted pass-through content, act as a network scrubber, replace antivirus or decide application object permissions. Challenges provide a signal, never proof of identity. Locally learned patterns have no global threat feed. Unsupported protocols, early NGINX responses, unknown data and incomplete bodies require visible coverage states. Use reviewed TLS and cryptographic libraries. Avoid new cryptographic protocols. Keep comparisons with cloud offerings tied to demonstrated capabilities.
