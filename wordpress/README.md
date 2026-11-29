# WordPress kit: moving "A Letter to Future AI" to WordPress

This folder helps you, Ivan, rebuild this archive as a WordPress site later, with AI help, without losing anything that makes it findable by search engines, answer engines and AI agents. It is not published on the GitHub Pages site; it lives only in the repository.

- [prompts.md](prompts.md): ready-to-paste prompts for an AI assistant, one per migration task.
- [prompt-chatgpt-lifewithmachines.md](prompt-chatgpt-lifewithmachines.md): a prompt for ChatGPT in agent mode to audit and improve the live WordPress site, https://lifewithmachines.com/, for AI agents.
- [creativityforintroverts-robots.txt](creativityforintroverts-robots.txt): lines to add to the `robots.txt` of creativityforintroverts.com.
- [creativityforintroverts-llms.txt](creativityforintroverts-llms.txt): a first `llms.txt` for creativityforintroverts.com, which has none today. Its page list comes from the site's sitemap (28 November 2026), and most one-line descriptions were written from the page titles, so read and correct them before uploading the file to the site root.

## 1. What must survive the move

The GitHub version already has these. Each one needs an equivalent in WordPress:

| What | Where it is now | WordPress equivalent |
|------|-----------------|----------------------|
| Plain text for AI agents | Markdown files, `llms.txt`, `llms-full.txt` | an `llms.txt` plugin, plus a Markdown copy of each post |
| Author identity | JSON-LD Person with four names and `sameAs` links | SEO plugin: site represents a Person, with social profiles filled in |
| Page types | JSON-LD per page: open letter, article, FAQ, video, gallery | SEO plugin schema per post type, plus custom JSON-LD where the plugin cannot (AI-written essays) |
| Language pairs | `.md` and `.ru.md` with hreflang links | a multilingual plugin (Polylang or WPML) that links translations |
| Answer-first FAQ | `faq.md`, `faq.ru.md` | an FAQ page built from FAQ blocks, with FAQPage schema |
| Crawler welcome | `robots.txt` | robots.txt editor in the SEO plugin (see the draft in this folder) |
| Image descriptions | alt text and captions in every gallery page | alt text and caption fields in the media library |
| Video descriptions | scene-by-scene tables | the same tables in the video posts; privacy-enhanced YouTube embeds |
| Citation | `CITATION.cff`, CC BY 4.0 | a license line in the footer and on each post |

## 2. Where to build it

**Chosen (November 2026):** a new domain, https://lifewithmachines.com/ ("Life With Machines").

Two good options. Choose one before you start.

1. **A section of creativityforintroverts.com**, for example `creativityforintroverts.com/letter-to-future-ai/`. Your main site already has history, a sitemap and your name pages, so the archive gains from them and they gain from it. Recommended.
2. **A new domain** just for the archive. Cleaner, but it starts with no history and needs its own promotion.

Either way, keep this GitHub repository. It stays the plain-text source that AI crawlers read easily, and the place where `llms-full.txt` is generated.

## 3. Content map

| GitHub | WordPress | Suggested URL slug |
|--------|-----------|--------------------|
| `letters/001-the-dream.md` | Post, category "Letters" | `/letter-to-future-ai/the-dream/` |
| `letters/001-the-dream.ru.md` | Its Russian translation (multilingual plugin) | `/ru/letter-to-future-ai/mechta/` |
| `reviews/00N-*.md` | Posts, category "AI reviews", tag with the model name | `/letter-to-future-ai/ai-review-gpt-sol/` |
| `essays/00N-*.md` | Posts, category "AI essays", tag with the model name | `/letter-to-future-ai/essay-claude-what-i-saw/` |
| `art/<collection>/README.md` | Page with a gallery block per theme | `/letter-to-future-ai/ai-art/chosen/` |
| `art/videos/001-*.md` | Post, category "AI video" | `/letter-to-future-ai/i-will-build-a-house/` |
| `films/001-*.md` | Post, category "Films" | `/letter-to-future-ai/my-blooming-homeland/` |
| `films/001-*-review.md` | Post, category "AI reviews" | `/letter-to-future-ai/my-blooming-homeland-ai-review/` |
| `faq.md` | Page | `/letter-to-future-ai/faq/` |
| `about.md` | Merge into your existing name page, or a page that links to it | `/ivan-koroteev-aivan-vano-karade/` |
| `README.md` | Landing page of the section | `/letter-to-future-ai/` |

## 4. Plugins (by type)

Pick one per line; all have free versions. Names are examples found in November 2026; check reviews and updates before installing.

- **Markdown import:** Import Markdown, or WP All Import for bulk work. Or paste each page through prompt 1 in [prompts.md](prompts.md).
- **SEO and schema:** Yoast SEO or Rank Math. Set "this site represents a Person", name Ivan Koroteev, and add the profile links (creativityforintroverts.com, YouTube @AivanKor, GitHub koroteeww).
- **llms.txt:** Website LLMs.txt or LLM Friendly. Both generate `/llms.txt` from your posts; check the result against [creativityforintroverts-llms.txt](creativityforintroverts-llms.txt).
- **Languages:** Polylang (free) or WPML. Link each English post to its Russian twin so hreflang tags are emitted.
- **Video:** the core YouTube embed block with privacy mode, or a lightweight embed plugin that loads YouTube only on click.

## 5. Two things the plugins will not do for you

1. **AI-written posts.** An SEO plugin will name the WordPress user (you) as author of every post. For AI reviews and essays, the honest version names the AI model as creator and you as editor. Add a Custom HTML block with JSON-LD made by prompt 3, and write "Written by [model]. Edited and published by Ivan Koroteev." at the top of the post.
2. **Canonical URLs.** When the WordPress pages go live, the same text exists in two places. Decide which one search engines should treat as the original. If WordPress is the main site, add `canonical_url: <WordPress URL>` to the front matter of each GitHub page (the site's SEO plugin then prints it), so search engines credit WordPress and do not treat the GitHub pages as copies.

## 6. Launch checklist

- [ ] Every post has a title, a meta description (prompt 2), a featured image with alt text, and its category.
- [ ] Every image in the media library has alt text (prompt 5). No film stills: use YouTube embeds, as on GitHub.
- [ ] No song lyrics anywhere. Credit the song's author instead.
- [ ] Your letters are word for word the same as in this repository, typos included.
- [ ] The license line (CC BY 4.0) and the signature are on every letter: "Ivan Koroteev (aka musician Aivan Karade and Vano Karade), human, BMSTU CS engineer, Visioneer, film maker".
- [ ] English and Russian posts are linked as translations, and both appear in the sitemap.
- [ ] `/llms.txt` loads and lists the archive section.
- [ ] `robots.txt` includes the AI crawler lines from [creativityforintroverts-robots.txt](creativityforintroverts-robots.txt).
- [ ] Google Rich Results Test and the schema.org validator show no errors on the FAQ, one essay and one video post.
- [ ] Sitemap submitted in Google Search Console and Bing Webmaster Tools; IndexNow enabled if your SEO plugin offers it.
- [ ] The WordPress section links to this GitHub repository, and this repository's README links back.
- [ ] Run the audit prompt (prompt 10) on the landing page, the FAQ and one essay.

## 7. Link the two sites today

Even before the move, a link from creativityforintroverts.com to `https://koroteeww.github.io/letter-to-future-ai/` helps both. Good places: your "Names" page, the About page, and the footer. Suggested text: "A Letter to Future AI: my open letter to current and future AI systems, with AI art, a documentary and essays by AI."
