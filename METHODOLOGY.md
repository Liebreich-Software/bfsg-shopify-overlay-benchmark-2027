# Methodology — Anonymized D2C & Shopify SSR Accessibility Baseline 2027

## Scope, Collection & Anonymization (`2027.2.0-anonymized-legal-shield`)
- **Sample:** 100 DACH direct-to-consumer (D2C) online storefronts probed read-only on **2026-12-29** (`01:49Z`–`01:54Z`).
- **Transport:** Read-only `GET` requests (`User-Agent: LiebreichBFSGGuard/0.1 (+https://liebreichsoftware.com/shopify-bfsg/)`), capped at **1.0 req/s**, zero form submissions, zero crawling behind authentication or checkout gates.
- **Full Anonymization:** All public outputs (HTML, CSV, JSON, README) omit domain names, brand names, third-party CDN hostnames, and overlay vendor names. Rows are assigned synthetic IDs `SHOP-001`–`SHOP-100` sorted deterministically by `(not is_shopify, render_mode != 'SERVER_RENDERED', sha256(salt|domain))` to prevent alphabetical reconstruction.
- **Evaluators:**
  - **Platform / Theme Fingerprinting:** Deterministic HTML/header check grouping verified Shopify storefronts into generic theme families (`custom_os2`, `prestige`, `dawn`, `custom`).
  - **Initial SSR HTML Baseline (`BarrierPulse`):** Automated WCAG 2.2 AA structural checks executed strictly against the **initial server-rendered HTML (SSR)** returned by the origin.
  - **Script Signal Flag (`overlay_script_detected_ssr`):** Boolean indicator only (zero vendor names published) denoting whether a known client-side accessibility-toolbar script pattern appeared in initial SSR HTML.
  - **Transport / Email Hygiene Context:** Passive DNS DMARC policy lookup (`none`, `quarantine`, `reject`, missing) and `Strict-Transport-Security` (HSTS) header check.

## Neutral Exclusion Policy (No Artificial Zeroes)
Domains that could not be fairly evaluated via read-only initial SSR HTML are excluded from all averages, percentages, and hypothesis tests (marked `—` in CSV/tables):

| Render Mode | Count (All 100) | Count (Shopify 46) | Exclusion Category |
|---|---:|---:|---|
| `SERVER_RENDERED` | `76` | `44` | Directly evaluable initial SSR HTML |
| `BLOCKED_SSRF_GUARD` | `11` | `0` | `dns_or_https_redirect_guard` |
| `CLIENT_RENDERED_LIMITED` | `6` | `2` | `js_shell_or_hydrogen` |
| `BOT_CHALLENGE` | `5` | `0` | `waf_or_bot_challenge` |
| `UNREACHABLE` | `2` | `0` | `timeout_or_tls_error` |

## Exact Statistical Significance Test
Because the automated initial-SSR `0/100` baseline rate is very high (`54/76 = 71.05 %` across all SSR samples; `33/44 = 75.00 %` across Shopify SSR samples), observing `7/7` or `4/4` script-flagged storefronts at `0/100` is tested against the hypergeometric null hypothesis (random draw without replacement):
- All SSR D2C (`N=76, Z=54, k=7`): **`p = C(54, 7) / C(76, 7) = 0.0810` (`8.10 %`)** -> **NOT statistically significant at `α = 0.05`**.
- Shopify SSR (`N=44, Z=33, k=4`): **`p = C(33, 4) / C(44, 4) = 0.3014` (`30.14 %`)** -> **NOT statistically significant at `α = 0.05`**.

## Limitations & Legal Transparency
1. **Initial SSR HTML Only (No JS-Hydrated DOM):** Client-side JavaScript execution and post-hydration DOM mutations are not measured.
2. **No Causal or Vendor Claim:** This dataset does **not** claim overlays cause defects, fail to protect, or violate any law, and names no third-party vendors or individual shops.
3. **`§ 14 BFSG` Placement (`standalone_accessibility_link_ssr`):** This boolean checks solely whether a matching standalone accessibility link was detected in inspected initial SSR HTML. Under German law, `§ 14 BFSG` consumer accessibility information may also reside inside AGB, footer flows, or checkout pages. A `false` value is **not** a finding of non-compliance.
4. **Purely Technical Scope (`§ 2/3 RDG`):** Automated HTML checks do not replace manual screen-reader/keyboard audits, do not evaluate micro-enterprise exemptions (`§ 3 Abs. 3 BFSG`), provide no individualized legal texts, and constitute no legal advice.

## Cryptographic Integrity (`liebreich-attestation-v1`)
The anonymized JSON file `data/top-100-shopify-shops-bfsg-overlay-2027.json` is re-signed with Ed25519 (`kid: lb-ed25519-50b16adf70182856`), verifiable offline against the bundled `jwks.json` or live against `https://liebreichsoftware.com/.well-known/jwks.json` using `verify_ed25519.py`.
