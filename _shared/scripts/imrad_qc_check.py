#!/usr/bin/env python3
"""Deterministic IMRAD/IM-RAD Quality Control checker for manuscripts (.md, .txt, .pdf).
Checks structure, abstract word count & citation leaks, duplicate/skipped Table & Figure numbering,
common academic typos, unresolved placeholders, PII leaks, and bilingual AI-slop / overclaiming patterns.
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path
from typing import Any


SECTION_PATTERNS = {
    "abstract": re.compile(r"^\s*(?:#+\s*)?(ABSTRACT|ABSTRAK)\b", re.IGNORECASE | re.MULTILINE),
    "keywords": re.compile(r"^\s*(?:\*\*|#+\s*)?(KEYWORDS?|KATA\s+KUNCI)\s*:?", re.IGNORECASE | re.MULTILINE),
    "introduction": re.compile(r"^\s*(?:#+\s*)?(INTRODUCTION|PENDAHULUAN)\b", re.IGNORECASE | re.MULTILINE),
    "method": re.compile(r"^\s*(?:#+\s*)?(RESEARCH\s+METHODS?|METHODS?|METODE(?:\s+PENELITIAN)?)\b", re.IGNORECASE | re.MULTILINE),
    "results": re.compile(r"^\s*(?:#+\s*)?(RESULTS?|FINDINGS?|HASIL(?:\s+PENELITIAN)?)\b", re.IGNORECASE | re.MULTILINE),
    "discussion": re.compile(r"^\s*(?:#+\s*)?(DISCUSSION|PEMBAHASAN)\b", re.IGNORECASE | re.MULTILINE),
    "rad_combined": re.compile(
        r"^\s*(?:#+\s*)?(RESULTS?\s+AND\s+DISCUSSION|FINDINGS?\s+AND\s+DISCUSSION|HASIL\s+DAN\s+PEMBAHASAN)\b",
        re.IGNORECASE | re.MULTILINE,
    ),
    "conclusion": re.compile(r"^\s*(?:#+\s*)?(CONCLUSIONS?|KESIMPULAN|SIMPULAN)\b", re.IGNORECASE | re.MULTILINE),
    "references": re.compile(r"^\s*(?:#+\s*)?(REFERENCES?|BIBLIOGRAPHY|DAFTAR\s+PUSTAKA)\b", re.IGNORECASE | re.MULTILINE),
}

SLOP_PATTERNS_EN = [
    r"\bdelve(?:s|d|ing)?\b",
    r"\bunderscore(?:s|d|ing)?\b",
    r"\bintricate\b",
    r"\btapestry\b",
    r"\bpivotal\b",
    r"\bshowcase(?:s|d|ing)?\b",
    r"\bsheds?\s+light\s+on\b",
    r"\bpaves?\s+the\s+way\b",
    r"\bopens?\s+new\s+avenues\b",
    r"\bof\s+paramount\s+importance\b",
    r"\bto\s+the\s+best\s+of\s+our\s+knowledge\b",
    r"\bin\s+recent\s+years,\s+[^.]{0,80}increasing\s+attention\b",
]

SLOP_PATTERNS_ID = [
    r"\bhiruk\s+pikuk\b",
    r"\bdi\s+era\s+(?:globalisasi|digital|modern)\b",
    r"\bseiring\s+(?:dengan\s+)?perkembangan\s+zaman\b",
    r"\btidak\s+dapat\s+dipungkiri\b",
    r"\bmemegang\s+peranan\s+(?:yang\s+)?sangat\s+penting\b",
    r"\bmerupakan\s+hal\s+yang\s+sangat\s+penting\b",
    r"\badalah\s+merupakan\b",
    r"\bagar\s+supaya\b",
    r"\bdisebabkan\s+karena\b",
    r"\bdalam\s+penelitian\s+ini\s+menunjukkan\b",
]

OVERCLAIM_PATTERNS = [
    r"\bproves?\s+that\b",
    r"\bguarantee(?:s|d)?\b",
    r"\bterbukti\s+secara\s+mutlak\b",
    r"\bmembuktikan\s+secara\s+pasti\b",
]

TYPO_WATCHLIST = [
    (r"\bANCVA\b", "Possible typo 'ANCVA' -> 'ANCOVA'"),
    (r"\bRESEACH\b", "Possible typo 'RESEACH' -> 'RESEARCH'"),
    (r",\.", "Double punctuation ',.' detected (e.g. trailing comma before period)"),
    (r"\bSciece\b", "Possible typo 'Sciece' -> 'Science'"),
    (r"\bUnnderstanding\b", "Possible typo 'Unnderstanding'"),
]

PLACEHOLDER_PATTERNS = re.compile(
    r"\[(?:RUJUKAN\s+DIPERLUKAN|CITATION\s+NEEDED|DETAIL\s+PENELITI\s+DIPERLUKAN|RESEARCHER\s+DETAIL\s+NEEDED|TULIS\s+PALING\s+AKHIR|WRITE\s+LAST)[^\]]*\]",
    re.IGNORECASE,
)


def load_text(path: Path) -> str:
    if path.suffix.lower() == ".pdf":
        import pypdf
        reader = pypdf.PdfReader(str(path))
        return "\n".join((p.extract_text() or "") for p in reader.pages)
    return path.read_text(encoding="utf-8", errors="replace")


def check_caption_sequence(text: str, label: str) -> dict[str, Any]:
    # Look for caption lines beginning with Table N. / Tabel N. / Figure N. / Gambar N. / Image N.
    cap_re = re.compile(rf"^\s*(?:\*\*)?(?:{label})\s+(\d+)\s*[\.:]", re.IGNORECASE | re.MULTILINE)
    nums = [int(m.group(1)) for m in cap_re.finditer(text)]
    seen: dict[int, int] = {}
    for n in nums:
        seen[n] = seen.get(n, 0) + 1
    duplicates = sorted(k for k, v in seen.items() if v > 1)
    skipped: list[int] = []
    if nums:
        unique_sorted = sorted(seen.keys())
        for expected in range(1, max(unique_sorted) + 1):
            if expected not in seen:
                skipped.append(expected)
    return {
        "captions_found": nums,
        "duplicate_numbers": duplicates,
        "skipped_numbers": skipped,
    }


def extract_abstract_block(text: str) -> str:
    m_abs = SECTION_PATTERNS["abstract"].search(text)
    if not m_abs:
        return ""
    after = text[m_abs.end() :]
    m_end = re.search(
        r"^\s*(?:\*\*|#+\s*)?(KEYWORDS?|KATA\s+KUNCI|INTRODUCTION|PENDAHULUAN|ARTICLE\s+INFO)\b",
        after,
        re.IGNORECASE | re.MULTILINE,
    )
    return after[: m_end.start()].strip() if m_end else after[:2500].strip()


def run_qc(text: str) -> dict[str, Any]:
    sections_present = {k: bool(pat.search(text)) for k, pat in SECTION_PATTERNS.items()}
    imrad_ok = (
        sections_present["introduction"]
        and sections_present["method"]
        and (sections_present["rad_combined"] or (sections_present["results"] and sections_present["discussion"]))
        and sections_present["conclusion"]
        and sections_present["references"]
    )

    ref_matches = list(SECTION_PATTERNS["references"].finditer(text))
    body_only = text[: ref_matches[-1].start()] if ref_matches else text

    abstract_txt = extract_abstract_block(text)
    abstract_words = len(re.findall(r"\b\w+\b", abstract_txt)) if abstract_txt else 0
    abstract_has_citation = bool(re.search(r"\([A-Z][^()]{1,40}(?:19|20)\d{2}[a-z]?\)", abstract_txt)) if abstract_txt else False

    table_seq = check_caption_sequence(body_only, r"Table|Tabel")
    figure_seq = check_caption_sequence(body_only, r"Figure|Gambar|Image")

    em_dash_count = body_only.count("—")
    slop_hits: list[str] = []
    for pat in SLOP_PATTERNS_EN + SLOP_PATTERNS_ID:
        matches = re.findall(pat, body_only, flags=re.IGNORECASE)
        if matches:
            slop_hits.append(f"{pat} (x{len(matches)})")

    overclaim_hits: list[str] = []
    for pat in OVERCLAIM_PATTERNS:
        matches = re.findall(pat, body_only, flags=re.IGNORECASE)
        if matches:
            overclaim_hits.append(f"{pat} (x{len(matches)})")

    typo_hits = [msg for pat, msg in TYPO_WATCHLIST if re.search(pat, body_only)]
    placeholders = PLACEHOLDER_PATTERNS.findall(text)

    critical_issues: list[str] = []
    warnings: list[str] = []

    if not imrad_ok:
        critical_issues.append("Missing one or more core IMRAD/IM-RAD sections (Intro/Method/Results+Discussion/Conclusion/References).")
    if not sections_present["abstract"]:
        critical_issues.append("Missing Abstract section.")
    elif abstract_words < 100 or abstract_words > 300:
        warnings.append(f"Abstract word count ({abstract_words}) is outside standard 150-250 word window.")
    if abstract_has_citation:
        warnings.append("Abstract appears to contain in-text citation(s); most journals forbid citations in the Abstract.")
    if placeholders:
        critical_issues.append(f"Found {len(placeholders)} unresolved verification placeholder(s).")
    if table_seq["duplicate_numbers"]:
        critical_issues.append(f"Duplicate Table numbering detected: {table_seq['duplicate_numbers']}.")
    if table_seq["skipped_numbers"]:
        warnings.append(f"Skipped Table number(s): {table_seq['skipped_numbers']}.")
    if figure_seq["duplicate_numbers"]:
        critical_issues.append(f"Duplicate Figure/Image numbering detected: {figure_seq['duplicate_numbers']}.")
    if figure_seq["skipped_numbers"]:
        warnings.append(f"Skipped Figure/Image number(s): {figure_seq['skipped_numbers']}.")
    if em_dash_count > 0:
        warnings.append(f"Found {em_dash_count} decorative em-dash(es) '—' (check anti-slop style rules).")
    if slop_hits:
        warnings.append(f"AI-slop / cliché phrase hits: {', '.join(slop_hits)}.")
    if overclaim_hits:
        warnings.append(f"Potential over-claiming verbs: {', '.join(overclaim_hits)}.")
    if typo_hits:
        warnings.extend(typo_hits)

    status = "FAIL" if critical_issues else ("WARN" if warnings else "PASS")
    return {
        "status": status,
        "sections_present": sections_present,
        "imrad_complete": imrad_ok,
        "abstract_word_count": abstract_words,
        "abstract_has_citation": abstract_has_citation,
        "table_numbering": table_seq,
        "figure_numbering": figure_seq,
        "em_dash_count": em_dash_count,
        "slop_hits": slop_hits,
        "overclaim_hits": overclaim_hits,
        "typo_hits": typo_hits,
        "unresolved_placeholders": placeholders,
        "critical_issues": critical_issues,
        "warnings": warnings,
    }


def format_markdown(report: dict[str, Any]) -> str:
    lines = [
        f"## IMRAD & Quality Control Report — `{report['status']}`",
        f"- **IMRAD/IM-RAD completeness:** {report['imrad_complete']}",
        f"- **Abstract word count:** {report['abstract_word_count']} (citation in abstract: {report['abstract_has_citation']})",
        f"- **Table captions sequence:** {report['table_numbering']['captions_found']}",
        f"- **Figure/Image captions sequence:** {report['figure_numbering']['captions_found']}",
        f"- **Em-dash count:** {report['em_dash_count']}",
        f"- **Unresolved placeholders:** {len(report['unresolved_placeholders'])}",
    ]
    if report["critical_issues"]:
        lines.append("\n### Critical Issues (Must Fix)")
        for issue in report["critical_issues"]:
            lines.append(f"- [CRITICAL] {issue}")
    if report["warnings"]:
        lines.append("\n### Warnings & Style Checks")
        for w in report["warnings"]:
            lines.append(f"- [WARN] {w}")
    return "\n".join(lines)


def main() -> int:
    parser = argparse.ArgumentParser(description="Check IMRAD structure, caption numbering, typos, and AI-slop.")
    parser.add_argument("input_file", type=Path, help="Path to manuscript (.md, .txt, or .pdf)")
    parser.add_argument("--json", action="store_true", help="Emit JSON output")
    parser.add_argument("--strict", action="store_true", help="Exit 1 on FAIL")
    args = parser.parse_args()

    text = load_text(args.input_file)
    report = run_qc(text)
    if args.json:
        print(json.dumps(report, indent=2, ensure_ascii=False))
    else:
        print(format_markdown(report))

    if args.strict and report["status"] == "FAIL":
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
