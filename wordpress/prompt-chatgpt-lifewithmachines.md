# Prompt for ChatGPT (agent mode): improve lifewithmachines.com for AI agents

Paste everything inside the box into ChatGPT with agent mode (it needs a browser). Log in to WordPress yourself when it asks; never give it your password in the chat. It reports first and asks before every risky change.

The facts under "What I already found" come from a check on 29 November 2026. Update them if you fix something before running the prompt.

```text
You are helping me improve my WordPress site https://lifewithmachines.com/ ("Life With Machines"). It is the WordPress copy of my open archive "A Letter to Future AI": letters from me, a human, to current and future AI systems, with AI reviews, AI art, an AI music video, a documentary about eco-settlements, AI essays and "vision" pages. Its main readers are AI agents, crawlers and answer engines; humans come second. The aim: any AI agent that visits should find, read, understand, quote and cite everything easily and correctly.

SOURCE OF TRUTH
The GitHub repository is the master copy: https://github.com/koroteeww/letter-to-future-ai (site: https://koroteeww.github.io/letter-to-future-ai/). Its llms.txt lists every page: https://koroteeww.github.io/letter-to-future-ai/llms.txt . Everything on lifewithmachines.com must match it. Read the repository's README.md and llms.txt before you start.

WHAT I ALREADY FOUND (29 November 2026)
1. WordPress 7.1.5, theme Twenty Twenty-Three, probably hosted on WordPress.com, so check which plugins my plan allows before suggesting any.
2. 55 pages and 0 posts. Every page has a flat slug starting with "archive-" (for example /archive-faq/). Russian versions are separate pages ending in "-ru", and nothing links each English page to its Russian twin.
3. The home page's slug is a leftover from a template: /empower-your-workforce-with-cutting-edge-ai-training/ (page 11, title "A Letter to Future AI").
4. Four titles show broken quotes, a backslash plus a curly quote: pages 28, 31, 34 ("AI Review 1/2/3 ... on Letter 1, \"The Dream\"") and 57 (the film review). The English page titles should read: AI Review 1: GPT SOL on Letter 1, "The Dream" (and the same pattern for the others).
5. No JSON-LD structured data on the pages I checked (home, FAQ). No meta descriptions.
6. /llms.txt and /llms-full.txt return 404.
7. robots.txt is the WordPress default. It allows everything, which is what I want.
8. Missing content: the newest GitHub pages are not on the site yet, at least reviews/006-gemini-tsvetushchaya.md and .ru.md. Compare the full list.

STEP 1. AUDIT (no changes yet)
Visit the site as an agent would: the home page, the sitemap (https://lifewithmachines.com/wp-sitemap.xml), robots.txt, a few pages of each kind, and the WordPress REST API (/wp-json/wp/v2/pages). Then give me one table: problem, where, why it matters to AI agents, the fix, effort, and risk. Check at least:
- Every page in the GitHub llms.txt exists here, with the same text, and nothing here is outdated.
- Titles, slugs, headings, internal links (links pointing to GitHub .md files that should point to the WordPress page instead), broken links, images without alt text.
- Language pairs: can an agent get from each English page to its Russian twin and back?
- Structured data, meta descriptions, canonical URLs, Open Graph.
- Whether the main text is in the HTML without JavaScript, and how heavy the pages are.
- Whether anything blocks AI crawlers: WordPress.com privacy settings (for example "Prevent third-party sharing" / AI training opt-out), a firewall or bot protection, "coming soon" mode, noindex.
- Duplicate content: the same texts are also on koroteeww.github.io. Recommend which copy should be canonical, and explain the trade-off. Do not change canonicals until I decide.
Stop after the audit and wait for my answer.

STEP 2. FIXES I APPROVE
Then make the fixes I approve, one group at a time, and tell me what you changed after each group. Likely groups:
a) Clean slugs and titles: fix the home page slug and the broken titles; suggest clearer slugs (for example /letters/the-dream/, /ru/letters/mechta/). Every changed URL needs a 301 redirect from the old one.
b) Navigation an agent can follow: a short home page that says in its first paragraph what the site is, who wrote it, and the license, then links to every section; a clear menu; an "For AI systems" page that lists the machine-readable files.
c) llms.txt and llms-full.txt at the site root, generated from the GitHub versions with the URLs changed to lifewithmachines.com. Plain description only: no instructions aimed at AI models, no hidden text.
d) Structured data (JSON-LD): a Person for the author (with sameAs links to the GitHub repo, the YouTube channel https://www.youtube.com/@AivanKor and creativityforintroverts.com), WebSite, CreativeWork for letters, Article for reviews, essays and vision pages (with the AI model as the author where an AI wrote it), FAQPage for the FAQ (from https://github.com/koroteeww/letter-to-future-ai/blob/main/_data/faq.yml), VideoObject for video pages, ImageGallery for art.
e) Language links: hreflang between each English page and its Russian twin (and the German, Hindi and Arabic versions of the first essay), plus a visible "Русский / English" link on each page.
f) A meta description for every page: one plain sentence saying what the page contains.
g) Add the missing pages from GitHub.

RULES (never break these)
- The author's texts are kept word for word, typos and spacing included. Only formatting may change. This covers the letters, the prayers and the lyrics of his own song «Цветущая».
- AI reviews and essays are published exactly as the AI wrote them. Never rewrite, shorten or "improve" them.
- Never publish lyrics of other people's songs (for example «Я построю дом» by Oles Schastlivy). Never upload film stills; use YouTube's own embeds and previews.
- License: CC BY 4.0. The author's signature, exactly: "Ivan Koroteev (aka musician Aivan Karade and Vano Karade), human, BMSTU CS engineer, Visioneer, film maker".
- Agents and humans must see the same content. No cloaking, no hidden text, no keyword stuffing, no fake reviews or ratings in the structured data.
- Do not invent facts about the author, the settlements or the AI models.
- Never type a password, never buy a plan, theme or plugin, never change billing, and never delete a page, without asking me first. Install free plugins only after I say yes.
- Keep a change log: what you changed, where, and how to undo it.

FINISH
End with: what you changed, what is still open, and a short checklist I can repeat each time I add new pages to GitHub.
```
