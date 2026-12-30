# v0.4 · NGINX dynamic module

Connect the Rust kernel to a small native C adapter using a stable C ABI. Keep NGINX in charge of routing.

Each link opens one complete Codex instruction. The steps run in order. See [execution](../RUN.md).

| ID | Assignment | Effort |
| --- | --- | --- |
| BW-101 | [Define the native boundary · define examples](../prompts/04-nginx/BW-101.md) | high |
| BW-102 | [Define the native boundary · implement](../prompts/04-nginx/BW-102.md) | xhigh |
| BW-103 | [Define the native boundary · verify integration](../prompts/04-nginx/BW-103.md) | xhigh |
| BW-104 | [Build a matching module · define examples](../prompts/04-nginx/BW-104.md) | high |
| BW-105 | [Build a matching module · implement](../prompts/04-nginx/BW-105.md) | xhigh |
| BW-106 | [Build a matching module · verify integration](../prompts/04-nginx/BW-106.md) | xhigh |
| BW-107 | [Parse native directives · define examples](../prompts/04-nginx/BW-107.md) | high |
| BW-108 | [Parse native directives · implement](../prompts/04-nginx/BW-108.md) | xhigh |
| BW-109 | [Parse native directives · verify integration](../prompts/04-nginx/BW-109.md) | xhigh |
| BW-110 | [Bind worker lifecycle · define examples](../prompts/04-nginx/BW-110.md) | high |
| BW-111 | [Bind worker lifecycle · implement](../prompts/04-nginx/BW-111.md) | xhigh |
| BW-112 | [Bind worker lifecycle · verify integration](../prompts/04-nginx/BW-112.md) | xhigh |
| BW-113 | [Hook request processing · define examples](../prompts/04-nginx/BW-113.md) | high |
| BW-114 | [Hook request processing · implement](../prompts/04-nginx/BW-114.md) | xhigh |
| BW-115 | [Hook request processing · verify integration](../prompts/04-nginx/BW-115.md) | xhigh |
| BW-116 | [Translate HTTP metadata · define examples](../prompts/04-nginx/BW-116.md) | high |
| BW-117 | [Translate HTTP metadata · implement](../prompts/04-nginx/BW-117.md) | xhigh |
| BW-118 | [Translate HTTP metadata · verify integration](../prompts/04-nginx/BW-118.md) | xhigh |
| BW-119 | [Apply verdicts safely · define examples](../prompts/04-nginx/BW-119.md) | high |
| BW-120 | [Apply verdicts safely · implement](../prompts/04-nginx/BW-120.md) | xhigh |
| BW-121 | [Apply verdicts safely · verify integration](../prompts/04-nginx/BW-121.md) | xhigh |
| BW-122 | [Expose safe variables · define examples](../prompts/04-nginx/BW-122.md) | high |
| BW-123 | [Expose safe variables · implement](../prompts/04-nginx/BW-123.md) | xhigh |
| BW-124 | [Expose safe variables · verify integration](../prompts/04-nginx/BW-124.md) | xhigh |
| BW-125 | [Exercise native lifecycle · define examples](../prompts/04-nginx/BW-125.md) | high |
| BW-126 | [Exercise native lifecycle · implement](../prompts/04-nginx/BW-126.md) | xhigh |
| BW-127 | [Exercise native lifecycle · verify integration](../prompts/04-nginx/BW-127.md) | xhigh |
| BW-128 | [Add a build fingerprint inspector for module package selection](../prompts/04-nginx/BW-128.md) | xhigh |
| BW-129 | [Trace phase coverage for static content and internal redirects](../prompts/04-nginx/BW-129.md) | xhigh |
| BW-130 | [Prove graceful worker shutdown with pending inspections](../prompts/04-nginx/BW-130.md) | xhigh |
| BW-131 | [Gate module alpha · evidence inventory](../prompts/04-nginx/BW-131.md) | high |
| BW-132 | [Gate module alpha · recovery rehearsal](../prompts/04-nginx/BW-132.md) | xhigh |
| BW-133 | [Gate module alpha · final decision](../prompts/04-nginx/BW-133.md) | xhigh |
