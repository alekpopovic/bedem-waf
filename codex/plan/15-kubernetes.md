# v0.15 · Kubernetes and Helm

Protect selected Services with either adapter, including a lean three-node installation. No ingress controller or external API dependency.

**Phase suite** (from repository root, once the phase has built its prerequisites)

```sh
cd next && helm lint packaging/helm/bedem && sh tests/kubernetes/run.sh
```

Follow [the execution contract](../RUN.md). Use targeted checks during implementation and the complete suite at the phase gate. Paths below are planned locations. Create missing targets and tests as needed.

## BW-141 · Design chart values

**Target** `next/packaging/helm/bedem`

Create a Helm chart and JSON schema for mode nginx or gateway, standalone or managed, image digests, resources and local trust inputs. Install no remote subcharts.

**Acceptance** — Offline template tests reject two simultaneous enforcers, an invalid policy reference and a missing required image.

## BW-142 · Package the NGINX workload

**Target** `next/packaging/helm/bedem/templates/nginx`

Mount an immutable module image, private listener, read-only policy, temporary volumes and a ClusterIP Service. Send allowed requests directly to the configured application Service.

**Acceptance** — A disposable cluster resolves the in-cluster upstream and serves a benign request. A denied request is absent at the application.

## BW-143 · Package the gateway workload

**Target** `next/packaging/helm/bedem/templates/gateway`

Render a standalone Go gateway Deployment and Service using the same policy fixture. Use a destination from explicit configuration and keep control endpoints private.

**Acceptance** — Switch chart modes with a reversible route change. Origin counts prove that no request is checked by two Bedem hops.

## BW-144 · Support existing routing

**Target** `next/packaging/helm/examples/routes`

Explain directing an existing ingress such as Traefik to the protected Service, or using a direct Service. Offer optional standard Ingress and HTTPRoute manifests only when supported. No controller plugins.

**Acceptance** — Default templates require no CRDs. Unsupported route choices fail clearly. Host, TLS termination and trusted peers are explicit.

## BW-145 · Isolate network paths

**Target** `next/packaging/helm/bedem/templates/network`

Add least-privilege NetworkPolicy examples for edge, protected backend, DNS and optional internal management. Require a capable CNI for enforcement and explicit backend enrollment.

**Acceptance** — In an isolated namespace the approved route succeeds and a direct untrusted pod cannot contact the protected origin. Record if the CNI cannot enforce.

## BW-146 · Constrain pod privileges

**Target** `next/packaging/helm/bedem/templates/security`

Use non-root high ports, read-only root, dropped capabilities, RuntimeDefault seccomp, isolated writable mounts and no API token by default. Mount local TLS Secret references only.

**Acceptance** — Both workloads start under restricted pod policy. Rendered manifests and logs contain no key values or cluster-wide roles.

## BW-147 · Manage availability

**Target** `next/packaging/helm/bedem/templates/availability`

Add bounded startup, readiness, liveness, graceful drain, topology spread and a replica-aware disruption budget. Provide optional in-cluster autoscaling with explicit prerequisites.

**Acceptance** — A deliberate restart drains active requests. Single-replica values avoid an impossible voluntary eviction policy and stale policy changes affect readiness as documented.

## BW-148 · Tune a three-node deployment

**Target** `next/packaging/helm/examples/three-nodes`

Provide lean values for three combined control-plane and worker nodes. Begin with two spread edge replicas, no analytics database by default and measured request and limit guidance. Respect taints explicitly.

**Acceptance** — Render a low-footprint and an HA profile. Record allocatable resources and one-node maintenance headroom without assuming provider capacity.

## BW-149 · Test air-gapped upgrades

**Target** `next/tests/kubernetes/run.sh`

Add render checks and a separate explicit disposable-cluster suite for image preload, config generation changes, certificate rotation, versioned rollback and uninstall. Refuse unselected cluster contexts.

**Acceptance** — No remote pull is attempted in offline mode. A failed upgrade restores a working route and preserves operator-owned Secrets and data.

## BW-150 · Gate Kubernetes preview

**Target** `next/docs/releases/0.15.md`

Capture chart lint, schema, both deployment modes and actual isolated-cluster test results separately. Provide a troubleshooting guide and reversible migration from an existing route.

**Acceptance** — Rendered YAML alone cannot pass the cluster gate. Demonstrate protected origin isolation, denied egress and one clean cutback.
