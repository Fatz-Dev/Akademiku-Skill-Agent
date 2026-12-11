#!/usr/bin/env python3
"""Validate arithmetic consistency of PRISMA 2020 / Chigbu literature selection counts
and generate a clean Mermaid PRISMA flow block.
"""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path
from typing import Any


def validate_prisma(data: dict[str, Any]) -> dict[str, Any]:
    id_db = int(data.get("identified_db", 0))
    id_other = int(data.get("identified_other", 0))
    identified_total = int(data.get("identified_total", id_db + id_other))
    duplicates_removed = int(data.get("duplicates_removed", 0))
    screened = int(data.get("records_screened", identified_total - duplicates_removed))
    excluded_screening = int(data.get("records_excluded", 0))
    not_retrieved = int(data.get("reports_not_retrieved", 0))
    assessed = int(data.get("fulltext_assessed", screened - excluded_screening - not_retrieved))
    excluded_fulltext = int(data.get("fulltext_excluded", 0))
    included = int(data.get("included", assessed - excluded_fulltext))
    reasons: dict[str, int] = data.get("fulltext_exclusion_reasons") or {}

    errors: list[str] = []
    if id_db + id_other > 0 and "identified_total" in data and id_db + id_other != identified_total:
        errors.append(f"identified_db ({id_db}) + identified_other ({id_other}) != identified_total ({identified_total}).")
    if identified_total - duplicates_removed != screened:
        errors.append(
            f"identified_total ({identified_total}) - duplicates_removed ({duplicates_removed}) = "
            f"{identified_total - duplicates_removed}, but records_screened is {screened}."
        )
    expected_assessed = screened - excluded_screening - not_retrieved
    if expected_assessed != assessed:
        errors.append(
            f"records_screened ({screened}) - records_excluded ({excluded_screening}) - not_retrieved ({not_retrieved}) = "
            f"{expected_assessed}, but fulltext_assessed is {assessed}."
        )
    if assessed - excluded_fulltext != included:
        errors.append(
            f"fulltext_assessed ({assessed}) - fulltext_excluded ({excluded_fulltext}) = "
            f"{assessed - excluded_fulltext}, but included is {included}."
        )
    if reasons:
        reason_sum = sum(int(v) for v in reasons.values())
        if reason_sum != excluded_fulltext:
            errors.append(
                f"Sum of fulltext_exclusion_reasons ({reason_sum}) != fulltext_excluded ({excluded_fulltext})."
            )
    for name, val in [
        ("identified_total", identified_total),
        ("duplicates_removed", duplicates_removed),
        ("records_screened", screened),
        ("records_excluded", excluded_screening),
        ("fulltext_assessed", assessed),
        ("fulltext_excluded", excluded_fulltext),
        ("included", included),
    ]:
        if val < 0:
            errors.append(f"Count '{name}' cannot be negative ({val}).")

    reasons_str = "; ".join(f"{k}: n={v}" for k, v in reasons.items()) if reasons else f"n = {excluded_fulltext}"
    mermaid = "\n".join([
        "```mermaid",
        "flowchart TD",
        f'    A["Identification: Total records identified (n = {identified_total})"]',
        f'    B["Duplicates removed (n = {duplicates_removed})"]',
        f'    C["Screening: Title & abstract screened (n = {screened})"]',
        f'    D["Excluded at screening (n = {excluded_screening})"]',
        f'    E["Eligibility: Full-text articles assessed (n = {assessed})"]',
        f'    F["Excluded after full-text review ({reasons_str})"]',
        f'    G["Included: Studies in final synthesis (n = {included})"]',
        "    A --> B --> C",
        "    C --> D",
        "    C --> E",
        "    E --> F",
        "    E --> G",
        "```",
    ])

    return {
        "status": "PASS" if not errors else "FAIL",
        "counts": {
            "identified_total": identified_total,
            "duplicates_removed": duplicates_removed,
            "records_screened": screened,
            "records_excluded": excluded_screening,
            "reports_not_retrieved": not_retrieved,
            "fulltext_assessed": assessed,
            "fulltext_excluded": excluded_fulltext,
            "included": included,
        },
        "errors": errors,
        "mermaid": mermaid,
    }


def main() -> int:
    parser = argparse.ArgumentParser(description="Validate PRISMA literature selection flow arithmetic.")
    parser.add_argument("--json-file", type=Path, help="JSON file with PRISMA counts")
    parser.add_argument("--identified-total", type=int, default=0)
    parser.add_argument("--duplicates-removed", type=int, default=0)
    parser.add_argument("--screened", type=int, default=None)
    parser.add_argument("--excluded-screening", type=int, default=0)
    parser.add_argument("--not-retrieved", type=int, default=0)
    parser.add_argument("--fulltext-assessed", type=int, default=None)
    parser.add_argument("--excluded-fulltext", type=int, default=0)
    parser.add_argument("--included", type=int, default=None)
    parser.add_argument("--emit-json", action="store_true")
    args = parser.parse_args()

    if args.json_file:
        data = json.loads(args.json_file.read_text(encoding="utf-8"))
    else:
        data = {
            "identified_total": args.identified_total,
            "duplicates_removed": args.duplicates_removed,
            "records_excluded": args.excluded_screening,
            "reports_not_retrieved": args.not_retrieved,
            "fulltext_excluded": args.excluded_fulltext,
        }
        if args.screened is not None:
            data["records_screened"] = args.screened
        if args.fulltext_assessed is not None:
            data["fulltext_assessed"] = args.fulltext_assessed
        if args.included is not None:
            data["included"] = args.included

    res = validate_prisma(data)
    if args.emit_json:
        print(json.dumps(res, indent=2, ensure_ascii=False))
    else:
        print(f"## PRISMA Flow Validation — `{res['status']}`")
        for k, v in res["counts"].items():
            print(f"- **{k}:** {v}")
        if res["errors"]:
            print("\n### Arithmetic Mismatches")
            for err in res["errors"]:
                print(f"- [FAIL] {err}")
        else:
            print("\n### Generated PRISMA Flowchart\n" + res["mermaid"])

    return 1 if res["status"] == "FAIL" else 0


if __name__ == "__main__":
    sys.exit(main())
