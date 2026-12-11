# Literature Retrieval, Provenance, and Citation Verification Rules

This document integrates the citation and bibliographic rigor principles of Slide 21 (*Citation & Referencing Techniques*) with the API resilience and reference auditing rules from `paper-lookup`, `citation-checker`, `literature-search-openalex`, `literature-search-arxiv`, `literature-search-europepmc`, `literature-search-biorxiv`, `paper-finder`, and `paper-processing`.

---

## 1. Golden Rules Against Reference Hallucination

1. **Generating in-text citations or reference list entries from parametric model memory is strictly prohibited.**
2. Every citation appearing in a manuscript must originate exclusively from:
   - PDF, RIS, BibTeX, CSV files, or reference lists **supplied directly by the user**, OR
   - Bibliographic records **actively retrieved and verified** during the current session via verified scholarly search tools (confirming exact DOI, verbatim title, authors, publication year, and journal/venue).
3. **Whenever a claim requires a reference that has not yet been verified:** Insert an explicit standardized placeholder:
   - Standard format: `[CITATION NEEDED: <specific claim requiring primary source>]`
4. **Prioritize Primary Sources:** Avoid secondary citations (*"Author A, as cited in Author B"*) unless the original primary work is genuinely inaccessible and explicitly disclosed as a secondary citation.
5. **Mandatory 1-to-1 Bijective Match:** Every in-text citation in the body prose must exist in `References`, and every entry listed in `References` must be cited in the body prose — with zero duplicate entries (such as identical `2023a`/`2023b` records).

---

## 2. Search Provenance & Scholarly API Pitfalls (*Silent Failures*)

Whenever conducting literature retrieval for Stage 03 or Stage 08, the agent must record complete search provenance (*database queried, exact Boolean search string, publication year range, access date, initial hit count, and counts remaining after deduplication and screening*).

When invoking online scholarly tools, scripts, or APIs (OpenAlex, Crossref, arXiv, Europe PMC, bioRxiv/medRxiv, PubMed, Semantic Scholar, CORE):
- **Guard Against *HTTP 200 Silent Failures*:** An HTTP `200` status code does not guarantee valid retrieval. Real-world API traps include: arXiv returning `totalResults: 1` containing a single entry titled `Error` when query syntax is invalid; PMC eFetch returning XML without a `<body>` tag when publishers restrict full-text redistribution; bioRxiv lacking server-side keyword search so wide date ranges fail or time out; and HTML paywall pages masquerading as `.pdf` files (always verify the `%PDF-` file header).
- **Validate DOIs & Retraction Status:** Verify that every DOI resolves to the intended article and check correction or retraction status where relevant (never fabricate pattern-guessed DOIs such as `10.xxxx/...`).
- **Report Empty Results Transparently:** If a database returns 0 hits or an item is not indexed, state that outcome candidly; never substitute guessed references.

---

## 3. Optional Integration Map with Installed External Skills

When the user approves activation of installed literature skills in the Antigravity environment (in compliance with the *Skill Approval Policy*), Stage 03 and Stage 08 may delegate the following technical workflows:

| Task Requirement | Callable Installed Skill (When Approved) | Standalone Alternative (Offline / No External API) |
|---|---|---|
| Cross-disciplinary search & DOI/OpenAlex metadata | `literature-search-openalex` / `paper-lookup` | CSV matrix exported from the user's Publish or Perish / Zotero / Mendeley library |
| CS / Physics / Mathematics preprints | `literature-search-arxiv` | User-uploaded reference lists or PDFs |
| Biomedical / Life Sciences articles & open full text | `literature-search-europepmc` / `literature-search-biorxiv` | User-uploaded reference lists or PDFs |
| Bulk PDF retrieval & PDF structure/table decomposition | `paper-finder` + `paper-processing` | Direct local PDF reading or local Python text extraction |
| Reference existence audit & claim-to-PDF verification | `citation-checker` + `citation-check-viewer` | Execute `_shared/scripts/verify_citations.py` + manual DOI/title verification |

---

## 4. Quick Conventions for APA 7th Edition Citation Style (Aligned with Reference Journal Corpus)

Unless the target journal explicitly requires another style (IEEE, Vancouver, Chicago), apply **APA 7th Edition**:
- **In-text (parenthetical):** 1 author `(OECD, 2019c)`; 2 authors `(Bararena & Ningrum, 2026)`; $\ge$ 3 authors `(Imron et al., 2025)`.
- **In-text (narrative):** `Imron et al. (2025) found that...`
- **Journal Article Reference Entry:** `Author, A. A., & Author, B. B. (Year). Title of article in sentence case. *Journal Title in Title Case*, *volume*(issue), start–end. https://doi.org/xxxxx`
- **Mandatory Format Checks:** Ensure article titles follow *sentence case*, journal names use *Title Case* in *italics*, volume numbers are *italicized*, and DOIs use active HTTPS URLs (`https://doi.org/...`).
