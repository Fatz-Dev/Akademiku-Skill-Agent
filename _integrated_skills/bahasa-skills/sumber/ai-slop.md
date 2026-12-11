# Sources: Signs of AI Writing (AI Slop)

Used for: The Ten Hard Prohibitions (`bahasa-inti`) and the full contents of `frasa-terlarang.md`.

Key methodological finding: **no curated list of Indonesian AI-slop phrases existed on the web** at the time of research (August 2026). Indonesian media articles discuss general structural traits rather than word-level blacklists. Consequently, the Indonesian banned-phrase list in this package was constructed in three layers: (1) source-confirmed Indonesian items, (2) calques from source-confirmed English AI-slop lists, and (3) recurring Indonesian LLM output patterns observed in practice. Layers 2 and 3 are qualitative.

## Detecting AI Writing According to Indonesian Media

- https://radvoice.id/blog/8-cara-mendeteksi-tulisan-yang-dibuat-ai/ [S]
- https://www.cnnindonesia.com/teknologi/20250711135904-185-1249601/cara-mendeteksi-tulisan-hasil-chatgpt-ini-ciri-cirinya [S]
- https://www.tempo.co/digital/4-ciri-tulisan-yang-dihasilkan-oleh-chatgpt-2025609 [S]
- https://www.detik.com/jateng/berita/d-7940641/5-cara-deteksi-tulisan-hasil-ai-dan-chatgpt-bisa-pakai-tools-ini [S]
- https://theconversation.com/mengapa-tulisan-asli-bisa-terdeteksi-buatan-ai-benarkah-deteksi-ai-tidak-akurat-pahami-cara-kerja-dan-tips-mengatasinya-248257 [P] · also warns about false positives (careful human writers being falsely flagged)
- https://idntimes.com/life/education/annisa-nur-fitriani-1/tulisan-terindikasi-ai-padahal-ditulis-manual-c1c2 [S]
- https://www.threads.com/@jalanbarengintrovert/post/DX8_Fx1FHLY/ [S] · organic native-speaker validation of *"hiruk pikuk"* (hustle and bustle) as a ChatGPT giveaway (*"kalau ada 'hiruk pikuk', dijamin dari ChatGPT"* / "if it has 'hiruk pikuk', guaranteed it's from ChatGPT"); basis for its top-priority absolute ban in L5

## Structural Patterns (International, Adapted)

- https://www.pewresearch.org/data-labs/2026/08/20/how-much-of-the-internet-is-written-with-ai/ [A] · analysis of roughly 490,000 English-language web pages; reports corpus-level patterns such as punctuation, stock phrases, and negative parallelisms appearing at higher rates in AI text corpora. This is not a single-sentence detector, does not test Indonesian, and does not prove that any individual phrase was necessarily written by AI.

- https://en.wikipedia.org/wiki/Wikipedia:Signs_of_AI_writing [P] · primary structural reference: negative parallelism, rule of three, copula avoidance, trailing participial clauses, vague attribution, outline-style conclusions, Title Case headings, excessive bolding, emoji bullets, em dashes, and tool-artifact residue
- https://www.forbes.com/sites/jodiecook/2025/09/08/the-10-giveaway-signs-of-ai-writing-wikipedia-reveals/ [S]
- https://www.makeuseof.com/wikipedia-best-ai-writing-detection-guide/ [S]
- https://flowingdata.com/2025/10/20/signs-of-ai-writing-on-wikipedia/ [S]
- https://alstonantony.com/ai-seo/avoid-chatgpt-words-phrases-seo/ [S] · 300+ words and phrases overused by ChatGPT
- https://blog.atharvashah.com/p/the-ultimate-ai-slop-word-blacklist [S]
- https://www.oliviacal.com/post/ai-writing-tells [S]
- https://www.aicheckr.io/blog/ai-slop-examples [S]

## Word-Frequency Studies (Quantitative Foundation)

- https://www.science.org/doi/10.1126/sciadv.adt3813 [A] · Kobak et al., "Delving into LLM-assisted writing in biomedical publications through excess vocabulary", *Science Advances* (2025). Analyzed 15.1 million PubMed abstracts; words with extreme excess ratios include *delves* (28.0), *underscores* (13.8), and *showcasing* (10.7); identified 379 "excess style words" (66% verbs); estimated at least 13.5% of 2024 abstracts were processed with LLMs
- https://arxiv.org/abs/2406.07016 [A] · preprint of the same study
- https://pubmed.ncbi.nlm.nih.gov/40601754/ [A]
- https://pmejournal.org/articles/10.5334/pme.1929 [A] · companion study on AI-associated vocabulary in medical education writing
- https://www.medrxiv.org/content/10.1101/2024.05.14.24307373.full.pdf [A]
- https://www.rollingstone.com/culture/culture-features/chatgpt-hypen-em-dash-ai-writing-1235314945/ [S] · em dash as an AI tell; popularized as the "ChatGPT hyphen" meme
- https://news.fiu.edu/2026/why-does-ai-use-so-many-em-dashes-an-expert-explains [S]

## Reliability Notes

1. ***"Hiruk pikuk"*** (hustle and bustle) is the single uniquely Indonesian lexical marker organically validated by native speakers; for that reason it is assigned top-priority banned status.
2. **Em dash**: certain newer models can be instructed to stop emitting em dashes, so the absence of an em dash is not proof of human authorship. This package still bans em dashes as stylistic punctuation because their presence remains a strong AI tell, and standard Indonesian rarely uses them outside numeric or spatial ranges (which properly take an en dash).
3. **No excess-vocabulary corpus study exists yet for Indonesian** (across Garuda, SINTA, or Indonesian news corpora). The Indonesian phrase list is therefore qualitative and should be revised once such a corpus study is published.
4. Never treat "text that is too neat or typo-free" as an AI indicator: doing so penalizes conscientious human writers (the exact false-positive problem documented by *The Conversation* and *IDN Times*).
