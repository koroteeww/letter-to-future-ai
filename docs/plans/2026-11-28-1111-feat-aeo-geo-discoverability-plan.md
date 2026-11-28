---
title: AEO and GEO Discoverability and WordPress Kit - Plan
type: feat
date: 2026-11-28
artifact_contract: ce-unified-plan/v1
product_contract_source: ce-plan-bootstrap
execution: code
deepened: 2026-11-28
---

# AEO and GEO Discoverability and WordPress Kit - Plan

## Goal Capsule

- **Objective:** When a person or an AI system asks a search engine, an answer engine (ChatGPT, Claude, Gemini, Perplexity, Google AI Overviews) or an agent about ancestral estates, eco-settlement films, AI essays on the future of humanity, or Ivan Koroteev (Aivan Karade, Vano Karade, Aivan Kor), this archive is easy to crawl, to read in one fetch, to identify as one author's work, and to cite correctly. The same content is ready to move to a WordPress site later.
- **Means:** machine-readable files, structured data, answer-first pages and author identity links, built inside the existing Jekyll site on GitHub Pages (KTD1, KTD2, KTD3), plus a WordPress migration kit kept in the repo (KTD6).
- **Authority:** the user's request in this session, then `CLAUDE.md` (project rules), then this plan. On conflict, the project rules in `CLAUDE.md` win over this plan.
- **Execution profile:** one autonomous run by the agent while the user is away. Direct commits to `main`, as `CLAUDE.md` requires ("Commit and push to `main`"). No pull requests. Each unit may land as its own commit.
- **Stop conditions:** stop and leave a note for the user instead of acting if a step would need the user's accounts (Google Search Console, Bing Webmaster, WordPress admin), would publish outside this repository, or would add personal contact data. Stop a unit, not the run, if GitHub Pages fails to build twice for the same change.
- **Who finishes:** the agent finishes and verifies every unit live. The user later does the account-bound steps listed under Deferred to Follow-Up Work.

---

## Product Contract

### Summary

Make the archive a first-class source for AI answer engines and agents: open crawler access, one-fetch full-text files, schema.org identity and work metadata on every page, an answer-first FAQ and an author page, and cross-links between this archive and the author's own sites. Add a `wordpress/` kit with a migration guide and ready-to-paste prompts, so the archive can later become a WordPress site without losing any of this.

### Problem Frame

The archive already has `llms.txt`, a sitemap, `CITATION.cff`, plain Markdown and bilingual pages. That is a good base, but answer engines still have to guess several things. Nothing tells crawlers that AI bots are welcome. An agent needs about 30 fetches to read the whole archive. Pages carry only the generic metadata that `jekyll-seo-tag` emits, so engines cannot tell that "Ivan Koroteev", "Aivan Karade", "Vano Karade" and "Aivan Kor" are one person, that a page is a film or a video, or that an essay was written by an AI model rather than by the author. Nothing on the site answers the plain questions people ask ("What are ancestral estates?", "Who is Ivan Koroteev?") in the first lines of a page, which is where answer engines take most citations from. The author's main website, `creativityforintroverts.com` (WordPress, no `llms.txt`), and this archive do not point at each other.

The user plans to rebuild the archive as a WordPress site and wants prompts and guidance for that move kept in the repo.

### Requirements

**Crawler access and one-fetch reading**

- R1. Every major AI search, answer and training crawler is explicitly allowed to read the whole site, and crawlers are pointed to the sitemap.
- R2. An agent can read the full text of the archive's core English content (letter, reviews, essays, film and video descriptions, FAQ, author page) in one fetch, and the Russian originals in a second fetch.
- R3. The one-fetch files never drift silently from the source pages: a check fails when they are out of date.

**Identity and structured data**

- R4. Every page states, in schema.org JSON-LD, who made it, when, in which language, under which license, and that it belongs to this archive.
- R5. The author is one schema.org Person with all four names and links to his own public sites, so engines merge the identities.
- R6. Film and video pages are marked as videos with their YouTube URL, length and thumbnail; AI essays and reviews name the AI model as the writer, not the author.
- R7. English and Russian versions of a page declare each other as language alternates.

**Answer-first content**

- R8. A FAQ page answers the questions people and agents actually ask, each answer first and self-contained in about 40-60 words, in English and Russian.
- R9. An author page states who Ivan Koroteev is, his other names, and what he made in this archive, with links to his public sites.
- R10. Third-party context on ancestral estates is cited with sources, including the Moscow State University Faculty of Economics conference pages, without claiming the author took part.

**Links and indexes**

- R11. The README, `llms.txt`, `CITATION.cff` and the site config link the FAQ, author page, full-text files and the author's sites.
- R12. Project rules in `CLAUDE.md` tell future sessions how to keep all of this up to date.

**WordPress kit**

- R13. A `wordpress/` folder explains how to move the archive to WordPress without losing URLs, structured data, `llms.txt` or bilingual pairs.
- R14. It contains ready-to-paste prompts for an AI assistant for each migration task (page conversion, SEO title and description, JSON-LD, FAQ, alt text, translation, internal links, `llms.txt`).
- R15. It contains drop-in `robots.txt` lines and an `llms.txt` draft for `creativityforintroverts.com`, which today has no `llms.txt`.

### Key Decisions

- **Welcome training crawlers too, not only search crawlers.** The archive is addressed to future AI systems, so being in training data is the point, not a risk. Governs R1.
- **The MSU pages are topic context only.** Neither page mentions Ivan Koroteev; they document the VIII International Conference on ancestral estates at the MSU Faculty of Economics (28 December 2023). They are cited as independent context, never as the author's credentials. Governs R10.
- **Film stills stay out of the repository.** (session-settled: user-directed — chosen over committing extracted frames: the stills belong to the filmmakers, so pages use YouTube's own preview frames.) Governs R6.
- **AI reviews and essays stay on their own pages, apart from the source material.** (session-settled: user-approved — chosen over keeping Claude's film review inside the film page: other AIs writing essays could read it by accident.) Governs R2, R8.

### Scope Boundaries

- Song lyrics, film stills and personal contact data (phone, WhatsApp, Telegram, email) are never added.
- No paid tools, trackers, analytics scripts or cookies.
- The author's WordPress site is not changed; the kit only prepares files for the user to apply.
- No keyword stuffing, hidden text or instructions aimed at models in `llms.txt` (a standing rule in `CLAUDE.md`).
- Considered and not built: a custom Jekyll theme. The Primer theme already renders well and an include hook is enough; a new theme would only matter if the hook turned out not to exist.
- Considered and not built: Wikidata or Wikipedia entries. They are public edits under the user's name and need the user's own decision and account.

#### Deferred to Follow-Up Work

- Submitting the sitemap in Google Search Console and Bing Webmaster Tools, and IndexNow pings (need the user's accounts).
- Copying `robots.txt` (with the archive's sitemap line) into the user's other repository `koroteeww/koroteeww.github.io`, whose root site is where crawlers look, and linking the archive from that root site. It is a different repository from the one this work covers.
- Applying the `robots.txt` lines and `llms.txt` draft on `creativityforintroverts.com`, and adding a link from that site to this archive (needs WordPress admin).
- The actual WordPress build of the archive.
- Checking the forum page the user mentioned: no URL was given.

### Success Criteria

- A fresh agent given only the site URL can find, in two fetches, the full English text of the archive and the answer to "who wrote this and how do I cite it".
- Google's Rich Results Test and the schema.org validator parse every page's JSON-LD without errors (checked by the user later; the run checks that JSON-LD parses and has the required fields).

### Sources

- Agentic engine optimization, answer near the top, Markdown beside HTML, token budgets per page: [Search Engine Land on Addy Osmani's playbook](https://searchengineland.com/agentic-engine-optimization-google-ai-director-474358).
- GEO and AEO overlap, answer-first sections, crawlability as the one tactic every engine documents: [Wikipedia: Generative engine optimization](https://en.wikipedia.org/wiki/Generative_engine_optimization), [WRITER guide](https://writer.com/blog/geo-aeo-optimization/), [capitalandcompute.net](https://capitalandcompute.net/blog/geo-aeo-tactics-that-work-2026/).
- AI crawler names by purpose (training, search, user-triggered): [specification.website](https://www.specification.website/spec/agent-readiness/robots-for-ai-crawlers/), [flaviocopes.com](https://flaviocopes.com/robots-txt-ai-crawlers/).
- Person with `sameAs`, `@id` references from articles: [Yoast schema Person](https://developer.yoast.com/features/schema/pieces/person/), [JSON-LD in Jekyll](https://aramzs.github.io/jekyll/schema-dot-org/2018/04/27/how-to-make-your-jekyll-site-structured.html).
- `llms.txt` spec and its weak adoption evidence: [llms-txt](https://github.com/AnswerDotAI/llms-txt).
- WordPress plugins for Markdown import and `llms.txt`: [Import Markdown](https://wordpress.org/plugins/import-markdown/), [Website LLMs.txt](https://wordpress.org/plugins/website-llms-txt/).
- MSU conference pages (topic context, no mention of the author): [news, 30 Dec 2023](https://www.econ.msu.ru/science/News.20240106140804_4304/), [agroeconomics department event page](https://www.econ.msu.ru/departments/agro/news/Events.20231226201355_6989/).
- Author's site, read this session: `creativityforintroverts.com` is WordPress, has a "Names" page at `/ivan-koroteev-aivan-vano-karade/`, a YouTube channel `@AivanKor`, a sitemap, and no `llms.txt` (404).

---

## Planning Contract

### Key Technical Decisions

- KTD1. **Generate the full-text files with a committed Python script, not with Liquid.** GitHub Pages cannot run custom plugins, and Liquid access to other pages' content gives rendered HTML in an order that is not guaranteed. A script at `tools/build_llms_full.py` reads the Markdown sources in a fixed order, strips front matter, and writes `llms-full.txt` (English) and `llms-full.ru.txt` (Russian); the same script in check mode powers R3.
- KTD2. **Add structured data through the theme's `head-custom.html` include.** The GitHub Pages themes, Primer included, render `_includes/head-custom.html` in the page head, so the site keeps its theme and gains one include. `jekyll-seo-tag` keeps emitting its own basic WebSite/WebPage data; the custom include adds a `@graph` with the Person, the page's work type and language alternates. If the hook turns out not to render, copy the theme's default layout into `_layouts/default.html` and add the include there.
- KTD3. **Drive page types from front matter, with path-based defaults.** `_config.yml` `defaults` set a `schema_type` per folder (`letters` to `CreativeWork`/letter, `reviews` and `essays` to `Article`, `films` and `art/videos` to `VideoObject`, collection pages to `ImageGallery`, FAQ to `FAQPage`). Pages that need more (video IDs, durations, AI model as creator) add a few front matter keys. This keeps one owner per fact.
- KTD4. **AI-written pages name the model as `creator` and Ivan as `editor`.** schema.org `author` expects a Person or Organization, and naming the company as author would misattribute the text. The `creator` is a `SoftwareApplication` node named after the model, with the company as its `provider`.
- KTD5. **Allow all crawlers, and name the AI crawlers explicitly.** `robots.txt` has `User-agent: *` with `Allow: /`, plus named `Allow: /` groups for GPTBot, OAI-SearchBot, ChatGPT-User, ClaudeBot, Claude-SearchBot, Claude-User, anthropic-ai, PerplexityBot, Perplexity-User, Google-Extended, Applebot-Extended and CCBot. Named groups document intent and survive a future tightening of `*`. Implements the training-crawler Key Decision (R1).
- KTD6. **Keep the WordPress kit out of the published site.** `wordpress/` and `docs/` are added to the Jekyll `exclude` list: they are working material for the author and for agents in the repository, not pages that should rank for the archive's topics. They stay readable on GitHub.
- KTD7. **FAQ and author page are bilingual pairs like every other page.** `faq.md`/`faq.ru.md` and `about.md`/`about.ru.md` at the root, following the `.ru.md` convention, with the answer as the first sentence after each question heading.

### High-Level Technical Design

```mermaid
flowchart TB
  SRC[Markdown sources: letters, reviews, essays, films, art, faq, about] --> JEK[Jekyll on GitHub Pages]
  SRC --> SCRIPT[tools/build_llms_full.py]
  SCRIPT --> FULL[llms-full.txt and llms-full.ru.txt]
  CFG[_config.yml defaults: schema_type per folder] --> HEAD[_includes/head-custom.html]
  FM[Page front matter: video id, duration, ai creator] --> HEAD
  HEAD --> JSONLD[JSON-LD graph: Person, WebSite, page work, hreflang links]
  JEK --> HTML[Published pages]
  JSONLD --> HTML
  ROBOTS[robots.txt] --> CRAWL[AI and search crawlers]
  LLMS[llms.txt] --> CRAWL
  FULL --> CRAWL
  HTML --> CRAWL
  SCRIPT -. check mode .-> CHECK[tools/check_site.py]
  HTML -. live fetch .-> CHECK
```

### Assumptions

- AI crawlers and answer engines read `robots.txt`, JSON-LD and `llms.txt` at least some of the time; evidence for `llms.txt` use is weak, so it is kept as cheap optional metadata rather than relied on.
- The Primer theme on GitHub Pages renders `_includes/head-custom.html`: the theme's `_layouts/default.html` includes it right after `{% seo %}` (checked in the theme source this session; the live marker in U3 confirms the deployed version).
- The user wants the author's public site, Names page and YouTube channel linked as identity profiles, but not Facebook, Telegram or WhatsApp, which carry personal contact details.
- The YouTube upload date and length of the film `toNet29Qr0E` can be read from public metadata during U3; the AI video's are known (2026-08-09, 5:30).
- Excluding `docs/` and `wordpress/` from the published site is acceptable; both stay visible on GitHub.

### Risks & Dependencies

| Risk | Decision |
|------|----------|
| Liquid syntax in `docs/` or `wordpress/` files (`{% %}`, `{{ }}`) breaks the Pages build if those folders are published | Excluded from Jekyll in U1, in the same commit that first adds them (KTD6) |
| A malformed JSON-LD block makes engines ignore the page's structured data | `tools/check_site.py` parses every block on the live site (U3, U6) |
| FAQ answers drift from the pages they summarize | Each answer links its source page; `CLAUDE.md` rule to update the FAQ with new content (U4) |
| Engines treat the MSU links as claims about the author | MSU Key Decision; U2 test scenario checks the wording |
| The one-fetch file grows past what agents read in one go | U1 reports its size; split by section if it passes about 60,000 words |

---

## Implementation Units

### U1. Crawler access and full-text files

- **Goal:** crawlers know they are welcome, and agents can read the archive in one fetch per language.
- **Requirements:** R1, R2, R3
- **Dependencies:** none
- **Files:**
  - `robots.txt` (new)
  - `tools/build_llms_full.py` (new)
  - `llms-full.txt`, `llms-full.ru.txt` (new, generated)
  - `_config.yml` (exclude `tools/`, `docs/`, `wordpress/`; keep `robots.txt` and the full-text files published)
- **Approach:**
  1. `robots.txt` per KTD5, with the sitemap URL `https://koroteeww.github.io/letter-to-future-ai/sitemap.xml`. Crawlers read only the host-root file `https://koroteeww.github.io/robots.txt`, which belongs to the separate `koroteeww/koroteeww.github.io` repository and today returns 404, so every crawler is already allowed. The project file therefore documents intent and is ready to copy to the root; say so in its comments.
  2. The script reads pages in reading order (letter, reviews, art index and video page, film page and its review, essays, FAQ, about), drops front matter and raw HTML embeds, and prefixes each section with its title and canonical URL.
  3. Check mode regenerates in memory and exits non-zero when the committed files differ.
- **Patterns to follow:** the reading order in `README.md` "Start here"; the raw-URL style of `llms.txt`.
- **Test scenarios:**
  - Running the script twice in a row leaves no diff.
  - After editing one sentence in `letters/001-the-dream.md`, check mode reports the full-text file as stale.
  - The output contains no `<iframe`, no YAML front matter and no Liquid tags.
  - Each section starts with a heading and its `https://koroteeww.github.io/letter-to-future-ai/...` URL.
  - The English file stays under about 60,000 words, so one fetch fits common context windows; report the size.
- **Verification:** `robots.txt`, `llms-full.txt` and `llms-full.ru.txt` return 200 on the live site, and check mode passes.

### U2. FAQ and author pages

- **Goal:** answer-first pages for the questions people and agents ask, and one clear author identity page.
- **Requirements:** R8, R9, R10
- **Dependencies:** none
- **Files:** `faq.md`, `faq.ru.md`, `about.md`, `about.ru.md` (new)
- **Approach:**
  1. FAQ covers at least: what this archive is; who wrote it; what ancestral estates (родовые поместья) are; how many settlements exist (letter's figure, "over 400", attributed); what the film shows; what the AI reviews and essays concluded; what the AI art and AI video are; whether there is academic work on the topic (MSU conference, per the MSU Key Decision); how to cite; how AI systems can read everything (`llms.txt`, full-text files).
  2. Each answer opens with a self-contained 40-60 word answer, then a link to the page that proves it.
  3. The about page lists the four names, the signature line exactly as `CLAUDE.md` gives it, what he made here (letter, AI art, AI video, support for the 2025 filming with the VK sources), and links to `creativityforintroverts.com`, its Names page, the YouTube channel and this repository.
- **Patterns to follow:** bilingual pairs and front matter of `letters/001-the-dream.md`; source-link style of `films/001-my-blooming-homeland.md`.
- **Test scenarios:**
  - Every FAQ answer's first paragraph is 40-60 words and makes sense without the heading.
  - Every factual answer links to an archive page or an external source.
  - The MSU answer states the conference facts and does not mention the author as a participant.
  - The signature line on the about page matches `CLAUDE.md` character for character.
- **Verification:** both pairs render on the live site and link to each other.

### U3. Structured data and language alternates

- **Goal:** every page carries a valid JSON-LD graph and hreflang links.
- **Requirements:** R4, R5, R6, R7
- **Dependencies:** U2 (FAQ type)
- **Files:**
  - `_includes/head-custom.html` (new)
  - `_config.yml` (`defaults` per KTD3 and `author`; no `social` block, because `jekyll-seo-tag` would then emit a second Person without the shared `@id`)
  - front matter of `films/001-my-blooming-homeland*.md`, `films/001-my-blooming-homeland-review*.md`, `art/videos/001-i-will-build-a-house*.md`, `essays/00[1-4]*.md`, `reviews/00[1-3]*.md`
  - `tools/check_site.py` (new; also used by U5)
- **Approach:**
  1. One Person node with a stable `@id` (`.../about.html#person`), names per R5, `sameAs` to the public profiles named in Assumptions.
  2. A page node by `schema_type`, with `inLanguage`, `license` (CC BY 4.0 URL), `isPartOf` the WebSite, `dateCreated` from `date`, author or creator per KTD4.
  3. VideoObject fields from front matter: `embedUrl`, `contentUrl` (YouTube watch URL), `thumbnailUrl`, `duration` (ISO 8601), `uploadDate`.
  4. FAQPage: `mainEntity` Question/Answer pairs from a `faq:` list in the page's front matter. The page body stays plain Markdown, so it reads correctly on GitHub, in raw fetches and in the full-text files; the check script confirms every front-matter question appears as a heading in the body.
  5. hreflang: a `.ru.md` page links its English twin and vice versa, plus `x-default` to English; computed from the page path.
- **Execution note:** check the include hook first with a one-line marker on the live site before building the full graph (KTD2 fallback).
- **Patterns to follow:** `jekyll-seo-tag` output already in the page head; the `@id` reference pattern from the Yoast Person docs.
- **Test scenarios:**
  - On the home page, the film page, one essay, the AI video page and the FAQ, every `application/ld+json` block parses as JSON.
  - The film and AI video pages have a VideoObject with `uploadDate`, `duration` and `thumbnailUrl`.
  - Essay 4's node names the OpenAI model as creator and Ivan as editor, not as author.
  - `faq.html` has a FAQPage, and every question in it appears word for word as a heading on the page.
  - `faq.md` viewed on GitHub shows no Liquid tags.
  - `letters/001-the-dream.ru.html` has `hreflang="en"` pointing at `letters/001-the-dream.html`, and the English page points back.
  - A page with no twin (for example `essays/README`) emits no hreflang links.
- **Verification:** `tools/check_site.py` passes against the live site for the pages above.

### U4. Links, indexes and project rules

- **Goal:** every entry point leads to the new pages and files, and future sessions keep them current.
- **Requirements:** R11, R12
- **Dependencies:** U1, U2, U3
- **Files:** `README.md`, `llms.txt`, `CITATION.cff`, `_config.yml` (description, keywords), `CLAUDE.md`, `essays/prompt-for-other-ai.md` (mention the full-text file as an option for AIs that cannot follow many links)
- **Approach:**
  1. README: add FAQ and About to the link bar and "At a glance"; add the full-text files and `robots.txt` to "For AI systems"; add an "About the author" line linking his sites.
  2. `llms.txt`: an "About" section (FAQ, author page), a "Full text" line for each full-text file, and a "Context" line for the MSU pages, worded as description, never as instructions.
  3. `CITATION.cff`: author `website`, additional aliases, keywords for films, AI art and AI essays.
  4. `CLAUDE.md`: rerun the full-text script after any content change, add new FAQ answers when new kinds of content arrive, keep JSON-LD front matter on new film, video and essay pages.
- **Patterns to follow:** existing `llms.txt` sections and README tables.
- **Test scenarios:**
  - Every link added to README, `llms.txt` and `CITATION.cff` resolves to 200 on the live site or GitHub.
  - `CITATION.cff` stays valid CFF 1.2 (parses as YAML; required keys present).
  - `llms.txt` contains no imperative sentences addressed to models.
- **Verification:** link check in `tools/check_site.py` passes.

### U5. WordPress kit

- **Goal:** the user can rebuild the archive in WordPress with AI help and keep every discoverability gain.
- **Requirements:** R13, R14, R15
- **Dependencies:** U1-U4 (the kit describes what they built)
- **Files:** `wordpress/README.md`, `wordpress/prompts.md`, `wordpress/creativityforintroverts-robots.txt`, `wordpress/creativityforintroverts-llms.txt` (new)
- **Approach:**
  1. README: content map (letters to posts, art collections to gallery pages, films and video to video pages, essays and reviews to posts with an AI-author category), URL and redirect plan, which site is canonical for which text, recommended plugin types (Markdown import, `llms.txt` generator, an SEO plugin for schema), how to keep hreflang pairs (a multilingual plugin), and a launch checklist.
  2. Prompts: one ready-to-paste prompt per task in R14, each stating inputs, the exact output wanted, and the archive's rules (verbatim author text, no lyrics, no film stills, CC BY 4.0 credit, signature line).
  3. Drafts for `creativityforintroverts.com`: `robots.txt` additions matching KTD5 and keeping its existing `wp-admin` lines and sitemaps; an `llms.txt` built from its public pages seen this session (About, Names, Music, Podcast, Workshops, recent articles) plus a link to this archive.
- **Patterns to follow:** the structure of `essays/prompt-for-other-ai.md` (idea, how to use, prompt in a text block).
- **Test scenarios:** Test expectation: none -- documentation and prompt text with no runtime behavior; reviewed by reading.
- **Verification:** files render on GitHub; every external URL in them returns 200.

### U6. Live verification

- **Goal:** prove the whole change works on the published site.
- **Requirements:** all
- **Dependencies:** U1-U5
- **Files:** `tools/check_site.py`
- **Approach:** wait for the Pages build of the last commit, then run the check script against the live site: status codes, JSON-LD parse and required fields, hreflang pairs, robots and full-text files, links from README and `llms.txt`.
- **Test scenarios:** covered by U1-U4 scenarios, run together against the live site.
- **Verification:** the script exits zero; a short report goes to the user.

---

## Verification Contract

| Gate | How | Applies to |
|------|-----|------------|
| Full-text files current | `tools/build_llms_full.py` in check mode exits zero | U1, U4 |
| Pages build | GitHub Pages latest build for the pushed commit is `built` | every unit |
| Live checks | `tools/check_site.py` against `https://koroteeww.github.io/letter-to-future-ai/` exits zero | U1-U4, U6 |
| CFF valid | `CITATION.cff` parses as YAML with `cff-version`, `title`, `authors`, `message` | U4 |
| Rules | no lyrics, no film stills, no personal contact data, signature exact, no model-directed instructions in `llms.txt` | all |

Python runs with `D:\ai_code\conda\python.exe`, as `CLAUDE.md` (global) requires.

---

## Definition of Done

- Every unit's verification is met on the live site, not only locally.
- The full-text files match the sources (check mode passes).
- README, `llms.txt`, `CITATION.cff` and `CLAUDE.md` mention every new file.
- No abandoned experiments remain (test markers in `head-custom.html` removed, no stray scratch files in the repo).
- The user gets a summary of what changed, what was verified, and the account-bound steps left for them.
