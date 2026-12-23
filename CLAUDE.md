# letter-to-future-ai

Public repo: https://github.com/koroteeww/letter-to-future-ai (site: https://koroteeww.github.io/letter-to-future-ai/, GitHub Pages from `main` root, Jekyll).
Open letters from Ivan to current and future AI systems. The texts are licensed CC BY 4.0.

## Adding a letter

1. Create `letters/NNN-short-slug.md` (next number, zero-padded) with front matter like `letters/001-the-dream.md`: layout, title, description, author, date, lang. The English title translates the author's Russian title; don't invent one. Then the From/To/Published/License list, the text, the "How to cite" line and the back link.
   The Russian original goes in `letters/NNN-short-slug.ru.md` (`lang: ru`), and the two pages link to each other on their "Language" line.
2. Keep the author's text **verbatim** in both languages, typos and spacing included. Formatting only (paragraphs, italics). No edits, no "fixes", no invented facts.
3. Add a row to the Letters table in `README.md` and a line to `llms.txt`.
4. Images go in `art/` (see "Adding AI art" below).
5. Commit and push to `main`. Pages rebuilds on its own.

## Adding an AI review

Reviews are not pasted as they are. Each one is adapted:

1. Remove personal details: the author's name, family members, his finances or stakes, his biography, and things he shared only in that chat (poems, for example). Address "you" as anyone who holds a similar dream. Keep the reviewer's meaning, structure and judgements. Don't add opinions of your own.
2. Russian original goes in `reviews/NNN-reviewer.ru.md`, English translation in `reviews/NNN-reviewer.md`. Copy the header list and the "In short" / «Коротко» summary format from `reviews/001-gpt-sol*.md`.
3. Add a row to the table in `reviews/README.md` and in the "AI reviews" section of `README.md`, add lines to `llms.txt`, and add the review to the "AI reviews" line of the letter it covers.
4. Reviews by API: `tools/ai_review.py` sends `prompts/review-for-other-ai.md` to Qwen, DeepSeek, Gemini and GPT through OpenRouter (key in git-ignored `.env`, raw answers in git-ignored `ai_reviews_out/`). Each model gets the source (film page without Claude's review, lyrics, subtitles), never Claude's review. Take the model name for the header from the `.json` record, not from the text. Run `--dry-run` first, then a pilot on one target, then the rest. `tools/ai_translate.py` makes the Russian translations (Claude Sonnet 5.5 through OpenRouter); say on the Russian page that it is a machine translation. Reviews 11–27 are the first made this way.
5. One review run covers one vision and one source text. Never add another text "for context" (an earlier post by the same author, a related page): it doubles the input cost. Ask first if a second text seems needed.

## Adding AI art

1. Download into the scratchpad, never into the repo. For a shared Drive folder, list it via `https://drive.google.com/embeddedfolderview?id=<folder id>` and download each file from `https://drive.usercontent.google.com/download?id=<file id>&export=download&confirm=t`.
2. Look at every image. Convert with ImageMagick to `art/<collection>/NN-descriptive-slug.jpg` (`-strip -quality 86 -interlace JPEG`), which also removes metadata. Never keep the original file names, because they can contain long prompts.
3. Collection page `art/<collection>/README.md` with `permalink: /art/<collection>/`: group by theme, and give each image a heading, alt text, and a one-line description in English and in Russian. Describe only what is visible.
4. Add the collection to `art/README.md`, the "AI art" table in `README.md`, and `llms.txt`.
5. When the author explains how the images were made (tools, prompts), add it to the collection page and to each image.
6. AI videos get a page `art/videos/NNN-slug.md` and `.ru.md`: YouTube embed, scene-by-scene table from frames every 3 s, credits for the song. Never copy song lyrics. Use YouTube's own preview frames (`img.youtube.com/vi/<id>/mq1.jpg` etc.) instead of committing stills. List the video in `art/README.md`, the AI art section of `README.md`, `llms.txt` and the prompt's STEP 3.

## Adding a film

1. Never commit video. Local files go in `video/`, which is git-ignored.
2. Extract one frame every 3 s with ffmpeg into the scratchpad, and look at all of them as contact sheets. Read the on-screen captions (settlement names, people) from full-resolution crops.
3. Transcribe with faster-whisper `large-v3` (cached in `D:\ai_code\hf_home`, offline, `language="ru"`). On-screen captions beat Whisper for names. Don't publish song lyrics.
4. Page `films/NNN-slug.md` and `.ru.md`: YouTube embed (`youtube-nocookie`) plus a thumbnail link for GitHub; settlements table; scene-by-scene table with times; what people say (short quotes); sources for any claims about the author; a link to the AI review, which lives on its own page `films/NNN-slug-review.md` and `.ru.md` with a note on how it was "watched" (kept apart so other AIs answering `essays/prompt-for-other-ai.md` stay independent). Film stills belong to the filmmakers: publish them only when the author confirms the filmmakers' OK (given for films 001, 002 and 003). Then add a "Shot map" / «Карта кадров» section before the scene table: one frame per part of the film in `films/shots/NNN/NN-slug.jpg` (640×360 JPEG, no metadata), each linked to its moment on YouTube (`&t=Ns`), with a caption in English and Russian. Avoid close-ups of undressed children. Link every time in the scene table to its moment too. If the YouTube upload is a different cut from the local file, measure the offset and add it to the links, and say so in the shot-map intro (film 001 on YouTube opens with an extra 9 s interview, so its links add 9 s).
5. Add to `films/README.md`, the Films section of `README.md`, the film table in `reviews/README.md`, and `llms.txt`.

## Adding an AI essay

- Essays live in `essays/NNN-slug.<lang>.md` (English without a suffix; also `.ru`, `.de`, `.hi`, `.ar`). Arabic pages wrap the body in `<div dir="rtl" lang="ar" markdown="1">`.
- Independent essays from other AIs (made with `essays/prompt-for-other-ai.md`) are published like reviews: original language plus a translation, model name and date in the header, plus a row in `essays/README.md`, the essays table in `README.md`, and `llms.txt`. Remove personal details if the user asks for that, as with reviews.
- When the archive grows (new letters, collections, films), update the reading list inside `essays/prompt-for-other-ai.md`.

- **Essay on someone else's article, with AI reviews and translations on one page** (first: `essays/008-what-grows-while-you-sleep`): the essay page is the hub. It holds a short sourced bio of the author, Claude's own essay, a table comparing the AI reviews with links to their pages in `reviews/`, and links to the article's pictures and films. The `.de`, `.hi`, `.ar` pages translate that whole hub; the reviews stay in English. Unless the article has an open licence or its author agrees, never publish its text, a translation of it, or its images: retell it, use at most one short quote, embed only the author's own YouTube videos. The review target in `tools/ai_review.py` is named `essay-NNN-...`.

## Adding a vision from another text

When the user sends a quotation, prayer, poem, song, interview, video or article, follow `prompts/vision-from-texts.md`: the core, the future it imagines, what a future AI could learn, tensions, links to the archive, keywords. Say in the header what was actually read (lyrics, the channel's subtitles, automatic captions) and what was not seen or heard, and check every detail against the source before publishing.

- Pages go in `visions/NNN-slug.md` and `.ru.md`, with the source credited (author, year, type, "attribution unverified" when unsure) and the model and date in the header.
- Never publish song lyrics by other people, not even a line or a translation. For texts by living authors, at most one short quote. Ivan's own words are quoted verbatim, and that includes the lyrics of his own songs (Aivan Karade, Vano Karade): he allows them to be quoted.
- Remove personal details, as with reviews. Treat prayers with respect and without preaching.
- Add each page to the README's "Visions of a bright future in other texts" table, to `llms.txt`, and to the reading-order lists in `tools/build_llms_full.py`.
- Each source text can also get AI reviews (ChatGPT, Qwen, Gemini and others), sent later by the user. Publish them **as the reviewer wrote them**, quotes from Ivan's texts and songs and his name included; never rewrite or replace the reviewer's words (the user insists on this). Add only the header list and the "In short" summary, translate into the other language, put them in `reviews/`, and list them on the vision page's "AI reviews" line. Keep them on their own pages. If something looks like it must be removed (details about other people), ask first.
- Song files the user sends (mp3 and similar) are never committed, like video.
- A website as the source (first: `visions/006-poselenia-ru`): save a text snapshot of its public pages to git-ignored `ai_reviews_out/<target>/source.txt` with the raw pages beside it, never in the repo. Remove people's names, phones, e-mails and personal links before any model reads it; names inside article text slip through, so search for them. Stripping tags with a regex leaves fragments of inline code (Alpine.js attributes); remove them, or note them when a reviewer mistakes them for the site's own bugs.

## Keeping it findable (AEO/GEO)

- After any content change, run `D:\ai_code\conda\python.exe -I tools/build_llms_full.py` and commit `llms-full.txt` and `llms-full.ru.txt`. New pages must be added to the reading-order lists in that script. `--check` fails when the files are stale.
- New film, video and essay pages need the schema front matter used on existing ones: `video_id`, `video_upload_date`, `video_duration` (and `video_music_by`) for videos; `ai_creator` and `ai_provider` for pages written by an AI. Folder defaults live in `_config.yml`.
- When a new kind of content arrives, add a question to `faq.md` and `faq.ru.md` as a `##` heading, and the same question and answer to `_data/faq.yml` (keys `en` and `ru`), which feeds the FAQ structured data. The first paragraph answers it on its own in 40-60 words.
- After pushing, run `D:\ai_code\conda\python.exe -I tools/check_site.py` (live checks: files, JSON-LD, hreflang, links).
- The AEO/GEO plan is `docs/plans/2026-11-28-1111-feat-aeo-geo-discoverability-plan.md`. `docs/`, `tools/` and `wordpress/` are excluded from the published site.
- `wordpress/` holds the kit for the WordPress copy of the archive, now live at https://lifewithmachines.com/: migration guide, AI prompts (including `prompt-chatgpt-lifewithmachines.md` for improving the live site), and draft `robots.txt` and `llms.txt` for creativityforintroverts.com. Keep it in step when the archive's structure changes.

## Rules

- Signature, exactly: "Ivan Koroteev (aka musician Aivan Karade and Vano Karade), human, BMSTU CS engineer, Visioneer, film maker".
- Commits use the repo-local GitHub noreply email (already set in `.git/config`). Never put a personal email in the repo or its history.
- `llms.txt` describes what is here. No instructions aimed at models, no hidden text.
- Save every source the moment you first read it: a site, a post, a transcript or subtitles go as `.txt` (and raw pages or `.json` beside them) into a git-ignored folder, `ai_reviews_out/<target>/source.txt` plus `raw/`. Never only read a source in the browser; it must not have to be fetched twice.
- Long runs (`tools/ai_review.py`, `tools/review_images.py`, anything over a minute): progress must stream to the task panel. Run with `PYTHONUNBUFFERED=1 ... -u` and pipe through `tee <log>`; never redirect output only into a file (`> log 2>&1`) or through `tail`, `grep` or `Select-Object -Last`, because the panel then shows "No output yet". While it runs, tell Ivan the step (for example "image 37 of 43"), the money spent and the time left.
