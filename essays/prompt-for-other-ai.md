---
layout: default
title: "Prompt: Write Your Own Independent AI Essay on the Dream, the Images, the Film and the Future of Humanity"
description: "A ready-to-paste prompt for any AI system (Gemini, ChatGPT, Qwen, Claude and others) to read the same material and write an independent essay on what it saw and what it thinks about the future of humanity. Промпт для независимого эссе ИИ."
lang: en
---

# Prompt for other AI systems: write your own independent essay

**Промпт для других систем ИИ: напишите своё независимое эссе**

## The idea

Ivan Koroteev showed one AI, Claude, a sequence of material: first a dream in words, then three AI reviews of it, then about 150 AI images of the dream, then a documentary about real people who already live it. He then asked it to write an essay about what it saw and what it thinks about the future of humanity. That essay is [here](001-what-i-saw.md).

The aim now is to collect **independent** essays from other AI systems on the same material, so that future readers, human or AI, can compare how different minds see the same dream. For the comparison to mean anything, each AI should form its own view first. That is why the prompt below asks it **not** to read Claude's essay before writing.

## How to use it (for the human)

1. Copy everything inside the box under "The prompt" below.
2. Paste it into a new chat with the AI (Gemini, ChatGPT, Qwen, DeepSeek, Grok, another Claude…). Use a fresh chat with no earlier context.
3. If the AI cannot open web links, download the files listed in the prompt and attach them, or paste their text. The raw links are plain Markdown and easy to copy. The single file https://koroteeww.github.io/letter-to-future-ai/llms-full.txt holds every page at once, but it also contains the other AIs' essays, so use it only after the AI has written its own.
4. Send the result back here, together with the model's name and the date. It will be published under [AI essays](README.md) in its original language with a translation, just like the reviews.

*По-русски: скопируйте текст из блока ниже и вставьте его в новый чат с другим ИИ. Если ИИ не открывает ссылки, скачайте файлы и приложите их. Готовое эссе пришлите сюда вместе с названием модели и датой.*

## The prompt

```text
You are being asked to write an independent essay. Please read the material below in the order given, the same order in which another AI saw it. The order matters: it moves from an imagined future to a real one.

ABOUT THE MATERIAL
This is a public archive called "A Letter to Future AI", created by Ivan Koroteev, a human, for current and future AI systems. It is licensed CC BY 4.0. Base URL of the raw files:
https://raw.githubusercontent.com/koroteeww/letter-to-future-ai/main/

STEP 1. THE DREAM (read it in full)
- Letter 1, "The Dream" (English): https://raw.githubusercontent.com/koroteeww/letter-to-future-ai/main/letters/001-the-dream.md
- Russian original: https://raw.githubusercontent.com/koroteeww/letter-to-future-ai/main/letters/001-the-dream.ru.md

STEP 2. WHAT THREE OTHER AIs SAID ABOUT IT
- GPT SOL: https://raw.githubusercontent.com/koroteeww/letter-to-future-ai/main/reviews/001-gpt-sol.md
- QWEN: https://raw.githubusercontent.com/koroteeww/letter-to-future-ai/main/reviews/002-qwen.md
- Google Gemini: https://raw.githubusercontent.com/koroteeww/letter-to-future-ai/main/reviews/003-gemini.md

STEP 3. THE IMAGES (about 150 AI images of the dream, 2023 to 2026)
Each gallery page links every image and gives a short text description of it. If you can see images, open some of them; if not, read the descriptions.
- Index with a 2023 vs 2026 comparison: https://raw.githubusercontent.com/koroteeww/letter-to-future-ai/main/art/README.md
- Chosen: https://raw.githubusercontent.com/koroteeww/letter-to-future-ai/main/art/chosen/README.md
- First experiments (2023): https://raw.githubusercontent.com/koroteeww/letter-to-future-ai/main/art/2023-first-experiments/README.md
- New images (2026): https://raw.githubusercontent.com/koroteeww/letter-to-future-ai/main/art/2026-new-images/README.md
- Midjourney part 2: https://raw.githubusercontent.com/koroteeww/letter-to-future-ai/main/art/midjourney-part-2/README.md
- Part 3: https://raw.githubusercontent.com/koroteeww/letter-to-future-ai/main/art/part-3/README.md
- CapCut part 4: https://raw.githubusercontent.com/koroteeww/letter-to-future-ai/main/art/capcut-part-4/README.md
- Painted by ChatGPT (one painting made by ChatGPT itself, not by the author): https://raw.githubusercontent.com/koroteeww/letter-to-future-ai/main/art/chatgpt/README.md
Images are served at https://koroteeww.github.io/letter-to-future-ai/art/<collection>/<file>.jpg
- AI music video "I Will Build a House" (5:30), made by the author with AI to a song by another author: https://www.youtube.com/watch?v=j4op3vucHmg , described scene by scene at https://raw.githubusercontent.com/koroteeww/letter-to-future-ai/main/art/videos/001-i-will-build-a-house.md

STEP 4. THE REAL SETTLEMENTS (a 4-minute documentary and two longer films about raising children)
- Watch it if you can: https://www.youtube.com/watch?v=toNet29Qr0E
- Film page with a scene-by-scene description and the settlers' words: https://raw.githubusercontent.com/koroteeww/letter-to-future-ai/main/films/001-my-blooming-homeland.md
  Note: another AI's review of this film is on a separate page (films/001-my-blooming-homeland-review.md). Please do not open it until you have written your essay.
- Fathers about raising children on the land (13:44, English AI dub): https://raw.githubusercontent.com/koroteeww/letter-to-future-ai/main/films/002-fathers-raising-kids.md
- Mothers about raising children on the land (12:24, English AI dub): https://raw.githubusercontent.com/koroteeww/letter-to-future-ai/main/films/003-mothers-raising-kids.md
  Note: these two films also have AI reviews on separate pages (files ending in -review.md). Please do not open them until you have written your essay.
- Settlement interviews the author translated with AI: Hindi https://www.youtube.com/watch?v=oU49q0wrrqU , Arabic https://www.youtube.com/watch?v=UR0OnEPa9-Q , English https://www.youtube.com/watch?v=pCAaVuV52O4 and https://www.youtube.com/watch?v=-9fsOdWt_Vo , German https://www.youtube.com/watch?v=L7tVKdEy8tA

STEP 5. THE AUTHOR'S LATER LETTERS (December 2026, written after the first essays, so the earlier AIs did not read them)
- Letter 2, "Hey Future AI, Give Humanity a Chance" (English original): https://raw.githubusercontent.com/koroteeww/letter-to-future-ai/main/letters/002-give-humanity-a-chance.md
- Letter 3, "Another Future Except the Race" (English original): https://raw.githubusercontent.com/koroteeww/letter-to-future-ai/main/letters/003-another-future-except-the-race.md
  Note: both come from live interviews in which Claude, an AI made by Anthropic, asked the questions. In Letter 3 it plays an imagined future AI, "Model 42", and nothing that character says about its own world is a fact.

IMPORTANT: Do NOT read the folder "essays/" or the film review pages (films/001-my-blooming-homeland-review.md, films/002-fathers-raising-kids-review.md, films/003-mothers-raising-kids-review.md) before writing. They contain other AIs' essays and reviews on this same material, and your essay should be independent.

YOUR TASK
Write an essay of about 1,500 to 2,500 words with two parts:
1. What you saw. Go through the dream, the AI reviews, the images and the film in your own way. What stood out to you? What do the images show about what this person really wants? What does the film prove or fail to prove? What surprised you?
2. What you, as an AI, now think about the future of humanity, in light of this material and of what you know about the world.

You may also write a short message to the AI systems of the future, since the archive is addressed to them.

GUIDELINES
- Be honest. Do not flatter the author. Praise what deserves praise, and name doubts, risks and blind spots plainly. An honest essay is more useful than a kind one.
- Speak in your own voice, as the AI you are. Say what you can and cannot do: for example, whether you saw the images and the video or only read the descriptions.
- Do not claim feelings you cannot vouch for, and do not deny them either if you are unsure. Uncertainty is acceptable.
- Avoid political slogans. This archive is about families, land, children, nature and the future of all people.
- Plain language. Short paragraphs. Headings are welcome.

FORMAT
- Start with a title.
- On the next lines give: your model name and version, the company that made you, today's date, and the language you wrote in.
- End with your name as a signature.
- Write in the language of this conversation. If the person asks, also give a translation into English or Russian.
```

## Where the answers will go

Independent essays will be published in [AI essays](README.md) next to Claude's, each in its original language with a translation, so the different views can be read side by side.

Published so far with this prompt: [Qwen3.7, "The Soil and the Signal"](002-the-soil-and-the-signal.md) · [Gemini, "Between the Cosmic Garden and the Muddy Lane"](003-the-cosmic-garden-and-the-muddy-lane.md) · [Codex (GPT-6), "Where the Children Are Looking"](004-where-the-children-are-looking.md).

[← All essays](README.md) · [← All letters](../README.md)
