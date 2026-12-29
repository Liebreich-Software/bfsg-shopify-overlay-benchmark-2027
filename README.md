# Anonymized D2C & Shopify SSR Accessibility Baseline 2027

[![License: CC BY 4.0](https://img.shields.io/badge/Data-CC--BY--4.0-blue.svg)](LICENSE)
[![Ed25519 Attested](https://img.shields.io/badge/Signature-Ed25519%20Verified-emerald.svg)](verify_ed25519.py)

Anonymized, reproducible, **Ed25519-signed CC-BY-4.0 dataset** (`edition 2027.2.0-anonymized-legal-shield`) containing automated **initial server-rendered HTML (SSR)** WCAG 2.2 AA / HTML structural baseline checks and passive DMARC/HSTS counts for **100 DACH D2C sample URLs** (original measurement **2026-12-29**; published strictly as anonymized IDs `SHOP-001`–`SHOP-100` in deterministic SHA-256 order).

- **No shop domains, brand names, third-party CDN hosts, or overlay vendor names are published.**
- **Interactive Study (German):** <https://liebreichsoftware.com/studien/top-100-shopify-shops-bfsg-overlay-2027/>
- **Free Technical Liquid-Diff Tool:** <https://liebreichsoftware.com/shopify-bfsg/>

---

## Key Aggregate Findings (`2026-12-29`, Initial SSR HTML Only)

| Metric | Value | Cohort |
|---|---:|---|
| Sample URLs probed read-only | **100** | `GET`, max `1.0 req/s` (anonymized `SHOP-001`..`SHOP-100`) |
| Evaluable in initial SSR HTML (all D2C) | **76 / 100** | `24` neutrally excluded (`11` DNS/HTTPS guard, `6` JS-shell/Hydrogen, `5` bot challenge, `2` timeout/TLS) |
| Initial SSR baseline score `0 / 100` (all D2C) | **54 / 76 (`71.05 %`)** | Mean `7.3 / 100` · `74` Grade F, `2` Grade D · `2,169` critical, `991` high findings |
| Verified Shopify storefronts | **46 / 100** | `44` SSR-evaluable + `2` JS-shell/Hydrogen neutral |
| Initial SSR baseline score `0 / 100` (Shopify SSR) | **33 / 44 (`75.00 %`)** | Mean `6.8 / 100` · `43` Grade F, `1` Grade D · `1,532` critical, `764` high findings |
| Standalone accessibility link matched in initial SSR HTML (Shopify SSR) | **24 / 44** | `20 / 44` no standalone link matched in inspected initial SSR HTML *(see `§ 14 BFSG` note below)* |
| HSTS / DMARC (Shopify SSR, `N=44`) | `44 / 44` HSTS | DMARC: `13` `reject`, `7` `quarantine`, `21` `none`, `3` missing |

---

## Overlay Script Signal — Statistical Significance Check (`NOT Significant`)

| Subset (Initial SSR HTML Only) | Evaluable (`N`) | Baseline `0/100` (`Z`) | Script Signal Detected | Exact Hypergeometric `p`-Value | Result (`α = 0.05`) |
|---|---:|---:|---:|---:|---|
| All SSR D2C samples | `76` | `54` (`71.05 %`) | `7` (`7/7` scored `0/100`) | `C(54,7) / C(76,7) = 0.0810` | **NOT statistically significant** |
| Verified Shopify SSR only | `44` | `33` (`75.00 %`) | `4` (`4/4` scored `0/100`) | `C(33,4) / C(44,4) = 0.3014` | **NOT statistically significant** |

> **Critical methodological & legal disclosures:**
> 1. **Zero causal claim & zero vendor attribution:** With a baseline `0/100` rate of `71.05 %` (all SSR) and `75.00 %` (Shopify SSR), observing `7/7` (`p = 0.0810`) or `4/4` (`p = 0.3014`) is **not statistically significant** at `α = 0.05`. This is a purely observational signal in initial SSR HTML only — it does **not** prove causality, effectiveness, or defects of any overlay tool or vendor.
> 2. **Initial SSR HTML only (no JS-hydrated DOM):** Client-side JavaScript execution and post-hydration DOM mutations are **not** inspected.
> 3. **`§ 14 BFSG` placement caveat:** `standalone_accessibility_link_ssr` indicates solely whether a matching standalone accessibility link was detected in the inspected initial SSR HTML. Under German law, `§ 14 BFSG` consumer accessibility information may also reside inside AGB, footer flows, or checkout pages. A `false` value is **not** a finding of a `§ 14 BFSG` violation.
> 4. **Purely technical diagnostics (`§ 2/3 RDG`):** No manual screen-reader or keyboard audits, no assessment of micro-enterprise exemptions (`§ 3 Abs. 3 BFSG`), no individualized legal texts, and no legal advice.

---

## Most Frequent Automated HTML / WCAG Rule Hits (Shopify SSR, `N=44`)

| Rule ID | Affected Shopify SSR Samples | Affected All D2C SSR Samples (`N=76`) |
|---|---:|---:|
| `control-missing-accessible-name` | `39 / 44` | `65 / 76` |
| `duplicate-id` | `24 / 44` | `31 / 76` |
| `svg-icon-no-accessible-name` | `11 / 44` | `18 / 76` |
| `aria-hidden-focusable` | `10 / 44` | `13 / 76` |
| `img-missing-alt` | `9 / 44` | `18 / 76` |
| `low-color-contrast` | `8 / 44` | `11 / 76` |
| `form-control-missing-label` | `7 / 44` | `11 / 76` |
| `ambiguous-link-text` | `5 / 44` | `9 / 76` |

### Shopify Theme Families (`46` Verified Samples)
`custom_os2`: **33** · `prestige`: **6** · `custom`: **4** · `dawn`: **3**

---

## Files & Offline Ed25519 Verification

- [`data/top-100-shopify-shops-bfsg-overlay-2027.csv`](data/top-100-shopify-shops-bfsg-overlay-2027.csv) — Anonymized CC-BY-4.0 dataset (`100` rows, `SHOP-001`–`SHOP-100`)
- [`data/top-100-shopify-shops-bfsg-overlay-2027.json`](data/top-100-shopify-shops-bfsg-overlay-2027.json) — Re-signed canonical Ed25519 JSON (`kid: lb-ed25519-50b16adf70182856`)
- [`jwks.json`](jwks.json) — Pinned RFC 8037 OKP/Ed25519 public key (mirrors [`/.well-known/jwks.json`](https://liebreichsoftware.com/.well-known/jwks.json))
- [`verify_ed25519.py`](verify_ed25519.py) — Standalone offline signature verifier + tamper rejection self-test
- [`METHODOLOGY.md`](METHODOLOGY.md) — Scope, anonymization, statistical testing & legal limitations

```bash
pip install cryptography
python3 verify_ed25519.py --self-test
# Or verify against the live JWKS endpoint:
python3 verify_ed25519.py --jwks-url https://liebreichsoftware.com/.well-known/jwks.json
```

## License & Citation
Data licensed under **[CC-BY-4.0](LICENSE)** (`verify_ed25519.py` under MIT). Please cite **Liebreich Software** with a link to <https://liebreichsoftware.com/studien/top-100-shopify-shops-bfsg-overlay-2027/>. See [`CITATION.cff`](CITATION.cff).
