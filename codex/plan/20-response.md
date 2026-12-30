# v1.4 · Response and cache protection

Extend inspection to selected responses with explicit pre-commit limits and streaming guarantees.

Each link opens one complete Codex instruction. The steps run in order. See [execution](../RUN.md).

| ID | Assignment | Effort |
| --- | --- | --- |
| BW-634 | [Model response phases · define examples](../prompts/20-response/BW-634.md) | high |
| BW-635 | [Model response phases · implement](../prompts/20-response/BW-635.md) | xhigh |
| BW-636 | [Model response phases · verify integration](../prompts/20-response/BW-636.md) | xhigh |
| BW-637 | [Connect NGINX filters · define examples](../prompts/20-response/BW-637.md) | high |
| BW-638 | [Connect NGINX filters · implement](../prompts/20-response/BW-638.md) | xhigh |
| BW-639 | [Connect NGINX filters · verify integration](../prompts/20-response/BW-639.md) | xhigh |
| BW-640 | [Connect gateway responses · define examples](../prompts/20-response/BW-640.md) | high |
| BW-641 | [Connect gateway responses · implement](../prompts/20-response/BW-641.md) | xhigh |
| BW-642 | [Connect gateway responses · verify integration](../prompts/20-response/BW-642.md) | xhigh |
| BW-643 | [Detect sensitive categories · define examples](../prompts/20-response/BW-643.md) | high |
| BW-644 | [Detect sensitive categories · implement](../prompts/20-response/BW-644.md) | xhigh |
| BW-645 | [Detect sensitive categories · verify integration](../prompts/20-response/BW-645.md) | xhigh |
| BW-646 | [Enforce browser policy · define examples](../prompts/20-response/BW-646.md) | high |
| BW-647 | [Enforce browser policy · implement](../prompts/20-response/BW-647.md) | xhigh |
| BW-648 | [Enforce browser policy · verify integration](../prompts/20-response/BW-648.md) | xhigh |
| BW-649 | [Guard shared caches · define examples](../prompts/20-response/BW-649.md) | high |
| BW-650 | [Guard shared caches · implement](../prompts/20-response/BW-650.md) | xhigh |
| BW-651 | [Guard shared caches · verify integration](../prompts/20-response/BW-651.md) | xhigh |
| BW-652 | [Protect redirects and downloads · define examples](../prompts/20-response/BW-652.md) | high |
| BW-653 | [Protect redirects and downloads · implement](../prompts/20-response/BW-653.md) | xhigh |
| BW-654 | [Protect redirects and downloads · verify integration](../prompts/20-response/BW-654.md) | xhigh |
| BW-655 | [Support long-lived traffic · define examples](../prompts/20-response/BW-655.md) | high |
| BW-656 | [Support long-lived traffic · implement](../prompts/20-response/BW-656.md) | xhigh |
| BW-657 | [Support long-lived traffic · verify integration](../prompts/20-response/BW-657.md) | xhigh |
| BW-658 | [Control diagnostic exposure · define examples](../prompts/20-response/BW-658.md) | high |
| BW-659 | [Control diagnostic exposure · implement](../prompts/20-response/BW-659.md) | xhigh |
| BW-660 | [Control diagnostic exposure · verify integration](../prompts/20-response/BW-660.md) | xhigh |
| BW-661 | [Audit duplicate response header ownership between origin and edge](../prompts/20-response/BW-661.md) | xhigh |
| BW-662 | [Test cached private and public responses over two fictional sites](../prompts/20-response/BW-662.md) | xhigh |
| BW-663 | [Account separately for uninspected upgrade traffic](../prompts/20-response/BW-663.md) | xhigh |
| BW-664 | [Gate response integrity · evidence inventory](../prompts/20-response/BW-664.md) | high |
| BW-665 | [Gate response integrity · recovery rehearsal](../prompts/20-response/BW-665.md) | xhigh |
| BW-666 | [Gate response integrity · final decision](../prompts/20-response/BW-666.md) | xhigh |
