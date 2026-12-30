![BedemWAF](brand/github/readme.jpg)

# BedemWAF · Road to v2.0

**240 ordered implementation prompts · 24 phases · 2 stable candidate gates.** This is a development kit. The module, new gateway and control plane are planned deliverables. Existing services remain runnable during the rewrite.

[Progress](PROGRESS.md) · [Execution](RUN.md) · [Architecture](ARCHITECTURE.md) · [Security coverage](COVERAGE.md) · [Kubernetes](KUBERNETES.md) · [Brand kit](brand/README.md)

## Pokretanje u Codex-u

Otvori koren repozitorijuma i pošalji ovu poruku. Ista poruka služi i za nastavak.

> Pročitaj AGENTS.md i codex/RUN.md. Pokreni python3 codex/bedem.py next. Izvrši samo trenutni BW prompt po ugovoru iz RUN.md. Prvo proveri postojeći rad i zabeleži početak ili nastavak. Implementiraj, testiraj, ažuriraj istoriju, proveri napredak i isprati Git proceduru iz AGENTS.md. Ako postoji stvarna prepreka, zabeleži razlog i tačan korak za nastavak. Na kraju napiši šta je provereno, SHA commita i sledeći ID.

U novom klonu prvo preuzmi aktuelnu granu. Za jedan red zadataka koristi jedan aktivan radni direktorijum. Verzije u tabeli su razvojni ciljevi. Početni status je 0/240. Za prikaz table bez mreže pokreni sledeće komande iz korena.

```sh
python3 codex/bedem.py check
python3 codex/bedem.py next
python3 codex/bedem.py board
python3 codex/bedem.py export
```

Open `codex/dist/Board.html` locally. The ZIP under `codex/dist/` includes the full prompts, a board snapshot, tracker, history, brand sources, tests and checksums. Use the tracker in the repository for continued work. Keep exports out of Git. A downloaded archive is a snapshot and has no Git remote.

## Release map

| Target | Phase and tasks | Sequence |
| --- | --- | --- |
| v0.1 | [Start clean](plan/01-foundation.md) | BW-001 – BW-010 |
| v0.2 | [Native decision kernel](plan/02-core.md) | BW-011 – BW-020 |
| v0.3 | [Policy language and compiler](plan/03-policy.md) | BW-021 – BW-030 |
| v0.4 | [NGINX dynamic module](plan/04-nginx.md) | BW-031 – BW-040 |
| v0.5 | [Bounded body inspection](plan/05-body.md) | BW-041 – BW-050 |
| v0.6 | [Bedem first-party rules](plan/06-detection.md) | BW-051 – BW-060 |
| v0.7 | [Independent Go gateway](plan/07-gateway.md) | BW-061 – BW-070 |
| v0.8 | [NGINX security profiles](plan/08-edge.md) | BW-071 – BW-080 |
| v0.9 | [Traffic control and local reputation](plan/09-limits.md) | BW-081 – BW-090 |
| v0.10 | [First-party bot controls](plan/10-bots.md) | BW-091 – BW-100 |
| v0.11 | [Local agent and safe activation](plan/11-agent.md) | BW-101 – BW-110 |
| v0.12 | [Self-hosted management and identity](plan/12-control.md) | BW-111 – BW-120 |
| v0.13 | [Events and rollout intelligence](plan/13-events.md) | BW-121 – BW-130 |
| v0.14 | [Community console](plan/14-console.md) | BW-131 – BW-140 |
| v0.15 | [Kubernetes and Helm](plan/15-kubernetes.md) | BW-141 – BW-150 |
| v1.0 | [First stable distribution](plan/16-stable.md) | BW-151 – BW-160 |
| v1.1 | [API discovery and positive security](plan/17-api.md) | BW-161 – BW-170 |
| v1.2 | [Account and business abuse](plan/18-abuse.md) | BW-171 – BW-180 |
| v1.3 | [Application and upload profiles](plan/19-profiles.md) | BW-181 – BW-190 |
| v1.4 | [Response and cache protection](plan/20-response.md) | BW-191 – BW-200 |
| v1.5 | [Adaptive protection and rule operations](plan/21-adaptive.md) | BW-201 – BW-210 |
| v1.6 | [Fleet resilience and operations](plan/22-fleet.md) | BW-211 – BW-220 |
| v1.7 | [NGINX extended coverage](plan/23-extended.md) | BW-221 – BW-230 |
| v2.0 | [Second stable distribution](plan/24-release.md) | BW-231 – BW-240 |
