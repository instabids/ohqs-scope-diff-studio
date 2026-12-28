# OHQS 3-Bid Scope Diff & Permit Completeness Studio

[![Validate Studio](https://github.com/instabids/ohqs-scope-diff-studio/actions/workflows/ci.yml/badge.svg)](https://github.com/instabids/ohqs-scope-diff-studio/actions/workflows/ci.yml)
[![Deploy GitHub Pages](https://github.com/instabids/ohqs-scope-diff-studio/actions/workflows/pages.yml/badge.svg)](https://instabids.github.io/ohqs-scope-diff-studio/)

> **Live Studio:** [instabids.github.io/ohqs-scope-diff-studio](https://instabids.github.io/ohqs-scope-diff-studio/)

A zero-dependency, zero-cookie, 100% client-side **3-Bid Line-Item Scope Diff & Municipal Permit Completeness Studio** built on the **Open Home Quote Standard (OHQS) `v1.14.0`**.

Homeowners, contractors, HOA boards, and AI-assisted editors can compare **2 or 3 anonymous written bids (`Bid A`, `Bid B`, `Bid C`)** line by line against:

- **83 bilingual OHQS `v1.14.0` residential trade packs** (including **81 full 5-module trade packs** with structured `scope_items`, `site_measurements`, `exclusions`, `photos`, and `material_system_variants`).
- **77 published municipal `.gov` permit overlays across 45 U.S. states + Washington, D.C. (`63` cities)** with submittal checklists, technical rules, prohibited areas, official `.gov` source links, SHA-256 capture digests, and verbatim informational disclaimers.

## What It Does

1. **Trade & Municipal Overlay Picker:** Load any of the 83 OHQS `v1.14.0` trade packs and optionally pair it with a matching `.gov` city permit overlay (or use the nationwide trade baseline).
2. **Interactive 2- or 3-Bid Scope Diff Matrix (`Bid A / Bid B / Bid C`):** Mark each scope line item as `Included`, `Excluded`, `Missing`, or `Not Stated`, add custom pasted scope lines from written quotes, and flag scope gaps automatically where one bid includes work another omits or excludes.
3. **Required Module & Permit Completeness Audit:** Highlights missing required site measurements, open bidder exclusion questions (`ask_bidder`), and municipal permit submittal checklist items alongside official `.gov` references.
4. **Offline Exports:** Print / Save as PDF (`@media print`), download a clean Markdown diff report (`.md`), or export a structured JSON diff snapshot (`.json`) — all locally in the browser with zero server calls and zero persistent storage.

## Product Boundaries & Safety

- **Zero invented dollar prices:** Compares written scope coverage, required measurements, exclusions, and municipal permit submittals only — never generates or estimates dollar figures.
- **Pre-pick anonymity:** Uses neutral `Bid A`, `Bid B`, and `Bid C` columns with zero contractor ratings, zero vetting labels, and zero personal data stored in cookies, `localStorage`, or external servers.
- **DOM-safe & static:** Pure vanilla HTML/CSS/JS with zero `innerHTML`, zero external runtime scripts, and zero build step.

## Canonical References on `instabids.ai`

- **Contractor Bid-Sheet Builder:** [instabids.ai/us/scope-checklists/contractor-bid-sheet-builder](https://instabids.ai/us/scope-checklists/contractor-bid-sheet-builder)
- **Live shadcn/ui Component Registry:** [instabids.ai/us/r/registry.json](https://instabids.ai/us/r/registry.json)
- **Scope Checklists Coverage Matrix:** [instabids.ai/us/scope-checklists/coverage](https://instabids.ai/us/scope-checklists/coverage)
- **InstaBids Home:** [instabids.ai](https://instabids.ai)

> InstaBids is an AI-run marketplace for homeowners and property managers: describe a home job once, by chat or through your own AI assistant, add photos, and contractors bid in writing on the same scope, compared apples to apples, with no phone calls or home visits before you pick. Homeowners anywhere in the US can post a job; once you send it, InstaBids finds contractors to bid on it.

## Local Preview & Validation

```bash
python3 tests/validate_scope_diff.py
python3 -m http.server 8080 --directory site
```

## License

- Application code & validation tests: [MIT License](LICENSE) — © 2026 InstaBids Labs, Inc.
- Bundled OHQS `v1.14.0` public snapshots (`site/*.json`): [CC BY 4.0](DATA-LICENSE.md)
