# v1.1 · API discovery and positive security

Protect application contracts with local schemas, bounded structural checks and low-cardinality discovery.

**Phase suite** (from repository root, once the phase has built its prerequisites)

```sh
cd next && cargo test --offline --locked --workspace && sh tests/parity/run.sh && sh tests/api/run.sh
```

Follow [the execution contract](../RUN.md). Use targeted checks during implementation and the complete suite at the phase gate. Paths below are planned locations. Create missing targets and tests as needed.

## BW-161 · Inventory API operations

**Target** `next/core/src/api/inventory.rs`

Aggregate route templates, methods, response classes and media types locally. Suppress raw path identifiers and bound discovery per site. Add a synthetic API suite.

**Acceptance** — High-cardinality sample paths collapse to stable templates. Undeclared routes appear for review without automatic blocking.

## BW-162 · Compile OpenAPI locally

**Target** `next/core/src/api/openapi.rs`

Support a documented OpenAPI subset with local references, recursion limits, schema version reporting and stable operation IDs. Reject network references.

**Acceptance** — A small inventory compiles offline. Unsupported schema keywords produce explicit coverage gaps with source locations.

## BW-163 · Validate request shape

**Target** `next/core/src/api/validate.rs`

Validate path, query, headers and structured bodies against operation-specific bounds, enums, required fields and additional-property policy. Keep unknown and invalid distinct.

**Acceptance** — A valid operation reaches the origin. A missing required field identifies the schema location without logging its value.

## BW-164 · Control JSON cost

**Target** `next/core/src/api/json.rs`

Enforce per-operation array length, depth, object width, numeric representation, string length and duplicate policies using the shared body representation.

**Acceptance** — A declared bulk endpoint can allow more items than a public lookup. Decoder budgets remain global upper bounds.

## BW-165 · Analyze GraphQL locally

**Target** `next/core/src/api/graphql.rs`

Use a bounded parser and schema-aware cost model for depth, aliases, fields, list multipliers, fragments, batching and introspection policy. Do not execute queries.

**Acceptance** — Synthetic permitted operations pass. Over-budget and cyclic structures are classified deterministically with bounded CPU.

## BW-166 · Support persisted operations

**Target** `next/core/src/api/registry.rs`

Load an owner-managed local operation registry with ID, revision and allowed routes. Add count-first unknown operation handling and atomic refresh.

**Acceptance** — Changing the registry does not cross tenant boundaries. An invalid update leaves the previous registry active.

## BW-167 · Apply gRPC policy

**Target** `next/core/src/api/grpc.rs`

Constrain service, method, content type, metadata size and message size for supported unary calls. Document streaming and compression limits and native error translation.

**Acceptance** — An approved unary fixture completes with expected trailers. Unsupported streams are visibly limited and never labeled fully inspected.

## BW-168 · Verify local identity claims

**Target** `next/core/src/api/identity.rs`

Use maintained libraries for optional local key-based JWT and scoped API key checks. Restrict configured algorithms, issuer, audience, expiry and authorized operation. Disable URL-based discovery.

**Acceptance** — Expired or wrong-audience test credentials cannot authorize. Raw tokens never appear in an event, exception or counter.

## BW-169 · Expose schema drift

**Target** `next/web/console/src/api`

Add inventory, owner assignment, sensitive-field hints, unknown operation review, schema diff, staged enforcement and export with role checks.

**Acceptance** — An analyst can explain a new endpoint and request review without seeing parameter values or editing production policy.

## BW-170 · Gate API coverage

**Target** `next/docs/releases/1.1.md`

Run route discovery, schema, GraphQL and supported gRPC fixtures across adapters. List protocol and parser limitations by deployment.

**Acceptance** — Every declared operation has a tested allow case, a policy violation and a measurable unsupported-state outcome.
