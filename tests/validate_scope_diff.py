#!/usr/bin/env python3
"""Validate OHQS 3-Bid Scope Diff & Permit Completeness Studio."""

from __future__ import annotations

import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SITE = ROOT / "site"

EXCLUDED_STATES = {"UT", "NJ", "CT", "RI", "ID"}
EXCLUDED_PACKS = {
    "appliance.repair",
    "countertop.installation",
    "handyman.repair",
    "pest_control.maintenance",
    "water_damage_restoration.repair",
}
REQUIRED_LINKS = [
    "https://instabids.ai/us/scope-checklists/contractor-bid-sheet-builder",
    "https://instabids.ai/us/r/registry.json",
    "https://instabids.ai/us/scope-checklists/coverage",
    "https://instabids.ai",
]


def main() -> None:
    forms = json.loads((SITE / "forms.json").read_text(encoding="utf-8"))
    packs_doc = json.loads((SITE / "five-module-packs.v1.json").read_text(encoding="utf-8"))
    overlays_doc = json.loads((SITE / "city-overlays.v1.json").read_text(encoding="utf-8"))

    packs = packs_doc["packs"]
    overlays = overlays_doc["overlays"]

    assert len(forms) == 50, f"Expected 50 forms, got {len(forms)}"
    assert len(packs) == 48, f"Expected 48 5-module packs, got {len(packs)}"
    assert len(overlays) == 57, f"Expected 57 overlays, got {len(overlays)}"

    form_ids = {f["pack_id"] for f in forms}
    pack_ids = {p["pack_id"] for p in packs}
    assert pack_ids.issubset(form_ids), "Every 5-module pack must match a form pack_id"
    assert not (form_ids & EXCLUDED_PACKS), f"Excluded staged pack found: {form_ids & EXCLUDED_PACKS}"

    states = {o["state"] for o in overlays}
    cities = {(o["city"], o["state"]) for o in overlays}
    assert len(states) == 36, f"Expected 36 jurisdictions (35 states + DC), got {len(states)}"
    assert len(cities) == 43, f"Expected 43 unique cities, got {len(cities)}"
    assert not (states & EXCLUDED_STATES), f"Excluded state leaked: {states & EXCLUDED_STATES}"

    for o in overlays:
        assert o.get("public_disclaimer"), f"Missing public_disclaimer in {o['overlay_id']}"
        assert o.get("source_urls"), f"Missing source_urls in {o['overlay_id']}"

    html = (SITE / "index.html").read_text(encoding="utf-8")
    readme = (ROOT / "README.md").read_text(encoding="utf-8")

    # Zero innerHTML, zero browser storage, zero remote fetch
    assert "innerHTML" not in html, "Forbidden innerHTML found in site/index.html"
    assert "outerHTML" not in html, "Forbidden outerHTML found in site/index.html"
    for forbidden_api in ("localStorage", "sessionStorage", "document.cookie", "indexedDB"):
        assert forbidden_api not in html, f"Forbidden storage API {forbidden_api} in site/index.html"

    fetch_targets = re.findall(r'fetch\(\s*["\']([^"\']+)["\']', html)
    assert fetch_targets == [
        "./forms.json",
        "./five-module-packs.v1.json",
        "./city-overlays.v1.json",
    ], f"Unexpected fetch targets: {fetch_targets}"

    # Zero invented prices, zero forbidden wording in authored HTML/README
    for label, text in (("site/index.html", html), ("README.md", readme)):
        assert not re.search(r"\$\d", text), f"Unexpected dollar figure in {label}"
        for banned in (
            r"\bpilot\b",
            r"\bbacked by\b",
            r"\bvetted\b",
            r"\bverified\b",
            r"\blicensed\b",
            r"\bcheapest\b",
            r"\blowest\b",
            r"\bguaranteed\b",
        ):
            assert not re.search(banned, text, flags=re.I), f"Banned pattern {banned} in {label}"
        assert "instabids.ai/r/" not in text, f"Unprefixed /r/ URL found in {label}"

    for url in REQUIRED_LINKS:
        assert url in html, f"Missing required canonical link {url} in site/index.html"

    # Every <a> to instabids.ai must carry rel="nofollow noopener noreferrer"
    for tag in re.findall(r"<a\b[^>]*>", html, flags=re.I | re.S):
        if "instabids.ai" in tag:
            assert 'rel="nofollow noopener noreferrer"' in tag, f"Missing rel on instabids.ai link: {tag}"

    print(
        f"SCOPE_DIFF_STUDIO_OK forms={len(forms)} packs={len(packs)} "
        f"overlays={len(overlays)} jurisdictions={len(states)} cities={len(cities)}"
    )


if __name__ == "__main__":
    main()
