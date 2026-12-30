# v1.0 · First stable distribution

Qualify the first supported offline release across Linux packages, containers and the chart. Produce local release candidates only.

**Phase suite** (from repository root, once the phase has built its prerequisites)

```sh
cd next && sh tests/release/qualify.sh
```

Follow [the execution contract](../RUN.md). Use targeted checks during implementation and the complete suite at the phase gate. Paths below are planned locations. Create missing targets and tests as needed.

## BW-151 · Freeze stable surfaces

**Target** `next/contracts/compatibility`

Version policy syntax, CLI exit codes, FFI, bundle manifest, node negotiation, event fields and REST schema independently. Specify additive changes and deprecation windows.

**Acceptance** — A previous fixture loads or receives an actionable migration diagnostic. An incompatible FFI library cannot be activated.

## BW-152 · Build reproducible native packages

**Target** `next/packaging/linux`

Create DEB and RPM builds with exact NGINX dependencies, architecture and libc metadata, atomic file ownership and opt-in enablement. Keep gateway and agent packages separable.

**Acceptance** — Clean install, nginx -t, upgrade and remove leave operator configuration intact on declared platforms.

## BW-153 · Verify AMD64 and ARM64

**Target** `next/build/architectures`

Build native libraries, modules, gateway and agent for both architectures with target-specific compiler settings. Store source digests and run native smoke tests for every supported combination.

**Acceptance** — A cross-build alone cannot earn runtime support. The wrong module never replaces a working module.

## BW-154 · Assemble container images

**Target** `next/packaging/images`

Produce non-root NGINX plus module and gateway images with explicit versions, read-only support, health probes and offline tar exports. Bundle no public certificate client.

**Acceptance** — Load images into a disconnected environment and validate both modes using mounted operator-provided certificates.

## BW-155 · Ship local operations units

**Target** `next/packaging/systemd`

Provide service users, restricted filesystem access, resource limits, local socket ownership, log rotation, restart behavior and safe uninstall for each optional service.

**Acceptance** — A fresh VM boots with enforcement and no management service. Agent failure does not take down the protected application.

## BW-156 · Migrate legacy configuration

**Target** `next/cli/migrate`

Implement a read-only importer from documented legacy exports into new draft policies and application mappings. Flag unsupported engine directives and semantics for review. Avoid importing old secrets.

**Acceptance** — A two-tenant sample produces isolated drafts, an explicit gap report and zero changes to the legacy database or production routes.

## BW-157 · Run stable performance tests

**Target** `next/tests/release/performance`

Benchmark bare NGINX, module observation, module block and gateway on identical local synthetic workloads. Track CPU, RSS, throughput, p95/p99, request size and cache state.

**Acceptance** — Report measured distributions and variance against predeclared budgets. Do not advertise a throughput figure without environment and confidence notes.

## BW-158 · Qualify supply and recovery

**Target** `next/tests/release/qualify.sh`

Create an offline release runner with license inventory, local SBOM, provenance, signature checks, restore exercise, rollback, upgrade compatibility and docs tests. Separate test keys from release credentials.

**Acceptance** — Missing mandatory evidence or out-of-date offline metadata gives an explicit incomplete result. No automatic publish step exists.

## BW-159 · Write operator journeys

**Target** `next/docs/operations`

Test installation from empty hosts, local rules, enablement in count, review, controlled block, incident handling, backup and removal. Include no-database and managed paths.

**Acceptance** — Two independent walkthroughs reach working protected hosts and revert cleanly. No documentation example contains live credentials.

## BW-160 · Gate v1.0 candidate

**Target** `next/docs/releases/1.0.md`

Collect architecture-specific evidence, migration report, compatibility table, accessibility, offline operation and known limitations. Prepare local candidate notes and a go/no-go decision.

**Acceptance** — All mandatory platform results are present. There is no tag, release publication, deletion of the original stack or live deployment.
