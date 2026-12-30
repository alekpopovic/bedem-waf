# v0.7 · Independent Go gateway

Offer a newly built proxy for environments where installing an NGINX module is impractical. Share one native engine.

**Phase suite** (from repository root, once the phase has built its prerequisites)

```sh
cd next && cargo test --locked --offline --workspace && (cd services/gateway && go test -race ./...) && sh tests/parity/run.sh
```

Follow [the execution contract](../RUN.md). Use targeted checks during implementation and the complete suite at the phase gate. Paths below are planned locations. Create missing targets and tests as needed.

## BW-061 · Wrap the stable ABI

**Target** `next/services/gateway/internal/engine`

Implement a small cgo binding to the same Rust library. Define explicit lifetimes, generation ownership, cancellation and platform build tags. Keep Go pointers out of retained C storage.

**Acceptance** — A race-enabled test closes concurrent requests safely. FFI version mismatch prevents startup and there is no permissive stub.

## BW-062 · Separate targets from policies

**Target** `next/services/gateway/internal/routes`

Load strict routes from local config. Require an explicit origin only for the gateway. Bind hosts to tenants before policy lookup and isolate administrative listeners.

**Acceptance** — An unconfigured authority cannot select an origin. Module policies without origin data remain valid in the compiler.

## BW-063 · Implement proxy transport

**Target** `next/services/gateway/internal/proxy`

Build a fresh standard-library HTTP reverse proxy with bounded connection pools, transport deadlines, explicit upstream trust and cancellation. Reconstruct trusted headers from validated context.

**Acceptance** — A local echo origin receives the correct host and client metadata once. Connection failure produces a distinct gateway error.

## BW-064 · Stream inspection safely

**Target** `next/services/gateway/internal/body`

Mirror the body contract with bounded reads, exact prefix restoration, close ownership and cancellation. Support unknown lengths and type-specific limits.

**Acceptance** — The origin receives identical bytes at every size boundary in count mode. A rejected body consumes no upstream request.

## BW-065 · Map engine responses

**Target** `next/services/gateway/internal/verdict`

Handle allow, count, deny, challenge, quota and error decisions with the same status and safe reason model as NGINX. Keep diagnostic routes private.

**Acceptance** — Common fixtures produce matching actions and headers. Policy outage cannot return an empty successful response.

## BW-066 · Validate origin trust

**Target** `next/services/gateway/internal/transport`

Support local CA bundles, server-name validation and optional client identities through the platform TLS library. Reject unapproved targets and ambient proxy environment settings.

**Acceptance** — A local test CA succeeds only for the intended name. Invalid certificate or disallowed target cannot trigger plaintext fallback.

## BW-067 · Build operational lifecycle

**Target** `next/services/gateway/cmd/bedem-gateway`

Add config test, readiness, drain, graceful reload, shutdown deadlines and redacted logs. Keep public application paths distinct from administrative probes.

**Acceptance** — A slow benign request finishes during drain. Invalid replacement leaves the old route and policy pair active.

## BW-068 · Compare adapters

**Target** `next/tests/parity/run.sh`

Run the same synthetic request descriptions through local NGINX and the Go proxy against an instrumented origin. Compare proposal, effective action, reason, policy ID and origin count.

**Acceptance** — The suite rejects any unexplained mismatch. Transport-only variations require a named capability record.

## BW-069 · Provide parallel migration

**Target** `next/packaging/compose/gateway`

Build a new local Compose profile with an isolated network and harmless demo origin. Keep the original stack and ports available. Include a cutback procedure.

**Acceptance** — Start either topology independently from preloaded images and verify direct origin access is restricted in the new profile.

## BW-070 · Gate gateway parity

**Target** `next/docs/releases/0.7.md`

Measure both adapters on the same host with the same policies and body fixtures. Publish the load and memory delta and documented protocol differences.

**Acceptance** — The engine has one implementation. Both entry points can be removed independently and the original deployment remains reproducible.
