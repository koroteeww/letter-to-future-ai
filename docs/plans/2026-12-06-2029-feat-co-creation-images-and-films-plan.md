---
title: Co-Creation Images, New Films and the Equestrienne Video - Plan
type: feat
date: 2026-12-06
execution: content
---

# Co-Creation Images, New Films and the Equestrienne Video - Plan

## Goal

The archive already holds the word (the letter, reviews, visions, essays) and life on the ground (film 001, "My Blooming Homeland"). This plan adds the step in between, the image: AI illustrations made from the Anastasia books, above all Book 4, *Co-Creation*. It also adds two more films about raising children in the countryside, and later a short AI video of the story "Equestrienne from the future".

Book 4 describes creation as thought and image coming before matter. Text-to-image AI repeats that first step in a literal way, and the films show the last step, a dream turned into a lived homestead. The archive should show both: the idealised images and the real, muddy, working life. Essay 003 ("The cosmic garden and the muddy lane") already names that gap. Keeping both side by side is what makes the archive credible to a future AI.

**Authority:** the user's requests, then `CLAUDE.md`, then this plan. On conflict, `CLAUDE.md` wins.

## Hard rules for this work

- **Copyright.** The Anastasia books (V. Megré) and their English translation are copyrighted. No book text goes into the repo: no chapters, no long passages, no full translations. Allowed: book, chapter and line references; summaries in our own words; at most one short quote (under 15 words) per page. The prompt JSON files outside the repo carry `book_text` / `text` fields with long passages: strip those fields before anything is published.
- **Images.** Follow "Adding AI art" in `CLAUDE.md`: JPG via ImageMagick (`-strip -quality 86 -interlace JPEG`), descriptive file names, description of only what is visible, in English and Russian.
- **Films.** Follow "Adding a film" in `CLAUDE.md`: never commit video, frames every 3 s, Whisper `large-v3` offline, no film stills, the AI review on its own page.
- **Findability.** After each unit: `llms.txt`, README, `tools/build_llms_full.py` reading order, `llms-full.txt` rebuild, FAQ entry for a new kind of content, `tools/check_site.py` after pushing.

## Source material (outside the repo)

| What | Where |
|---|---|
| Creation story (Book 4, ch. 2–9) | `D:\pdf_txt\anast\creation_story_2026.txt` |
| 333 creation images + prompts | `D:\pdf_txt\anast\creation_images\` (`creation_images_prompts_2026.json`) |
| Group 1 stories (8 stories) | `D:\pdf_txt\anast\stories_group1_2026.txt` |
| 333 story images + prompts | `D:\pdf_txt\anast\stories_images\` (`stories_images_prompts_2026.json`) |
| Model test (12 models x 20 prompts) | `D:\pdf_txt\anast\models_test\` (`summary.json`, `compare\`) |
| Equestrienne shot list and prompts | `D:\pdf_txt\anast\equestrienne_images\` |

Known issue: 71 of the 9:16 images (23 creation, 48 stories) show a smartphone frame drawn by Z Image. They are flagged `phone_frame_detected` in the prompt JSONs and must not be selected.

## Units

### U1. Collection "Co-Creation: the beginning" (Book 4 creation story)

- Folder `art/2026-co-creation/`, page `README.md` with `permalink: /art/2026-co-creation/`.
- Select about 50–60 of the 333 images: best per scene, both 16:9 and 9:16, no phone frames, no near-duplicates. The full set (about 1 GB as PNG) stays outside the repo; link it if the user uploads it to Drive.
- Group by the chapters of the creation story. Each image: heading, alt text, one-line description in EN and RU, chapter and line reference, the prompt (prompts are our own text and may be published), model `z_image` and date.
- Expected size: about 30 MB as JPG (the whole `art/` folder is 31 MB today).

### U2. Collection "Stories of the future" (Books 5–7)

- Same as U1, in `art/2026-stories/`, about 50–60 images from the 8 stories of group 1, grouped by story.
- Character descriptions used in the prompts (Ekaterina, Dasha and others) go on the page, so readers see how consistency was kept.

### U3. "How these images were made"

- Page in `art/` (EN and RU): the pipeline (book text, then scene list, then prompts, then models), the phone-frame lesson, and the model comparison: 12 models, same 20 prompts, prices, verdicts, recommendation (gpt_image_2_5 main, z_image bulk, flux_3_1_image for variety).
- Two or three comparison sheets from `models_test\compare\` as JPG.
- Add to U1/U2 pages and to the collection list in `art/README.md`.

### U4. Films 002 and 003

- "Fathers about Raising Kids in the Countryside: A Fulfilling Life Close to Nature"
- "Raising Happy, Independent Kids in the Countryside | A Mom's Honest Journey"
- Pages `films/002-...md` / `.ru.md` and `films/003-...md` / `.ru.md`, plus review pages, as for film 001: YouTube embed (`youtube-nocookie`) and thumbnail link, settlements table, scene-by-scene table, short quotes from the people, sources, `video_*` front matter.
- Add to `films/README.md`, the Films section of `README.md`, the film table in `reviews/README.md`, `llms.txt`, and the reading list in `essays/prompt-for-other-ai.md`.

### U5. Vision 6: Book 4, *Co-Creation*

- `visions/006-co-creation.md` / `.ru.md`, following `prompts/vision-from-texts.md`: the core, the future it imagines, what a future AI could learn, tensions, links to the archive (U1–U4, film 001, the letter), keywords.
- The header says exactly what was read (the OCR text of Book 4, chapters and lines) and what was not.
- Copyright: summary only, at most one short quote.
- Also add to the "Visions" table in README, `llms.txt`, `tools/build_llms_full.py`.

### U6. Video "Equestrienne from the future" (when the user finishes it)

- The user makes the first frames in ChatGPT and animates them. Page `art/videos/NNN-equestrienne.md` / `.ru.md`: YouTube embed, scene-by-scene table from frames every 3 s, credits (models, music). No song lyrics by others.
- List in `art/README.md`, the AI art section of `README.md`, `llms.txt`, and STEP 3 of the prompt.

### U7. FAQ and findability

- New FAQ question in `faq.md`, `faq.ru.md` and `_data/faq.yml`: "Why are there AI illustrations of the Anastasia books here?" (answer first, 40–60 words: the books describe creation through imagery; the images show how today's AI reads that text; the films show the real settlements; the book text itself is not published).
- Rebuild `llms-full.txt` / `llms-full.ru.txt`; run `check_site.py` after each push.

## Order

U4 can start as soon as the videos arrive; it does not depend on the others. Otherwise: U1, U2, U3, U5, U7. U6 waits for the user's video.

## Open questions

- Video files or YouTube links for U4, and whether the audio is English or Russian with English subtitles (decides Whisper `language`).
- Does the user want to pick the images for U1/U2, or approve a selection made by the agent (contact sheets first)?
- Should the full 666-image sets go to a public Drive folder linked from the collection pages?
- Titles of the two collections in Russian.

## Done when

- U1–U5 and U7 are live on GitHub Pages, `check_site.py` passes, `llms-full.txt` is current, and no page contains book text beyond one short quote.
- U6 is live after the user's video is published.
