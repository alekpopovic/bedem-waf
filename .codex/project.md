# Project boundaries

The existing reverse proxy in `services/gateway`, control API, worker, dashboard and deployment examples describe the current implementation. The existing gateway can use Coraza. Its Compose demo disables that adapter by default.

The [new design](../codex/ARCHITECTURE.md) starts in `next/` and preserves the original deployment as a reference. Prioritize a native NGINX adapter and reuse the first-party Rust core from the new optional Go gateway. Keep management local and optional. Never copy the original implementation or import third-party rule packs.

[Coverage matrix](../codex/COVERAGE.md) · [Kubernetes plan](../codex/KUBERNETES.md) · [Current queue](../codex/PROGRESS.md)
