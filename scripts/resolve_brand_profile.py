#!/usr/bin/env python3
"""Resolve a company brand profile with governed defaults.

This small reference resolver keeps presentation configuration separate from
capability and analytical content configuration. It is intentionally
dependency-free so generation environments can reuse the same behavior.
"""

from __future__ import annotations

import argparse
import json
from pathlib import Path
from typing import Any


DEFAULTS: dict[str, Any] = {
    "status": "defaulted",
    "brand_profile_version": "DEFAULT-1.0.0",
    "colors": {"primary": "#16242C", "background": "#FFFFFF", "link": "#4C7491"},
    "fonts": {
        "display": ["Georgia"],
        "body": ["Arial"],
        "labels": ["Courier New"],
    },
    "logo": None,
    "raw_urls_visible": False,
    "fallback_disclosed": True,
    "rendering_limitations": [],
}


def resolve_brand_profile(
    company_id: str,
    capability_profile_version: str,
    report_standard_version: str,
    brand_profile: dict[str, Any] | None,
) -> dict[str, Any]:
    """Return generation inputs and manifest metadata without mutating inputs."""
    result = {
        "company_id": company_id,
        "capability_profile_version": capability_profile_version,
        "report_standard_version": report_standard_version,
        "brand_profile_id": None,
        "brand_profile_version": DEFAULTS["brand_profile_version"],
        "brand_status": "defaulted",
        "presentation": dict(DEFAULTS),
    }
    if not brand_profile or brand_profile.get("status") != "approved":
        return result

    result["brand_profile_id"] = brand_profile["brand_profile_id"]
    result["brand_profile_version"] = brand_profile["version"]
    result["brand_status"] = brand_profile["status"]
    result["presentation"] = {
        "status": brand_profile["status"],
        "brand_profile_version": brand_profile["version"],
        "colors": brand_profile.get("colors", DEFAULTS["colors"]),
        "typography": brand_profile.get("typography", DEFAULTS["fonts"]),
        "logo": None if not brand_profile.get("logos", {}).get("approved_variants") else "approved",
        "raw_urls_visible": False,
        "fallback_disclosed": True,
        "rendering_limitations": [
            "Approved fonts may use declared fallbacks when unavailable.",
            "Automatic page numbering depends on the document-generation environment.",
        ],
    }
    return result


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--profile", type=Path)
    parser.add_argument("--company-id", default="test-company-neutral")
    parser.add_argument("--capability-version", default="unknown")
    parser.add_argument("--standard-version", default="DWS-STD-001")
    parser.add_argument("--test", action="store_true")
    args = parser.parse_args()

    profile = json.loads(args.profile.read_text()) if args.profile else None
    resolved = resolve_brand_profile(
        args.company_id,
        args.capability_version,
        args.standard_version,
        profile,
    )

    if args.test:
        approved = {
            "brand_profile_id": "TEST-BRAND",
            "version": "1.0.0-test",
            "status": "approved",
            "colors": {"primary": {"blue": "#003366"}},
            "typography": {"display_primary": {"family": "Test Sans", "fallback": ["Arial"]}},
            "logos": {"approved_variants": []},
        }
        branded = resolve_brand_profile("test-company-blue", "cap-1", "DWS-STD-001", approved)
        neutral = resolve_brand_profile("test-company-neutral", "cap-1", "DWS-STD-001", None)
        assert branded["brand_profile_version"] == "1.0.0-test"
        assert branded["report_standard_version"] == neutral["report_standard_version"]
        assert branded["brand_status"] == "approved"
        assert neutral["brand_status"] == "defaulted"
        assert neutral["presentation"]["logo"] is None
        assert neutral["presentation"]["fallback_disclosed"] is True
        print("DWS-BRAND-001 PASS: approved, default, and alternate-company resolution")
        return

    print(json.dumps(resolved, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
