#!/usr/bin/env python3
"""Verify 1-to-1 alignment between in-text APA citations and the References section,
detect duplicate bibliography entries, check DOI/URL presence, and flag unresolved citation placeholders.
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path
from typing import Any


REF_HEADINGS = re.compile(
    r"^\s*(?:#+\s*)?(REFERENCES?|BIBLIOGRAPHY|DAFTAR\s+PUSTAKA)\s*$",
    re.IGNORECASE | re.MULTILINE,
)

PLACEHOLDER_PATTERN = re.compile(
    r"\[(?:RUJUKAN\s+DIPERLUKAN|CITATION\s+NEEDED|DETAIL\s+PENELITI\s+DIPERLUKAN|RESEARCHER\s+DETAIL\s+NEEDED)[^\]]*\]",
    re.IGNORECASE,
)

DOI_OR_URL_PATTERN = re.compile(r"(?:https?://\S+|10\.\d{4,9}/[-._;()/:A-Za-z0-9]+)")

# Match parenthetical citations like (OECD, 2019c; Imron et al., 2025; Bararena & Ningrum, 2026)
PAREN_BLOCK = re.compile(r"\(([^()\n]{3,220}?\b(?:19|20)\d{2}[a-z]?\b[^()\n]{0,80})\)")
PAREN_ITEM = re.compile(
    r"([A-ZÀ-ÖØ-Ý][A-Za-zÀ-ÖØ-öø-ÿ'’\-]+(?:\s+(?:&|and|dan)\s+[A-ZÀ-ÖØ-Ý][A-Za-zÀ-ÖØ-öø-ÿ'’\-]+|\s+et\s+al\.)?)\s*,\s*((?:19|20)\d{2}[a-z]?)"
)

# Match narrative citations like "Imron et al. (2025)", "Bararena and Ningrum (2026)"
NARRATIVE_CITE = re.compile(
    r"\b([A-ZÀ-ÖØ-Ý][A-Za-zÀ-ÖØ-öø-ÿ'’\-]+(?:\s+(?:&|and|dan)\s+[A-ZÀ-ÖØ-Ý][A-Za-zÀ-ÖØ-öø-ÿ'’\-]+|\s+et\s+al\.)?)\s*\(((?:19|20)\d{2}[a-z]?)\)"
)

NON_AUTHOR_TOKENS = {
    "table", "figure", "fig", "slide", "page", "hal", "no", "vol", "volume",
    "issue", "pp", "january", "february", "march", "april", "may", "june",
    "july", "august", "september", "october", "november", "december",
    "januari", "februari", "maret", "mei", "juni", "juli", "agustus",
    "oktober", "desember", "received", "revised", "accepted", "published",
    "copyright", "issn", "doi", "sig", "n", "df",
}


def load_text(path: Path) -> str:
    if path.suffix.lower() == ".pdf":
        try:
            import pypdf
        except ImportError as exc:
            raise RuntimeError("pypdf is required to read PDF files directly.") from exc
        reader = pypdf.PdfReader(str(path))
        return "\n".join((page.extract_text() or "") for page in reader.pages)
    return path.read_text(encoding="utf-8", errors="replace")


def split_body_and_references(text: str) -> tuple[str, str]:
    matches = list(REF_HEADINGS.finditer(text))
    if not matches:
        return text, ""
    last_match = matches[-1]
    return text[: last_match.start()], text[last_match.end() :]


def normalize_surname(raw_author: str) -> str:
    token = raw_author.strip()
    token = re.split(r"\s+(?:et\s+al\.?|&|and|dan)(?:\s+|$)", token, maxsplit=1, flags=re.IGNORECASE)[0]
    token = re.split(r",", token.strip())[0].strip()
    return re.sub(r"[^a-z0-9]", "", token.lower())


def surname_variants(head_clean: str) -> list[str]:
    primary = head_clean.split(",")[0].strip()
    primary = re.split(r"\s+(?:&|and|dan)\s+", primary, maxsplit=1)[0].strip()
    full_norm = re.sub(r"[^a-z0-9]", "", primary.lower())
    parts = [re.sub(r"[^a-z0-9]", "", p.lower()) for p in primary.split() if len(re.sub(r"[^a-z0-9]", "", p.lower())) >= 2]
    variants = [full_norm] if full_norm else []
    for p in parts:
        if p not in variants:
            variants.append(p)
    return variants


def parse_references(ref_text: str) -> list[dict[str, Any]]:
    lines = [ln.rstrip() for ln in ref_text.splitlines()]
    # Filter out common journal PDF running headers/footers
    cleaned_lines: list[str] = []
    skip_next_author_header = False
    for ln in lines:
        s = ln.strip()
        if not s:
            cleaned_lines.append("")
            continue
        if re.match(r"^(Copyright\s*©|ISSN\s+\d+|Available online:|\d{1,3}$)", s, re.IGNORECASE):
            continue
        if re.match(r"^Jurnal\s+.*?\(\d+\),\s*\d{4}\s*-\s*\d+$", s, re.IGNORECASE) or re.match(
            r"^[A-Za-z\s]+,\s*Vol\.\s*\d+.*?pp\.", s, re.IGNORECASE
        ):
            skip_next_author_header = True
            continue
        if skip_next_author_header:
            skip_next_author_header = False
            # Author running header usually has comma-separated full names and no year/period initials
            if not re.search(r"\((?:19|20)\d{2}[a-z]?\)", s) and "," in s and not re.search(r",\s*[A-Z]\.", s):
                continue
        cleaned_lines.append(s)

    joined = "\n".join(cleaned_lines)
    # Insert boundary before APA-style entry beginnings:
    # e.g. "Author, A. ... (2023)." or "Organization. (2022)." or "[1] Author..."
    apa_start = re.compile(
        r"(?:^|\n)(?=(?:\[\d+\]\s*)?(?:[A-ZÀ-ÖØ-Ý][A-Za-zÀ-ÖØ-öø-ÿ'’\-\.]+(?:\s+[A-Za-zÀ-ÖØ-öø-ÿ'’\-\.]+){0,2},\s*(?:[A-Z]\.|et\s+al\.)|[A-ZÀ-ÖØ-Ý][A-Za-z0-9\-\.]{2,40}\.\s*\((?:19|20)\d{2}[a-z]?\)))"
    )
    raw_chunks = [c.strip() for c in apa_start.split(joined) if c.strip()]
    entries: list[str] = []
    for chunk in raw_chunks:
        # Collapse wrapped lines within one entry
        flat = re.sub(r"\s+", " ", chunk).strip()
        if entries and not re.search(r"\((?:19|20)\d{2}[a-z]?\)", flat):
            entries[-1] = entries[-1] + " " + flat
        else:
            entries.append(flat)

    parsed: list[dict[str, Any]] = []
    for idx, raw in enumerate(entries, start=1):
        year_m = re.search(r"\(((?:19|20)\d{2}[a-z]?)\)", raw)
        if not year_m:
            continue
        year = year_m.group(1)
        head = raw[: year_m.start()].strip()
        head_clean = re.sub(r"^\[\d+\]\s*", "", head)
        variants = surname_variants(head_clean)
        first_surname = variants[0] if variants else normalize_surname(head_clean)
        after_year = raw[year_m.end() :].strip(" .")
        title_snippet = re.sub(r"\s+", " ", after_year[:110]).lower()
        fingerprint = re.sub(r"[^a-z0-9]", "", (first_surname + year[:4] + after_year[:90]).lower())
        parsed.append(
            {
                "index": idx,
                "key": f"{first_surname}:{year}",
                "variants": [f"{v}:{year}" for v in variants],
                "base_variants": [f"{v}:{year[:4]}" for v in variants],
                "first_surname": first_surname,
                "year": year,
                "has_doi_or_url": bool(DOI_OR_URL_PATTERN.search(raw)),
                "fingerprint": fingerprint,
                "title_snippet": title_snippet,
                "raw": raw,
            }
        )
    return parsed


def extract_in_text_citations(body_text: str) -> list[dict[str, str]]:
    clean_body = re.sub(r"\s+", " ", body_text)
    found: list[dict[str, str]] = []
    seen_spans: set[tuple[str, str]] = set()

    for block_m in PAREN_BLOCK.finditer(clean_body):
        block = block_m.group(1)
        for item_m in PAREN_ITEM.finditer(block):
            auth, yr = item_m.group(1).strip(), item_m.group(2).strip()
            sname = normalize_surname(auth)
            if not sname or sname in NON_AUTHOR_TOKENS:
                continue
            key = f"{sname}:{yr}"
            if (key, auth) not in seen_spans:
                seen_spans.add((key, auth))
                found.append({"key": key, "author_raw": auth, "year": yr})

    for nar_m in NARRATIVE_CITE.finditer(clean_body):
        auth, yr = nar_m.group(1).strip(), nar_m.group(2).strip()
        sname = normalize_surname(auth)
        if not sname or sname in NON_AUTHOR_TOKENS:
            continue
        key = f"{sname}:{yr}"
        if (key, auth) not in seen_spans:
            seen_spans.add((key, auth))
            found.append({"key": key, "author_raw": auth, "year": yr})

    return found


def audit_citations(text: str) -> dict[str, Any]:
    body, ref_text = split_body_and_references(text)
    refs = parse_references(ref_text) if ref_text else []
    in_text = extract_in_text_citations(body)
    placeholders = PLACEHOLDER_PATTERN.findall(text)

    ref_keys = {vk for r in refs for vk in r["variants"]}
    ref_base_keys = {vk for r in refs for vk in r["base_variants"]}
    in_text_keys = {c["key"] for c in in_text}
    in_text_base_keys = {f"{normalize_surname(c['author_raw'])}:{c['year'][:4]}" for c in in_text}

    orphan_in_text = [
        c for c in in_text
        if c["key"] not in ref_keys and f"{normalize_surname(c['author_raw'])}:{c['year'][:4]}" not in ref_base_keys
    ]
    uncited_refs = [
        r for r in refs
        if not (set(r["variants"]) & in_text_keys) and not (set(r["base_variants"]) & in_text_base_keys)
    ]

    # Detect duplicate / near-duplicate reference entries
    fp_map: dict[str, list[dict[str, Any]]] = {}
    for r in refs:
        fp_map.setdefault(r["fingerprint"], []).append(r)
    duplicates = [group for group in fp_map.values() if len(group) > 1]

    missing_doi = [r for r in refs if not r["has_doi_or_url"]]

    has_blocking = bool(
        not ref_text or placeholders or orphan_in_text or duplicates
    )
    status = "PASS" if not has_blocking and not uncited_refs else ("FAIL" if has_blocking else "WARN")

    return {
        "status": status,
        "references_section_found": bool(ref_text),
        "in_text_unique_citations": len(in_text_keys),
        "bibliography_entries": len(refs),
        "unresolved_placeholders": placeholders,
        "orphan_in_text": orphan_in_text,
        "uncited_references": [
            {"key": r["key"], "raw": r["raw"][:160]} for r in uncited_refs
        ],
        "duplicate_references": [
            [{"key": item["key"], "raw": item["raw"][:160]} for item in grp]
            for grp in duplicates
        ],
        "entries_without_doi_or_url_count": len(missing_doi),
        "entries_without_doi_or_url": [
            {"key": r["key"], "raw": r["raw"][:140]} for r in missing_doi[:20]
        ],
    }


def format_markdown(report: dict[str, Any]) -> str:
    lines = [
        f"## Citation Verification Report — `{report['status']}`",
        f"- **References section detected:** {report['references_section_found']}",
        f"- **Unique in-text citation keys:** {report['in_text_unique_citations']}",
        f"- **Parsed bibliography entries:** {report['bibliography_entries']}",
        f"- **Unresolved placeholders (`[RUJUKAN DIPERLUKAN]`/`[CITATION NEEDED]`):** {len(report['unresolved_placeholders'])}",
        f"- **In-text citations missing from References:** {len(report['orphan_in_text'])}",
        f"- **Bibliography entries not cited in text:** {len(report['uncited_references'])}",
        f"- **Duplicate/near-duplicate bibliography entries:** {len(report['duplicate_references'])}",
        f"- **References lacking DOI/URL (verify manually or via scholarly API):** {report['entries_without_doi_or_url_count']}",
    ]
    if report["unresolved_placeholders"]:
        lines.append("\n### Unresolved Citation Placeholders")
        for p in report["unresolved_placeholders"][:20]:
            lines.append(f"- `{p}`")
    if report["orphan_in_text"]:
        lines.append("\n### In-Text Citations Not Found in References")
        for item in report["orphan_in_text"][:25]:
            lines.append(f"- `{item['author_raw']} ({item['year']})` -> key `{item['key']}`")
    if report["uncited_references"]:
        lines.append("\n### References Not Cited in Body Text")
        for item in report["uncited_references"][:25]:
            lines.append(f"- `{item['key']}`: {item['raw']}...")
    if report["duplicate_references"]:
        lines.append("\n### Duplicate Bibliography Entries Detected")
        for grp in report["duplicate_references"]:
            lines.append("- Duplicate group:")
            for item in grp:
                lines.append(f"  - `{item['key']}`: {item['raw']}...")
    return "\n".join(lines)


def main() -> int:
    parser = argparse.ArgumentParser(description="Audit 1-to-1 APA citations and bibliography integrity.")
    parser.add_argument("input_file", type=Path, help="Path to manuscript (.md, .txt, or .pdf)")
    parser.add_argument("--json", action="store_true", help="Emit JSON output instead of Markdown")
    parser.add_argument("--strict", action="store_true", help="Exit with code 1 if status is FAIL")
    args = parser.parse_args()

    text = load_text(args.input_file)
    report = audit_citations(text)
    if args.json:
        print(json.dumps(report, indent=2, ensure_ascii=False))
    else:
        print(format_markdown(report))

    if args.strict and report["status"] == "FAIL":
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
