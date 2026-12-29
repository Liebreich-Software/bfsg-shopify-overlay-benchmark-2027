# German D2C & Shopify BFSG / WCAG 2.2 AA & Overlay Benchmark 2027

[![License: CC BY 4.0](https://img.shields.io/badge/Data-CC--BY--4.0-blue.svg)](LICENSE)
[![Ed25519 Attested](https://img.shields.io/badge/Signature-Ed25519%20Verified-emerald.svg)](verify_ed25519.py)
[![WCAG 2.2 AA · Liebreich](https://liebreichsoftware.com/api/v1/badge.svg?domain=liebreichsoftware.com&kind=bfsg)](https://liebreichsoftware.com/verify/?domain=liebreichsoftware.com)

Open, reproducible, **Ed25519-signed empirical dataset** measuring **100 German/DACH top D2C online shops** (measured **2026-12-29**) against automated **WCAG 2.2 AA / EN 301 549 / German BFSG (EAA)** checks, **Shopify theme fingerprinting**, **14-vendor accessibility overlay detection**, and **DMARC/HSTS hygiene**.

- **Interactive Study (German):** <https://liebreichsoftware.com/studien/top-100-shopify-shops-bfsg-overlay-2027/>
- **Free Liquid-Diff Preview Tool:** <https://liebreichsoftware.com/shopify-bfsg/>
- **Live Re-Scan & Signature Verifier:** <https://liebreichsoftware.com/verify/>
- **Companion Dataset (190 DAX/MDAX/Banks/Shops):** [`Liebreich-Software/german-corporate-compliance-benchmarks`](https://github.com/Liebreich-Software/german-corporate-compliance-benchmarks)

---

## Key Verified Findings (`2026-12-29`)

| Metric | Verified Value | Cohort |
|---|---:|---|
| D2C storefronts probed | **100** | Read-only GET, max `1.0 req/s` |
| Verified Shopify storefronts | **46 / 100** | `44` SSR-evaluable + `2` Hydrogen/JS-shell neutral |
| Evaluable Shopify shops rated **D or F** | **44 / 44 (`100 %`)** | `43` Grade **F**, `1` Grade **D** (`gitti.de`, `50/100`) |
| Evaluable Shopify shops scoring **`0 / 100`** | **33 / 44 (`75.0 %`)** | Mean **`6.8 / 100`** · Median **`0.0 / 100`** |
| Total critical / high findings (Shopify) | **`1,532` critical · `764` high** | Avg `34.8` critical + `17.4` high per shop |
| **Shopify shops WITH detected overlay** | **4 / 4 = `0.0 / 100 (F)`** | `Eye-Able` (`3`), `EqualWeb` (`1`) |
| Shopify shops WITHOUT detected overlay | `40` → **`7.5 / 100` avg** | `29 / 40` score `0 / 100` |
| **All D2C shops WITH detected overlay** | **7 / 7 = `0.0 / 100 (F)`** | `4` Shopify + `3` non-Shopify (`Eye-Able`: `4`, `EqualWeb`: `2`, `accessiBe`: `1`) |
| Missing `§ 14 BFSG` statement link (Shopify) | **20 / 44 (`45.5 %`)** | `24 / 44` present |
| Weak or missing DMARC (Shopify) | **24 / 44 (`54.5 %`)** | `21` `p=none`, `3` missing (`13` `p=reject`, `7` `p=quarantine`) |

> **Important methodological note:** Static SSR auditing measures the HTML/Liquid source DOM delivered by the origin *before* client-side JavaScript overlay widgets mutate the rendered page. It does **not** claim overlays *cause* defects; it empirically demonstrates that **7/7 evaluated D2C stores running accessibility overlays (`4/4` verified Shopify) still ship `0.0/100 (F)` source-DOM accessibility baselines**. See [`METHODOLOGY.md`](METHODOLOGY.md) for full scope, neutral exclusions, and legal limitations.

---

## All 7 D2C Storefronts With Detected Accessibility Overlays

| Domain | Brand | Verified Shopify | Detected Overlay Vendor | BFSG Score (SSR Auto) | Grade | Crit / High / Med | `§ 14` Link |
|---|---|---|---|---:|---:|---:|---|
| `ankerkraut.de` | Ankerkraut | Yes (`prestige`) | **Eye-Able** | **0** | F | 48 / 9 / 28 | Yes |
| `esn.com` | ESN | Yes (`custom_os2`) | **Eye-Able** | **0** | F | 8 / 9 / 13 | Yes |
| `klosterkitchen.de` | Kloster Kitchen | Yes (`custom_os2`) | **EqualWeb** | **0** | F | 18 / 9 / 23 | Yes |
| `morenutrition.de` | More Nutrition | Yes (`dawn`) | **Eye-Able** | **0** | F | 58 / 98 / 77 | No |
| `babor.com` | BABOR | No | **accessiBe** | **0** | F | 4 / 6 / 1 | No |
| `deuter.com` | deuter | No | **Eye-Able** | **0** | F | 38 / 35 / 34 | No |
| `vaude.com` | VAUDE | No | **EqualWeb** | **0** | F | 18 / 5 / 5 | No |

Across all `76` server-rendered D2C storefronts in the full 100-domain sample (`44` Shopify + `32` non-Shopify), `74` score **F**, `2` score **D**, `54` score **`0 / 100`**, and the overall average is **`7.3 / 100`**.

---

## Most Frequent Automated WCAG 2.2 AA / BFSG Failures (44 Shopify Storefronts)

| Rule ID | Affected Shopify Shops |
|---|---:|
| `control-missing-accessible-name` | **39 / 44** |
| `duplicate-id` | **24 / 44** |
| `svg-icon-no-accessible-name` | **11 / 44** |
| `aria-hidden-focusable` | **10 / 44** |
| `img-missing-alt` | **9 / 44** |
| `low-color-contrast` | **8 / 44** |
| `form-control-missing-label` | **7 / 44** |
| `ambiguous-link-text` | **5 / 44** |

### Shopify Theme Distribution (`46` Verified Storefronts)
`custom_os2`: **33** · `prestige`: **6** · `custom`: **4** · `dawn`: **3**

---

## Files & Offline Ed25519 Verification

- [`data/top-100-shopify-shops-bfsg-overlay-2027.csv`](data/top-100-shopify-shops-bfsg-overlay-2027.csv) — Flat CC-BY-4.0 dataset (`100` rows)
- [`data/top-100-shopify-shops-bfsg-overlay-2027.json`](data/top-100-shopify-shops-bfsg-overlay-2027.json) — Canonical Ed25519-signed JSON (`kid: lb-ed25519-50b16adf70182856`)
- [`jwks.json`](jwks.json) — Pinned RFC 8037 OKP/Ed25519 public key (mirrors [`/.well-known/jwks.json`](https://liebreichsoftware.com/.well-known/jwks.json))
- [`verify_ed25519.py`](verify_ed25519.py) — Standalone offline signature verifier + tamper rejection self-test
- [`METHODOLOGY.md`](METHODOLOGY.md) — Exact collection, neutral exclusion & limitation spec

```bash
pip install cryptography
python3 verify_ed25519.py --self-test
# Or verify against the live JWKS endpoint:
python3 verify_ed25519.py --jwks-url https://liebreichsoftware.com/.well-known/jwks.json
```

---

## Free Tools to Reproduce or Fix Your Own Storefront
- **Zero-Login Liquid-Diff Preview:** <https://liebreichsoftware.com/shopify-bfsg/>
- **Live BFSG / WCAG 2.2 AA Checker:** <https://liebreichsoftware.com/tools/de/bfsg-check/>
- **Agency Batch Check (Multi-Domain):** <https://liebreichsoftware.com/tools/de/agentur-batch-check/>
- **CI/CD Gate (GitHub Action):** [`Liebreich-Software/eu-compliance-action`](https://github.com/Liebreich-Software/eu-compliance-action)
- **IDE Plugin (JetBrains, 100% Local):** [`Liebreich-Software/bfsg-jetbrains-lite`](https://github.com/Liebreich-Software/bfsg-jetbrains-lite)

## License & Citation
Data licensed under **[CC-BY-4.0](LICENSE)** (`verify_ed25519.py` under MIT). Please cite **Liebreich Software** with a link to <https://liebreichsoftware.com/studien/top-100-shopify-shops-bfsg-overlay-2027/>. See [`CITATION.cff`](CITATION.cff).
