# BedemWAF identity

![BedemWAF identity system](brand-board.jpg)

The battlements form a B. The space below the crossbar suggests a gate. The name comes from the Serbian word for a defensive wall. Write **BedemWAF** as one word. The short form **Bedem** works in prose after the first mention.

## GitHub assets

| Placement | Asset | Use |
| --- | --- | --- |
| Repository header | [readme.jpg](github/readme.jpg) | 1600 × 520. Use the full frame. |
| Social preview | [social-preview.jpg](github/social-preview.jpg) | 1280 × 640. Upload to repository settings when desired. |
| Project avatar | [avatar.png](github/avatar.png) · [vector](github/avatar.svg) | 512 × 512, safe for circular crops. Keep personal account avatars separate. |
| Release announcement | [release.svg](design/release.svg) | Edit the version only for an actual release. Export as JPEG or PNG. |
| Documentation | [light surface](logo/wordmark-light.svg) · [dark surface](logo/wordmark-dark.svg) | Outlined SVG or corresponding transparent PNG at 1260 × 252. |
| Small UI | [favicon.svg](icons/favicon.svg) · [favicon.ico](icons/favicon.ico) | PNG sizes 16, 32, 48, 180, 192 and 512. |
| Print | [black](logo/wordmark-black.svg) · [white](logo/wordmark-white.svg) | One ink. Use the matching mark for small spaces. |

Allow at least one quarter of the symbol width as clear space. Use the wordmark above 144 px and the isolated symbol below that. Keep proportions, preserve the counter shapes and avoid shadows on the symbol. Use Pine for text on white and Jade for emphasis on Night. Amber marks review states. Pair color with a label or icon.

Editable sources in `design/` reference the local generated artwork `bastion.jpg`. Keep these files together. Install Space Grotesk Regular and Bold and DejaVu Sans Mono locally to edit type, or use the outlined files under `logo/` without installing fonts. The illustration is original generated artwork for this project. No upstream provider logos or fonts are bundled. Use [tokens.css](design/tokens.css) and [tokens.json](design/tokens.json) for local themes.

## Repository copy

**Short description** — Self-hosted web application firewall with a Go gateway and a native NGINX module in development.

**Suggested topics** — bedemwaf, waf, nginx, reverse-proxy, application-security, self-hosted, golang. Add rust, nginx-module, kubernetes and helm as those artifacts become available.

**Announcement** — BedemWAF is developing a local policy engine for NGINX and a standalone gateway. The roadmap tracks offline operation, API protection, bot controls and a self-hosted Community console. The current Go gateway remains available while the new implementation takes shape.

**Release notes template** — Start with the version and compatibility matrix, then list changes to enforcement, new defaults, known limits, migration commands, rollback steps, test evidence and checksums. Label unverified builds clearly. Do not claim certification, guaranteed blocking or protection against network saturation.

**Alt text** — BedemWAF, a self-hosted web application firewall. A green glass wall glows inside a dark stone fortress.
