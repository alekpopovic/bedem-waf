# v0.2 · Native decision kernel

Implement a deterministic Rust library that has no network or filesystem work during evaluation.

Each link opens one complete Codex instruction. The steps run in order. See [execution](../RUN.md).

| ID | Assignment | Effort |
| --- | --- | --- |
| BW-034 | [Bootstrap the Rust core · define examples](../prompts/02-core/BW-034.md) | medium |
| BW-035 | [Bootstrap the Rust core · implement](../prompts/02-core/BW-035.md) | high |
| BW-036 | [Bootstrap the Rust core · verify integration](../prompts/02-core/BW-036.md) | high |
| BW-037 | [Borrow request data · define examples](../prompts/02-core/BW-037.md) | medium |
| BW-038 | [Borrow request data · implement](../prompts/02-core/BW-038.md) | high |
| BW-039 | [Borrow request data · verify integration](../prompts/02-core/BW-039.md) | high |
| BW-040 | [Resolve authority · define examples](../prompts/02-core/BW-040.md) | high |
| BW-041 | [Resolve authority · implement](../prompts/02-core/BW-041.md) | xhigh |
| BW-042 | [Resolve authority · verify integration](../prompts/02-core/BW-042.md) | xhigh |
| BW-043 | [Track client identity · define examples](../prompts/02-core/BW-043.md) | high |
| BW-044 | [Track client identity · implement](../prompts/02-core/BW-044.md) | xhigh |
| BW-045 | [Track client identity · verify integration](../prompts/02-core/BW-045.md) | xhigh |
| BW-046 | [Normalize without rewriting · define examples](../prompts/02-core/BW-046.md) | medium |
| BW-047 | [Normalize without rewriting · implement](../prompts/02-core/BW-047.md) | high |
| BW-048 | [Normalize without rewriting · verify integration](../prompts/02-core/BW-048.md) | high |
| BW-049 | [Implement the action lattice · define examples](../prompts/02-core/BW-049.md) | medium |
| BW-050 | [Implement the action lattice · implement](../prompts/02-core/BW-050.md) | high |
| BW-051 | [Implement the action lattice · verify integration](../prompts/02-core/BW-051.md) | high |
| BW-052 | [Enforce resource accounting · define examples](../prompts/02-core/BW-052.md) | medium |
| BW-053 | [Enforce resource accounting · implement](../prompts/02-core/BW-053.md) | high |
| BW-054 | [Enforce resource accounting · verify integration](../prompts/02-core/BW-054.md) | high |
| BW-055 | [Pin immutable generations · define examples](../prompts/02-core/BW-055.md) | medium |
| BW-056 | [Pin immutable generations · implement](../prompts/02-core/BW-056.md) | high |
| BW-057 | [Pin immutable generations · verify integration](../prompts/02-core/BW-057.md) | high |
| BW-058 | [Ship a conformance corpus · define examples](../prompts/02-core/BW-058.md) | medium |
| BW-059 | [Ship a conformance corpus · implement](../prompts/02-core/BW-059.md) | high |
| BW-060 | [Ship a conformance corpus · verify integration](../prompts/02-core/BW-060.md) | high |
| BW-061 | [Implement a fake clock shared by unit tests and the conformance runner](../prompts/02-core/BW-061.md) | high |
| BW-062 | [Measure allocations for empty, typical and configured maximum views](../prompts/02-core/BW-062.md) | high |
| BW-063 | [Expose stable machine-readable core error identifiers to adapters](../prompts/02-core/BW-063.md) | high |
| BW-064 | [Gate the kernel · evidence inventory](../prompts/02-core/BW-064.md) | medium |
| BW-065 | [Gate the kernel · recovery rehearsal](../prompts/02-core/BW-065.md) | high |
| BW-066 | [Gate the kernel · final decision](../prompts/02-core/BW-066.md) | xhigh |
