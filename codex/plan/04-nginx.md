# v0.4 · NGINX dynamic module

Connect the Rust kernel to a small native C adapter using a stable C ABI. Keep NGINX in charge of routing.

**Phase suite** (from repository root, once the phase has built its prerequisites)

```sh
cd next && cargo test --locked --offline --workspace && sh tests/nginx/run.sh
```

Follow [the execution contract](../RUN.md). Use targeted checks during implementation and the complete suite at the phase gate. Paths below are planned locations. Create missing targets and tests as needed.

## BW-031 · Define the native boundary

**Target** `next/ffi/include/bedem.h`

Introduce a dedicated Rust FFI crate with version and struct-size negotiation, byte spans, owned handles, error codes and explicit destructors. Contain panics at every exported entry.

**Acceptance** — A C harness creates, evaluates and releases a policy. Null inputs and incompatible versions return typed errors without unwinding.

## BW-032 · Build a matching module

**Target** `next/nginx/config`

Create ngx_http_bedem_module with NGINX auto/module and a PIC Rust static library. Capture exact NGINX version, build flags, libc and architecture. Add a local build and smoke runner.

**Acceptance** — A compatible binary loads the module under nginx -t. A mismatched fixture is rejected before rollout. No Go runtime is loaded into workers.

## BW-033 · Parse native directives

**Target** `next/nginx/src/config.c`

Register bedem, bedem_mode, bedem_policy and bedem_config with correct http, server and location contexts. Define unset, off and count inheritance separately.

**Acceptance** — A nested location inherits count. Invalid paths, duplicate declarations and unsupported actions fail configuration with line context.

## BW-034 · Bind worker lifecycle

**Target** `next/nginx/src/lifecycle.c`

Validate immutable configuration before enabling enforcement and initialize worker-local resources safely after fork. Register cleanup for graceful exit and failed initialization.

**Acceptance** — Repeated start, reload and stop cycles preserve active requests and release every handle. No thread or socket is inherited accidentally.

## BW-035 · Hook request processing

**Target** `next/nginx/src/access.c`

Select a phase before upstream content for mandatory inspection. Account for rewrite finalization, satisfy any, subrequests and internal redirects. Record coverage limits explicitly.

**Acceptance** — An allowed request continues through normal access checks once. A denied request never reaches the origin. An internal redirect cannot reuse a different route policy.

## BW-036 · Translate HTTP metadata

**Target** `next/nginx/src/request.c`

Pass length-aware NGINX spans to the core without assuming null termination. Map connection trust, scheme, host and route identity. Avoid retaining pool addresses beyond their lifetime.

**Acceptance** — Duplicate headers and an empty query match Rust fixtures. A cancelled request releases its context once.

## BW-037 · Apply verdicts safely

**Target** `next/nginx/src/verdict.c`

Map count and allow to continued phase processing, policy deny to 403, rate to 429 and unavailable protection to the configured error. Keep response content generic.

**Acceptance** — A downstream native ACL still runs after allow. A count observation leaves the origin response intact. No 2xx appears for engine failure.

## BW-038 · Expose safe variables

**Target** `next/nginx/src/variables.c`

Provide per-request decision, stable rule ID, transaction ID, policy version and duration variables with explicit unavailable values and bounded lengths.

**Acceptance** — Access logs for allowed, blocked and early-finalized requests contain safe metadata with no request bodies or credentials.

## BW-039 · Exercise native lifecycle

**Target** `next/tests/nginx/run.sh`

Extend the local nginx -t runner with ephemeral ports, a synthetic local upstream, worker replacement and cleanup on failure. Include native memory diagnostics in the debug build.

**Acceptance** — Two workers handle benign traffic during graceful reload without duplicate forwards, stale context or leaked test processes.

## BW-040 · Gate module alpha

**Target** `next/docs/releases/0.4.md`

Build and load from a clean cached toolchain. Publish the measured module compatibility table and list uninspected early returns, protocols and body limits.

**Acceptance** — The minimal example passes nginx -t, demonstrates count and deny and can be rolled back to the original NGINX configuration.
