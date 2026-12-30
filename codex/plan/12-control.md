# v0.12 · Self-hosted management and identity

Build a new Go administration API and PostgreSQL schema under next/. Keep every identity and policy inside the installation.

**Phase suite** (from repository root, once the phase has built its prerequisites)

```sh
cd next/services/control && go test -race ./... && sh ../../tests/control/run.sh
```

Follow [the execution contract](../RUN.md). Use targeted checks during implementation and the complete suite at the phase gate. Paths below are planned locations. Create missing targets and tests as needed.

## BW-111 · Define control contracts

**Target** `next/contracts/openapi.yaml`

Specify versioned tenants, sites, routes, drafts, immutable revisions, local principals and node inventory. Separate gateway destinations from NGINX policy bindings.

**Acceptance** — Schema examples validate for both modes. Unknown properties and mismatched site references fail with stable errors.

## BW-112 · Create durable scope

**Target** `next/services/control/migrations`

Design tenant-scoped composite keys, indexes, transactional change log and migration runner in a fresh database. Create a disposable PostgreSQL test harness.

**Acceptance** — A clean migration, upgrade and recovery exercise preserves counts and prevents foreign-tenant references.

## BW-113 · Provision local administrators

**Target** `next/services/control/internal/users`

Build local one-time bootstrap, reviewed password hashing, recovery codes and account disable. Prevent default credentials, invitation email dependencies and sensitive logging.

**Acceptance** — First-use setup is single use. Concurrent bootstrap attempts produce exactly one administrator.

## BW-114 · Secure local sessions

**Target** `next/services/control/internal/session`

Use opaque revocable sessions, secure same-site cookies, CSRF validation, idle and absolute expiry and local TOTP via maintained libraries. Store no admin credential in browser storage.

**Acceptance** — Logout, revocation, expired sessions and invalid CSRF proofs fail protected actions. A recovery flow rotates codes.

## BW-115 · Implement role checks

**Target** `next/services/control/internal/access`

Define owner, policy editor, approver, analyst, viewer and scoped node permissions. Authorize the resource against authenticated membership at each query and mutation.

**Acceptance** — A role-by-route matrix covers direct object access, exports, search and write operations across two tenants.

## BW-116 · Create draft APIs

**Target** `next/services/control/internal/drafts`

Use optimistic concurrency, idempotency keys, schema validation, local compiler diagnostics and redacted change diffs. Limit authoring quotas per tenant.

**Acceptance** — Two concurrent edits produce one clean conflict. Retried creates never duplicate a draft or expose another site.

## BW-117 · Publish immutable revisions

**Target** `next/services/control/internal/releases`

Implement review, approval, publish, supersede and rollback as audited transactions. Support optional separation of duties and safe recovery for a single local owner.

**Acceptance** — Rejected or stale drafts cannot become active. Rollback creates an auditable new activation of known-good content.

## BW-118 · Enroll local nodes

**Target** `next/services/control/internal/nodes`

Use expiring single-use enrollment codes, local CA-backed client identities, node scope, rotation and revocation for the optional agent connection. No public discovery.

**Acceptance** — A revoked node cannot fetch new bundles. An offline node retains only its permitted prior state.

## BW-119 · Audit administrative actions

**Target** `next/services/control/internal/audit`

Record actor, tenant, request ID, action, reviewed diff summary and outcome in an append-oriented history with restricted access and local export.

**Acceptance** — Successful and rejected publishes are distinguishable. No token, password, request or private key is stored.

## BW-120 · Gate control plane

**Target** `next/docs/releases/0.12.md`

Run the access matrix, concurrent edit suite and backup restore against disposable data. Verify the standalone installation still has no database dependency.

**Acceptance** — Cross-tenant reads and mutations all fail. Administration can recover after an interrupted publish.
