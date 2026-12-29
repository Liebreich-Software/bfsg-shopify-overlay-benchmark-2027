# Methodology — Top-100 German D2C & Shopify BFSG / Overlay Benchmark 2027

## Scope & Collection
- **Sample:** 100 well-known German/DACH direct-to-consumer (D2C) online storefronts probed on **2026-12-29** (`01:49Z`–`01:54Z`).
- **Transport:** Read-only `GET` requests (`User-Agent: LiebreichBFSGGuard/0.1 (+https://liebreichsoftware.com/shopify-bfsg/)`), capped at **1.0 req/s**, zero form submissions, zero crawling behind authentication or checkout gates, zero tracking or invasive probing.
- **Evaluators:**
  - **Shopify Storefront Fingerprinting:** Deterministic HTML/header/theme inspection distinguishing `custom_os2`, `prestige`, `dawn`, `custom`, and non-Shopify origins with explicit confidence labels.
  - **Accessibility Baseline (`BarrierPulse`):** Automated WCAG 2.2 Level AA / EN 301 549 / German BFSG (§ 14 statement presence + DOM, ARIA, contrast, label, landmark, duplicate-ID, SVG/img alt checks) run against the **server-rendered HTML DOM** returned by each origin.
  - **Overlay Detection:** Deterministic 14-vendor signature check across script sources, hosts, and markup (`Eye-Able`, `EqualWeb`, `accessiBe`, etc.).
  - **Transport / Email Hygiene Context:** Passive DNS DMARC policy lookup (`none`, `quarantine`, `reject`, missing) and `Strict-Transport-Security` (HSTS) header check.

## Neutral Exclusion Policy (No Artificial Zeroes)
Domains that cannot be fairly evaluated via read-only SSR HTML are strictly excluded from all averages and grade counts (marked `—` in CSV/tables):

| Render Mode | Count (All 100) | Count (Shopify 46) | Reason |
|---|---:|---:|---|
| `SERVER_RENDERED` | `76` | `44` | Directly evaluable HTML DOM |
| `BLOCKED_SSRF_GUARD` | `11` | `0` | DNS resolution failure or insecure `http://` redirect rejected by strict HTTPS/SSRF guard |
| `CLIENT_RENDERED_LIMITED` | `6` | `2` | Client-side JS shell / Hydrogen (`gymshark.com`, `nui-cosmetics.com`) |
| `BOT_CHALLENGE` | `5` | `0` | WAF / anti-bot interstitial returned instead of storefront DOM |
| `UNREACHABLE` | `2` | `0` | TLS hostname mismatch or connection timeout |

## Limitations & Legal Transparency
1. **Source DOM vs. Post-JS Overlay DOM:** Accessibility overlays execute client-side JavaScript after page load. This benchmark explicitly measures the **delivered server-rendered HTML/Liquid source DOM**. Automated source-DOM defects persist independently of client-side overlay widgets — and remain exposed to assistive tools, crawlers, or environments where third-party scripts fail or are blocked.
2. **Not a Causal Claim on Overlays:** This dataset does not claim that overlays *cause* accessibility defects; it empirically shows that installing an overlay does not remediate underlying theme/Liquid source-DOM failures.
3. **Not a Complete Legal Assessment:** Automated checks cover deterministic, machine-testable WCAG 2.2 AA criteria only. They do **not** replace manual screen-reader/keyboard audits, do **not** assess potential micro-enterprise exemptions under § 3 Abs. 3 BFSG, and do **not** constitute legal advice.
4. **Re-Scan & Opt-Out:** Every domain's current posture can be re-measured live at [liebreichsoftware.com/verify/](https://liebreichsoftware.com/verify/) or removed upon request via `support@liebreichsoftware.com`.

## Cryptographic Integrity (`liebreich-attestation-v1`)
The JSON file `data/top-100-shopify-shops-bfsg-overlay-2027.json` carries an Ed25519 signature (`kid: lb-ed25519-50b16adf70182856`) verifiable offline against the bundled `jwks.json` or live against `https://liebreichsoftware.com/.well-known/jwks.json` using `verify_ed25519.py`.
