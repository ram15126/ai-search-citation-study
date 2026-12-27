# What actually goes with being cited by AI search

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.23194289.svg)](https://doi.org/10.5281/zenodo.23194289)

The DOI above always opens the newest version on Zenodo. Version 1.0.0 (October 2026) has the older numbers, before the
corrections below; use version 1.1.0 or later.

Measured on **19–20 September 2026** by [Ramakrishnan S](https://www.growwithram.in). This
repository is the working: every citation as collected, the measurement of all 438 pages, and the
scripts that turn one into the other.

Write-up: **https://www.growwithram.in/blog/what-gets-cited-by-ai-search**

## Correction, 27 December 2026

- One PDF in `page_features.json` was misread as 452,954 words. That row alone produced the old "word count: no effect"
  result. The four PDFs are now left out of the feature comparison (`scripts/recheck_without_pdfs.py`), and the table
  below uses that run. The raw file is unchanged, and the first run stays in `data/compare_cited_output.txt`.
- "Named author byline" was mislabelled: the field counts any author credit, including hidden tags. For a person's name
  alone the odds ratio is 1.37, which could easily be chance.
- The first version said most of the gap between cited and uncited pages was ranking. The data does not show that. Part of
  the gap comes from mixing two groups: every uncited page is from the top ten, and three-quarters of the cited pages are
  not. For FAQ sections that is about half of it.
- Odds ratios are not "times more likely". The plain rates are now shown.
- The first version said the citations were collected by hand. An AI assistant (Claude) collected them in a browser.
- Only 31 of the 225 compared pages had FAQPage schema, so a modest effect either way could be missed.

## The finding

Perplexity was asked **30 B2B and technical questions, twice each**, logged out, with every source
copied from the answer's own source list by an AI assistant in a browser: **60 answers, 603 citations, 319 unique URLs.** The
comparison group is the ordinary web-search top ten for the same questions. Then **438 pages**,
cited and uncited, were measured by one script that records the same features on each. Four were PDFs and are
left out below, which leaves **434**.

**Ranking is the biggest lever.** The page ranked first in web search was cited for 63% of the
questions; the page ranked ninth, for 7%.

| Web-search position | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
|---|---|---|---|---|---|---|---|---|---|---|
| Cited | **63%** | 41% | 38% | 31% | 31% | 20% | 17% | 20% | 7% | 10% |

**But three-quarters of cited pages were not in the top ten at all** (209 of 275 measured). They
were mostly long pages, a median of 2,910 words.

**82% of the different pages cited were company blog or resource pages** (261 of 319). Wikipedia was 1%. Company pages were also 72% of the
web-search top ten for these questions (212 of 295), so much of this comes from the questions chosen.
Sources were sorted by domain; anything that was not a known publisher, education, government, documentation, social or
Wikipedia site counted as a company page.

### Page features, with ranking held constant

The comparison that matters is between pages *at the same web-search position*, so "this page
ranks better" cannot masquerade as "this page has a table of contents". n = 225, of which 66 were
cited, corrected for testing many features at once.

| Feature | Cited with it | Cited without it | Odds ratio | Verdict |
|---|---|---|---|---|
| **Table of contents** | 43% | 20% | **3.41** | **Holds up** (adj. p = 0.005) |
| **Visible "Updated" date** | 46% | 24% | **3.02** | **Holds up** (adj. p = 0.022) |
| Any author credit, visible or in the code | 34% | 19% | 2.67 | Suggestive (adj. p = 0.10) |
| Question's words in the first 120 words | 33% | 18% | 2.37 | Suggestive (adj. p = 0.14) |
| Question's words in the title | 33% | 18% | 2.18 | Suggestive (adj. p = 0.15) |
| Key-takeaways box | 39% | 26% | 2.17 | Suggestive (adj. p = 0.14) |
| Word count | | | 1.43 per SD (about 1,700 words) | Suggestive (adj. p = 0.14) |
| Breadcrumb schema | | | 1.96 | Suggestive (adj. p = 0.14) |
| FAQ section | 35% | 27% | 1.62 | Not proven (adj. p = 0.33) |
| **FAQPage schema** | 26% | 30% | **0.73** | **No benefit found** (adj. p = 0.61) |
| Article schema, visible date, reading time, images, author bio, CTA, question headings | | | 0.97 to 1.36 | No clear effect |

**The raw comparison is the trap.** Compare cited pages with uncited ones and far more looks
significant: table of contents 66% vs 34%, FAQ 44% vs 27%, "Updated" 36% vs 18%, longer (2,756 vs
2,339 words). But the two groups differ: every uncited page is from the top ten, and most cited pages are not. Keep to the top ten, hold position constant, and only two features are clear of chance.

### How stable are AI citations?

Asked twice, minutes apart, the same question returned **the same set of sources 25 times out of
30** (mean Jaccard overlap 0.93). Five questions changed within minutes, one of
them sharply (overlap 0.19), so ask more than once before calling a change real. Day-to-day drift was not tested.

## Limits — where this could be wrong

1. **Correlation, not cause.** Nobody added a table of contents to these pages to see what
   happened. A table of contents may simply mark a big, maintained, well-resourced page, and that
   may be what is really being cited. The honest claim is "goes with", not "causes".
2. **One engine, one day.** Perplexity, logged out, no personalisation, 19 September 2026. ChatGPT
   and Google AI Mode may weight sources differently.
3. **No authority metric.** Measured on a free stack, so there is no Domain Rating to control for.
   Ranking position partly stands in for it, imperfectly.
4. **Table-of-contents detection undercounts** JavaScript-built ones — it missed one of the eight pages
   checked by eye. That probably makes the link look weaker than it is.
5. **The comparison SERP is a web-search API's top ten**, not a logged Google SERP for the same
   moment, so "top 10" is approximate.
6. **30 English B2B and technical questions.** Nothing here covers local, India-specific, health,
   finance or e-commerce queries.
7. **434 of 532 candidate pages** are compared; the rest blocked fetching, were too thin or were PDFs.
   Blocked sites skew toward large enterprise domains.

## What the platforms say

- [Google's guide to generative AI features](https://developers.google.com/search/docs/fundamentals/ai-optimization-guide),
  checked 27 December 2026: a page must be "indexed and eligible to be shown in Google Search with a snippet", and "a site
  must be included in Search generative AI features in Search Console". It also describes "query fan-out", several related
  searches for one question.
- [Perplexity, bots](https://docs.perplexity.ai/guides/bots): PerplexityBot "is designed to surface
  and link websites in search results on Perplexity. It is not used to crawl content for AI
  foundation models." Blocking a *training* bot does not remove you from AI search; blocking a
  *search* bot can.

## The data

| File | What it holds |
|---|---|
| [`data/perplexity_citations.json`](data/perplexity_citations.json) | All 60 runs and 603 citations, as collected |
| [`data/cited_union.json`](data/cited_union.json) | Unique cited URLs per question |
| [`data/page_features.json`](data/page_features.json) | Every measurement for all 438 pages |
| [`data/serp_sample.json`](data/serp_sample.json), [`data/serp_excluded.json`](data/serp_excluded.json) | The web-search top ten used as the comparison group |
| [`data/overlap_output.txt`](data/overlap_output.txt), [`data/compare_cited_output.txt`](data/compare_cited_output.txt) | The script output of the first run (the position table still holds) |
| [`data/recheck_2026-12-27_output.txt`](data/recheck_2026-12-27_output.txt) | The corrected run, without the PDFs, behind the feature table above |

The citation list was hashed inside the browser as it was collected and the saved file re-hashed
on disk before use, so nothing was lost in transcription.

## Re-run it

```bash
pip install requests beautifulsoup4 numpy scipy

python scripts/overlap.py         # stability, ranking overlap, source mix (no internet needed)
python scripts/compare_cited.py   # the first run, PDFs included (no internet needed)
python scripts/recheck_without_pdfs.py   # the corrected feature table and plain rates (no internet needed)
python scripts/page_features.py   # refetches all 532 pages and re-measures (~10 minutes)
```

The first three run entirely on the published data.

**If you re-run this and get different numbers, please open an issue.**

## Check your own site

```bash
# Can the AI search crawlers reach you at all?
curl -s https://yoursite.com/robots.txt | grep -iE "OAI-SearchBot|PerplexityBot|Claude-SearchBot"

# Is your text in the HTML before any JavaScript runs?
curl -sL https://yoursite.com/ | perl -0pe 's/<(script|style|noscript|template)\b.*?<\/\1>/ /gis; s/<!--.*?-->/ /gs; s/<[^>]+>/ /g' | wc -w
```

Under 50 words from the second command usually means a crawler that skips JavaScript receives almost nothing to
read. (Corrected 27 December 2026: the old command counted script code as words.) That is [a separate study](https://github.com/ram15126/ai-crawler-visibility-study).

## Licence

Scripts: MIT (see [LICENSE](LICENSE)). The measurements are factual observations of public pages;
reuse them freely, and a link back to the write-up is appreciated.
