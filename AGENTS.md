# BedemWAF Codex Agent Guide

This file gives Codex agents project-specific context for working in this
repository.

## Project and active development path

BedemWAF is a defensive self-hosted web application firewall. The existing Go gateway, API, worker, dashboard and Compose deployment remain a working reference. Develop the new product under `next/` from scratch. Do not change the running stack as a side effect of executing roadmap tasks.

For a request to continue the BedemWAF Codex plan, read [the execution contract](codex/RUN.md) and [architecture](codex/ARCHITECTURE.md). From the repository root run `python3 codex/bedem.py check` and `python3 codex/bedem.py next`. The 800 full prompts live in codex/prompts/. Each phase file is an index. Read the current prompt in full. Only an outside operator launches the run subcommand. Never invoke a nested Codex process from a prompt. Respect the current ID, resume active work and record real checks and recovery steps. Work on one prompt unless the user requested a batch. Commit `codex/history.json` and `codex/PROGRESS.md` with the completed task. Include the BW ID in the subject. Never infer completion from a roadmap or advance state for unrelated work.

Build a Rust core with original rules, a primary C NGINX module and an optional new Go proxy sharing that core. One request takes one enforcement path. Standalone operation requires no control services. All managed functionality is self-hosted and part of Community Edition. No Coraza, third-party rule imports, public feeds, cloud services, remote CAPTCHA, public telemetry or external runtime integrations in the new implementation. Use maintained libraries for standard primitives and TLS.

## Safety Rules

- BedemWAF is defensive software only.
- Do not add exploit tooling, offensive scanning, payload generation, or attack
  replay features.
- Do not log request bodies by default.
- Do not commit real secrets.
- Prefer count mode before block mode.
- Redact sensitive values in audit logs and examples.
- Keep origin lock-down guidance intact when editing deployment docs.

## Common Commands

Run all current service tests:

```bash
./scripts/test.sh
```

Run gateway tests directly:

```bash
cd services/gateway
GOCACHE=/tmp/bedemwaf-go-cache GOPATH=/tmp/bedemwaf-go GOMODCACHE=/tmp/bedemwaf-go/pkg/mod go test ./...
```

Validate local Compose configuration:

```bash
cd deployments
docker compose config --quiet
```

Build the docs site:

```bash
python3 scripts/build-docs-site.py
```

More command recipes live in [`.codex/commands.md`](.codex/commands.md).

## Completion Workflow

After every user prompt that changes files, Codex must prepare the work for the
remote repository:

1. Run relevant validation.
   - If any docs source changed, including `docs/*.md`, `README.md`, or docs
     site templates/scripts, rebuild the GitHub Pages/Jekyll-style `_site`
     output with `python3 scripts/build-docs-site.py` before committing.
2. Review `git status --short`.
3. Stage the completed change with `git add`.
4. Commit with a concise message.
5. Push the commit to the configured remote.

Exceptions:

- Do not commit or push if validation fails and the failure is not explicitly
  accepted by the user.
- Do not commit or push if the user explicitly asks not to.
- Do not commit secrets, generated caches, local `.env` files, or unrelated
  user changes.
- If push fails because credentials or network access are unavailable, report
  the exact failure and leave the commit local.

## Coding Conventions

- Keep services isolated.
- Use idiomatic Go and small internal packages.
- Add focused unit tests for policy, decision, request handling, validation, and
  migration-sensitive logic.
- Prefer structured logs.
- Avoid new dependencies unless they clearly reduce risk or complexity.
- Keep docs implementation-oriented and specific to BedemWAF.

## Go Notes

- Use `gofmt` on changed Go files.
- The sandbox may not allow writes to the default Go cache. Use `/tmp` cache
  locations in commands when needed:

```bash
GOCACHE=/tmp/bedemwaf-go-cache GOPATH=/tmp/bedemwaf-go GOMODCACHE=/tmp/bedemwaf-go/pkg/mod
```

## Continuation

[The ordered plan](codex/README.md) supersedes historical MVP task lists. The instructions here still apply to ordinary maintenance outside the queue. Keep original gateway behavior available for migration. Never claim support for an unverified platform or publish releases from the development queue.

For plan changes run `python3 codex/tools/test_bedem.py` and `python3 codex/bedem.py check`. For changes to the board or package, also build the docs site.

## Review Checklist

Before finishing changes:

- Run relevant tests.
- Confirm no real secrets were added.
- Confirm request bodies are not logged.
- Confirm docs and README links still point to real files.
- Note any command that could not be run and why.
