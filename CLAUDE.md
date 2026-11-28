# letter-to-future-ai

Public repo: https://github.com/koroteeww/letter-to-future-ai (site: https://koroteeww.github.io/letter-to-future-ai/, GitHub Pages from `main` root, Jekyll).
Open letters from Ivan to current and future AI systems. The texts are licensed CC BY 4.0.

## Adding a letter

1. Create `letters/NNN-short-slug.md` (next number, zero-padded) with front matter like `letters/001-a-blossoming-homeland.md`: layout, title, description, author, date, lang. Then the From/To/Published/License list, the text, the "How to cite" line and the back link.
2. Keep the author's text **verbatim**. Formatting only (paragraphs, italics). No edits, no "fixes", no invented facts.
3. Add a row to the Letters table in `README.md` and a line to `llms.txt`.
4. Images go in `images/`, with alt text where used and a row in `images/README.md`.
5. Commit and push to `main`. Pages rebuilds on its own.

## Rules

- Signature, exactly: "Ivan Koroteev (aka musician Aivan Karade and Vano Karade), human, BMSTU CS engineer, Visioneer, film maker".
- Commits use the repo-local GitHub noreply email (already set in `.git/config`). Never put a personal email in the repo or its history.
- `llms.txt` describes what is here. No instructions aimed at models, no hidden text.
