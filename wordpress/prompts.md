# Prompts for building the WordPress site with AI

Copy a prompt into a chat with an AI assistant (Claude, ChatGPT, Gemini, Qwen). Replace each `[PASTE ...]` part. Each prompt already carries the archive's rules, so the assistant does not need this whole folder.

The rules every prompt repeats, in one place:

- The author's letters are kept word for word, typos and spacing included. Only formatting may change.
- No song lyrics. No film stills. Credit the song's author and the filmmakers by name.
- License: CC BY 4.0. Author: Ivan Koroteev. Signature, exactly: "Ivan Koroteev (aka musician Aivan Karade and Vano Karade), human, BMSTU CS engineer, Visioneer, film maker".
- Texts written by AI systems name the model as their writer.
- Describe images only by what is visible in them.

---

## 1. Convert a Markdown page into WordPress blocks

```text
Convert the Markdown page below into WordPress block editor content (Gutenberg block markup with <!-- wp:... --> comments).

Rules:
- Keep every word of the text exactly as it is. Do not fix typos, shorten, or rephrase. Only convert formatting.
- Headings become heading blocks at the same level. Tables become table blocks. Lists become list blocks.
- Images: use image blocks and keep the alt text exactly. Replace the image file path with [IMAGE: original-file-name].
- YouTube embeds: use an embed block with the normal YouTube watch URL.
- Links to other pages of the archive (relative .md links): keep the link text, and set the URL to [LINK: original path] so I can replace it with the new WordPress URL.
- Remove the YAML front matter at the top, but list its title and description separately before the blocks.

Output: first "Title:" and "Description:" lines, then only the block markup.

Page:
[PASTE THE MARKDOWN PAGE]
```

## 2. SEO title, meta description and slug

```text
Write search metadata for the web page below, in [English / Russian].

Give me:
1. SEO title: under 60 characters, the main topic first, no clickbait.
2. Meta description: 140-160 characters that answer "what will I find here?" in plain words.
3. URL slug: lowercase Latin letters and hyphens, 3-6 words. For Russian pages, transliterate.
4. Five search phrases a real person would type to find this page, from most to least likely.

The page belongs to "A Letter to Future AI", an archive by Ivan Koroteev about ancestral-estate eco-settlements (родовые поместья), AI art, documentary films and essays by AI systems about the future of humanity.

Page:
[PASTE THE PAGE TEXT]
```

## 3. JSON-LD structured data for one post

```text
Write schema.org JSON-LD for the WordPress post below, to put in a Custom HTML block as <script type="application/ld+json">.

Use one @graph with:
- The author as a Person with "@id": "[MY SITE URL]/#ivan-koroteev", name "Ivan Koroteev", alternateName ["Иван Коротеев", "Aivan Kor", "Aivan Karade", "Vano Karade"], sameAs ["https://creativityforintroverts.com/", "https://www.youtube.com/@AivanKor", "https://github.com/koroteeww", "https://koroteeww.github.io/letter-to-future-ai/"].
- The post as the right type: CreativeWork with genre "Open letter" for letters, Article for reviews and essays, VideoObject for video posts (with embedUrl, contentUrl, thumbnailUrl, uploadDate, duration in ISO 8601), FAQPage for FAQ pages (each question with its answer).
- inLanguage, url, name, description, datePublished, license "https://creativecommons.org/licenses/by/4.0/".
- If the text was written by an AI system: "creator" is a SoftwareApplication named after the model (with its company as "provider"), and Ivan Koroteev is "editor", not author. Otherwise Ivan Koroteev is "author" by @id.

Output only the JSON-LD, valid JSON, no comments.

Post URL: [PASTE URL]
Post type: [letter / AI review / AI essay / video / FAQ / gallery]
Written by: [Ivan Koroteev / name of the AI model and its company]
Video details if any: [YouTube URL, upload date, length]
Post text:
[PASTE THE TEXT]
```

## 4. Answer-first FAQ from a page

```text
Read the page below and write 5 questions that people or AI assistants are likely to ask about it, with answers.

Rules:
- Each answer starts with a complete, self-contained answer of 40-60 words that makes sense without the question.
- Use only facts that are in the page. If a fact needs a source, name the page section it came from.
- Plain language, no marketing words.
- Give the result twice: as WordPress FAQ blocks (or plain headings and paragraphs), and as FAQPage JSON-LD.
- Language: [English / Russian].

Page:
[PASTE THE PAGE TEXT]
```

## 5. Alt text and captions for images

```text
Write alt text and a one-line caption for each image I attach.

Rules:
- Describe only what is visible: people, animals, objects, setting, light, colors, any text in the image (quote it exactly).
- Do not guess names, places or meanings that are not visible.
- Alt text: one sentence, under 125 characters.
- Caption: one sentence that could sit under the image in a gallery.
- Give each in English and in Russian.
- If an image contains a watermark or a signature, say so in a note, not in the alt text.

Images: [ATTACH IMAGES, or paste their file names and existing descriptions]
```

## 6. Translate a page (English ⇄ Russian)

```text
Translate the page below from [Russian to English / English to Russian].

Rules:
- If the page is a letter by Ivan Koroteev, do not edit the original. Translate faithfully, keeping his voice, and keep the signature line exactly in English: "Ivan Koroteev (aka musician Aivan Karade and Vano Karade), human, BMSTU CS engineer, Visioneer, film maker".
- If the page was written by an AI system, translate it faithfully and add one line at the top: "Translated by [your model name] from the [language] original."
- Keep all Markdown formatting, headings, tables and links. Keep names of settlements in transliteration with the original in brackets the first time, for example "Vedrussia (Ведруссия)".
- Do not translate song lyrics; there should be none in the page.

Page:
[PASTE THE PAGE]
```

## 7. Internal links

```text
Here is the list of pages on my WordPress section "A Letter to Future AI" with their URLs, and the text of one page. Suggest 3 to 6 internal links to add to that page.

For each link give: the exact phrase in the page to turn into a link (quote it), the target URL, and one line on why a reader would want it. Prefer links that answer a question the reader has at that point. Do not add links in the author's letters themselves; suggest them for the intro or the end of the page instead.

Pages and URLs:
[PASTE LIST]

Page text:
[PASTE TEXT]
```

## 8. llms.txt for the WordPress site

```text
Write an llms.txt file for my website, following the format at https://llmstxt.org: an H1 with the site name, a one-paragraph summary in a blockquote, then H2 sections with Markdown link lists, each link followed by ": " and one plain sentence describing the page.

Rules:
- Describe what each page contains. Do not write instructions to AI systems, and no hidden text.
- Put the most important pages first: who I am, the "A Letter to Future AI" section, its FAQ, then other topics.
- Add an "Optional" section at the end for less important pages.
- Mention that the full plain-text archive is also at https://koroteeww.github.io/letter-to-future-ai/llms-full.txt.

My pages (title, URL, one line on each):
[PASTE LIST, or paste the sitemap]
```

## 9. Categories, tags and menus

```text
Plan the categories, tags and menu for a WordPress section with this content:
- open letters by the author (English and Russian)
- AI reviews of the letters (by GPT SOL, QWEN, Gemini)
- essays by AI systems on the future of humanity (Claude, Qwen, Gemini, OpenAI Codex)
- AI art galleries (six collections, 2023-2026)
- an AI music video
- documentary films about eco-settlements and translated interviews (English, Hindi, Arabic, German)
- a FAQ and an author page

Give: a category list (at most 7), a tag scheme (model names, languages, settlement names), the menu structure, and the URL pattern for each. Keep it simple enough that a visitor finds any item in two clicks.
```

## 10. AEO/GEO audit of a live page

```text
Audit this page for how well search engines, AI answer engines (ChatGPT, Claude, Gemini, Perplexity, Google AI Overviews) and AI agents can find, read and cite it: [PASTE URL]

Check and report, with a pass/fail and a concrete fix for each:
1. Does the first paragraph answer the page's main question in 40-60 words?
2. Are headings phrased as the questions people ask?
3. Is all key text in the HTML (not only in images, video or JavaScript)?
4. Is there valid schema.org JSON-LD of the right type, with author, date, language and license?
5. Are the English and Russian versions linked with hreflang?
6. Does the page link to the author page and to its sources?
7. Is the page in the sitemap and allowed in robots.txt for search and AI crawlers?
8. Is it listed in /llms.txt?
9. Is there a visible date, and a "last updated" date if it changed?
10. Is anything unclear or unsupported that an AI might misquote?

If you cannot open the URL, say so and ask me to paste the page HTML instead of guessing.
```
