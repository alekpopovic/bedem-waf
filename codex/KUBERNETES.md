# Kubernetes installation plan

**Target state** — BW-467 through BW-500 introduce the chart. BW-701 through BW-733 qualify the optional fleet installation. The current Compose demo is independent of these future artifacts.

## Select one upstream for an existing route

| Profile | Data path | Operator requirements |
| --- | --- | --- |
| Native | Existing route, Bedem NGINX Service, protected application Service | Matched NGINX image with bundled module. NGINX owns proxying. |
| Gateway | Existing route, Bedem Go Service, protected application Service | No NGINX installation. Go owns proxying. |
| Direct | Private or operator-exposed Service for one adapter, protected application Service | No ingress controller required. Operator owns public reachability and TLS. |

For a three-node combined control-plane and worker cluster with Traefik, retain the existing edge and select a single pilot hostname. Point that route to the Bedem Service in its namespace. Choose gateway to minimize proxy software if NGINX is absent, or native when you need NGINX directives. Traefik consumes a standard Service. No plugin, external control API or change of DNS provider is required. No dependency on the retired community ingress-nginx controller.

## Proposed values contract

The schema and chart are future work. These illustrative values **cannot be installed yet**.

```yaml
mode: nginx
managed:
  enabled: false
replicaCount: 2
service:
  type: ClusterIP
  port: 8080
policy:
  existingConfigMap: bedem-pilot-r1
  mode: count
origin:
  service: app
  port: 8080
tls:
  termination: existing-edge
routing:
  create: false
networkPolicy:
  enabled: true
  enrollBackend: false
```

Require operator-supplied image digests and allowed peer selectors before enabling an exposed route. Mount certificates from a local Secret for TLS termination at Bedem. When the edge terminates TLS, document the plaintext boundary or use private re-encryption. Keep host and client-address provenance explicit. A ClusterIP by itself does not isolate an origin. Enroll the backend through a separate reviewed policy allowing the selected Bedem pods and approved probes only. Verify the CNI actually enforces policy, account for additive existing rules and test both allowed and denied paths.

## Lean first deployment

1. Record allocatable CPU, memory, disk, taints and failure domains. Reserve capacity for control-plane and storage processes. Prefer two spread replicas on separate nodes with conservative requests adjusted after local measurement. Do not install an analytics database by default.
2. Use private high ports, non-root workloads, no host networking, read-only roots and bounded writable volumes. Drop capabilities and disable automatic service account tokens. Keep the chart usable with preloaded images, private configuration and no cluster-wide permissions.
3. Define separate startup, readiness and liveness probes. Readiness depends on a usable policy. Liveness is independent of optional management and analytics. Allow graceful drain. Make disruption budgets compatible with replica count and actual scheduling capacity.
4. In an isolated test namespace verify one allow, one count, one intended deny, identity forwarding, unchanged body bytes and one origin hit per allowed request. Test absence of public egress, failure of direct origin access and restoration of the previous generation. Use a disposable cluster selected explicitly for tests.
5. Propose switching only the approved pilot route. Review sampled results before block mode. Record the prior Service, endpoints, route, image digests, configuration and isolation policy. Revert changes as a coordinated set. Preserve approved restrictions on the old route. Never expose a protected backend as a rollback shortcut.
6. Add management separately with private services, pre-provisioned credentials, backup and restore. Move to dedicated workers or additional replicas based on measured saturation. Never assume a specific VPS size can sustain an untested workload.

## Test obligations

Require offline chart lint, both mode renders, schema rejection, manifest conformance and real cluster evidence. Exercise certificate rotation, lost agent, worker restart, node drain, failed rollout and rollback. Distinguish chart validation from cluster testing. The chart must never connect to a live cluster during plan execution without explicit operator selection.

[Services](https://kubernetes.io/docs/concepts/services-networking/service/) · [Network policies](https://kubernetes.io/docs/concepts/services-networking/network-policies/) · [Pod security standards](https://kubernetes.io/docs/concepts/security/pod-security-standards/) · [Ingress NGINX retirement](https://kubernetes.io/blog/2025/11/11/ingress-nginx-retirement/)
