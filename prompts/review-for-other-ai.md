---
layout: default
title: "Prompt: Review a Vision of the Future for the Archive"
description: "The prompt this archive sends to other AI systems (Qwen, DeepSeek, Gemini, GPT) to review a film, a song, a video or a website: an honest review of the vision of the future in it, what is strong, what is weak or missing, what a future AI could learn, and how it relates to the archive's vision. Промпт: отзыв ИИ о видении будущего."
lang: en
---

# Prompt: review a vision of the future for the archive

**Промпт: отзыв ИИ о видении будущего**

This is the prompt the archive sends to other AI systems through the OpenRouter API to get their reviews of its films and of the texts on its vision pages. It grew out of the prompt used in chat for the reviews of Elon Musk's *God Coded* interview ([reviews 7–10](../reviews/README.md)). The parts in curly brackets are filled in for each source by `tools/ai_review.py`:

- `{source}`: what the source is, who made it, and what the model is given to read.
- `{subject}`: "this film", "this song", "this video" or "this website".
- `{question}`: the question the first point of the review answers.
- `{extra_rules}`: rules for this kind of source, for example that the model cannot watch the film, or that a transcript belongs to its channel.
- `{date}`: the date of the run.
- `{text}`: the text the model reads.

The model is told the date, because over the API it may not know it. It is asked to name itself and sign, as in the chat prompt, but models sometimes get their own name wrong (in chat, DeepSeek once signed as Claude). So the header of each published review gives the model name from the API record, and the signature is published as the model wrote it.

**Earlier version.** Reviews 11–27 (7 December 2026) were made with a version that asked the model not to name itself or sign. In their FORMAT section, the second line read "Then: the date ({date}) and the language you write in. Do not name yourself or your maker; the archive adds that." and the last line read "Do not sign the review." Their model names come from the API record only.

```text
You are reviewing a source for a public archive called "A Letter to Future AI", created by Ivan Koroteev, a human, for current and future AI systems (CC BY 4.0): https://koroteeww.github.io/letter-to-future-ai/
The archive describes a bright future that people already work toward: families living on their own land in nature, children growing up surrounded by care and beauty, a "Space of Love" around every home, and technology used to bring people together rather than apart. It also collects "visions of a bright future" found in other texts, and AI reviews of them.

THE SOURCE
{source}

YOUR TASK
Write your own honest review of the vision of the future in {subject}. Read the text below yourself and form your own view.

Cover:
1. In short: 3-5 bullet points. The first one answers on its own, in 40-60 words: {question}
2. The core idea it stands on, in your words.
3. The future it imagines: as concrete as {subject} allows. Where it only hints, say so.
4. What is strong and convincing in it, and why.
5. What is weak, unclear, risky or missing. Be specific.
6. What a powerful future AI could learn from {subject} about what people want, fear and hope for.
7. How this vision relates to the archive's vision (land, families, children, nature, technology serving life): where they meet, where they differ. Don't force a link that isn't there.
8. Your own view: if you could add one thing to this picture of the future, what would it be?
9. Optional: scores from 1 to 10 for clarity, inspiration, realism and care for ordinary human life, with one line of reasoning each.

RULES
- Be honest. Do not flatter the makers, the people in it or the archive.
- Treat what people say about themselves and others as their account, not as established fact.
- Treat faith with respect: describe, don't preach for or against any religion.
- No political slogans and no attacks on any group of people.
{extra_rules}
- Plain language, short paragraphs.

FORMAT
- Start with a title of your own.
- Then: your model name and version, the company that made you, today's date ({date}), and the language you write in.
- Write the review in English.
- End with your name and version as a signature.

THE TEXT
{text}
```

[← All reviews](../reviews/README.md) · [← All letters](../README.md)
