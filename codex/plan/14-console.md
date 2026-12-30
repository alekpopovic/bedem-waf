# v0.14 · Community console

Build an original local TypeScript console using Next.js and the supplied identity. Include all administration features in Community Edition.

**Phase suite** (from repository root, once the phase has built its prerequisites)

```sh
cd next/web/console && npm run typecheck && npm run lint && npm test && npm run build
```

Follow [the execution contract](../RUN.md). Use targeted checks during implementation and the complete suite at the phase gate. Paths below are planned locations. Create missing targets and tests as needed.

## BW-131 · Initialize the private console

**Target** `next/web/console`

Create a fresh locked project with local assets, strict types, accessible navigation and the repo brand tokens. Disable telemetry, external scripts and remote font requests. Define test commands.

**Acceptance** — A clean offline build and browser smoke test use no external domains. Empty and unavailable states remain legible.

## BW-132 · Connect local sessions

**Target** `next/web/console/src/auth`

Implement bootstrap, login, local second factor, recovery, session expiry and route guards through the private same-origin API. Keep secrets server-side.

**Acceptance** — A revoked session returns to login without retaining privileged data in history or persistent browser storage.

## BW-133 · Create fleet overview

**Target** `next/web/console/src/fleet`

Show application health, adapter, generation, rollout cohort, last contact, blocked requests and coverage by time window. Clearly identify stale or partial data.

**Acceptance** — A disconnected node is never shown as healthy. Switching tenants clears cached records and open detail panels.

## BW-134 · Design rule editing

**Target** `next/web/console/src/policy`

Build a guided rule composer, structured policy editor, field selectors, diagnostics, ordering preview and draft comparison. Share compiler validation through control endpoints.

**Acceptance** — Editing a policy in either view preserves supported fields. A rejected draft displays the failing path and leaves the active version unchanged.

## BW-135 · Explain one decision

**Target** `next/web/console/src/events`

Build a keyboard-accessible event explorer with time filters, bounded cursors and a reason timeline. Show proposed versus applied status, rule owner, generation and missing evidence.

**Acceptance** — An analyst can distinguish a count event from an actual block without inspecting raw requests.

## BW-136 · Review safe deployments

**Target** `next/web/console/src/rollout`

Show simulation coverage, diff, approvals, canary cohorts, rollout history, version conflicts and rollback controls. Require confirmation for a block transition.

**Acceptance** — Incomplete coverage is visible before approval. A read-only user cannot trigger publication via direct API calls.

## BW-137 · Manage access and lists

**Target** `next/web/console/src/settings`

Add site bindings, local user roles, key rotation status, CIDR list editing, temporary bans and exception expiry. Surface restricted actions only to permitted roles.

**Acceptance** — Expired exceptions disappear from active totals. A user can revoke a node and verify the resulting state.

## BW-138 · Build real-time local views

**Target** `next/web/console/src/live`

Use bounded same-origin event updates with cursor recovery, polling fallback, reduced motion and accessible status text. Include local alert acknowledgement and mute expiry.

**Acceptance** — Reconnect after a gap reconciles counts without duplicated rows. An expired login ends the stream.

## BW-139 · Provide export and diagnostics

**Target** `next/web/console/src/reports`

Create filtered local JSON and spreadsheet-safe CSV exports plus a printable report covering action trends, retention, incidents and coverage. Require server-side access checks.

**Acceptance** — Exported totals reconcile to the selected range. Formula-like values are inert and another tenant’s data cannot enter the file.

## BW-140 · Gate Community usability

**Target** `next/docs/releases/0.14.md`

Exercise local owner and analyst journeys at desktop and mobile widths with keyboard-only navigation and a disconnected browser network except the local host.

**Acceptance** — A new operator can enroll, simulate, publish in count, investigate and roll back. No hosted service or license key gates a feature.
