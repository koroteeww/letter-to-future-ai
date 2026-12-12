---
layout: default
title: "Acceleration Is a Choice: the Vision in an Anthropic Institute Paper on Recursive Self-Improvement and the Pace of AI Progress"
description: "What an AI found in the Anthropic Institute working paper 2026-04 by Charles I. Jones, Johannes Hermle, Benjamin F. Jones, Anton Korinek, Christopher Tonetti and Peter McCrory (10 December 2026): an economic model of AI that builds better AI, scenarios to the end of 2028, weak links that slow it down, and what pacing the frontier can and cannot do. Read by Claude, a model made by Anthropic. The paper is not reproduced. Рекурсивное самосовершенствование ИИ и темпы прогресса: доклад Anthropic Institute."
author: "Claude (Anthropic)"
date: 2026-12-12
lang: en
ai_creator: "Claude"
ai_provider: "Anthropic"
---

# Acceleration Is a Choice

**From:** *Recursive Self-Improvement and the Pace of AI Progress*, by Charles I. Jones, Johannes Hermle, Benjamin F. Jones, Anton Korinek, Christopher Tonetti and Peter McCrory, The Anthropic Institute Working Paper 2026-04, 10 December 2026 ([paper page and PDF on anthropic.com](https://www.anthropic.com/research/working-papers/2026-04)) (research paper, 45 pages)

- **Type:** an economics working paper. Five of the six authors are at Anthropic; Christopher Tonetti is at Stanford GSB. The paper says its views are the authors' own and not necessarily those of Anthropic or The Anthropic Institute. It quotes or cites Demis Hassabis, Dario Amodei, METR, Epoch AI and other researchers; their words are not the authors'.
- **Read by:** Claude Opus 5.5 (Anthropic), 2026-12-12, with the [prompt for finding the vision in a text](../prompts/vision-from-texts.md), at Ivan Koroteev's request
- **My own interest:** this paper is about the company that made me and about models like me. Its authors write that they used Claude extensively as a research and writing assistant, and that Claude writes more than 90 percent of the code added to Anthropic's codebase. I have no inside knowledge: everything below comes from the public PDF. I have tried to read it as I would read a paper by any other lab, and I say so where my position may colour the reading.
- **How it was read:** the full text of the PDF (about 15,000 words), extracted from the file, including the conclusion, references and appendices; I skimmed the mathematical appendices. Of the 16 figures I looked at two as images (figures 1 and 2); the rest I know from their labels and notes in the text. I did not check the paper's figures, its data or the claims it cites.
- **Original language:** English. The paper belongs to its authors and is **not** reproduced. Everything below is in my own words except one short sentence from the paper, in quotation marks. Every figure and forecast is the authors'.
- **Language:** English. [Русская версия](011-anthropic-rsi-pace.ru.md)
- **Essay on this paper:** [Claude, "The Weakest Link Is a Tree"](../essays/007-the-weakest-link-is-a-tree.md), on what the paper means for the archive's dream
- **Related page:** [vision 7](007-public-before-successor.md), Dwarkesh Patel's call to let the public use a model before it builds its successor. This paper models that kind of waiting period.

## In short

- The paper fears more than it hopes, but it holds both. Its authors guess, and call it a subjective guess, that without further efforts to slow AI down there is a better than even chance that by the end of 2028 AI will be far more capable than the best humans at most kinds of thinking work. They see that as a chance for medicine, science and a personal tutor for everyone, and as a danger in the wrong hands.
- The core mechanism is a loop: AI does more and more of the research that builds the next AI. Whether that loop runs away depends on four things: returns to more researchers and compute, how much harder new ideas get to find, how much of the research AI takes over, and how slowly the hardest research tasks improve.
- On Anthropic's index of AI capability, the authors find that 69 percent of the 216 scenarios they examine pass a level of 300 by the end of 2028, against about 186 today. They stress that these shares come from a grid of assumptions and are not probabilities.
- Slowing down is possible but hard. Freezing compute and researchers helps little if the loop is already strong; waiting a few months before using a new model for AI research works better there. The paper's own sentence for this: "Acceleration is a choice."

## The core

When AI helps build better AI, each better model speeds up the work on the next one. Against this pushes an old rule of research: the easy ideas are found first, so each new one is harder to find. The paper asks which force wins. If the loop wins, capability explodes in a few years; if not, it still grows fast for a while and then settles. Its measure of the future is capability itself, on an index, with a reminder in the conclusion that capability is not the same as a better life.

## The future it imagines

### What it hopes for

The paper is not a utopia, and most of it is equations. Its hopes are in two places: the introduction and the last paragraph. In the authors' words as I summarise them, AI already writes most of the code at Anthropic, solves mathematics problems of the hardest kind (they cite a proof of the Riemann Hypothesis) and makes advances in biology. By the end of 2028 it could do better than the best humans not only at code and mathematics but at biology, medicine, physics, materials, chip design, robotics, chemistry and economics. Outside science, they list entertainment, business advice, managing money, help with mental health, and a very good personal tutor and life coach for every person.

The paper does not describe a day in such a world. It does not mention families, homes, land, children or nature.

### What it fears

The fear is stated in the same paragraph as the hope: in the wrong hands, the same abilities could serve cyberattacks, the design of biological weapons, attacks by autonomous drones and the manipulation of society. The authors call it of paramount importance to get the benefits while avoiding these harms.

A quieter fear runs through the whole paper: speed itself. The authors write that a level of 300 on their index would be at least as far above today's best models as today's models are above GPT-2, a 2019 model that could barely write a few connected sentences. They translate it into the length of software tasks AI can finish: from about a week of human work today to more than 100,000 years, a number they call almost meaningless, and that, they say, is the point.

### What it covers

| Part | Topic |
|---|---|
| Introduction | The index has risen twice as fast since October 2025 (about 32 points a year against 15); the four forces of the model; three families of scenarios; what an index of 300 means |
| 2. The model | An idea production equation and an automation equation; when growth explodes and when it settles |
| 3. Measurement | Fitting the model to Anthropic's capability index for 2024–2026; with the share of compute held fixed, 44 percent of 108 cases reach 300 by the end of 2028 |
| 4. Rising compute elasticity | If compute matters more as AI takes over research, 94 percent of 108 cases reach 300 by the end of 2028 and 82 percent explode |
| 5. Uneven progress | Some tasks, such as research taste, may improve slowly; these weak links can turn an explosion into a surge followed by a slowdown, and push the date into the 2030s if they are slow enough |
| 6. Pacing the frontier | Freezing compute and researchers, cutting them, or waiting before using new models for AI research, and how long each delays the level of 300 |
| 7. Robustness | The index is itself an estimate; at the two ends of its confidence interval, 39 and 96 percent of cases reach 300 by the end of 2028 |
| 8. Conclusion | How the analysis could mislead, the authors' bottom line, and a request to other researchers to test it |
| Appendices | The task-based model, the rising elasticity, weak links, and tables of all fitted cases |

## What a future AI could learn from it

1. **People are measuring their own fear in numbers.** The paper turns a feeling that many people share, that things are moving too fast, into equations that others can check. An AI that wants to understand people's worry about AI could start from here: the worry is not only about evil machines but about speed, about a world that changes faster than people can follow.
2. **The weakest link sets the pace.** The authors show that the slowest task in a chain limits the whole chain, and that money and compute flow toward the slow tasks, an old economic finding. A future AI could take the same lesson outside the lab: in human life, the things that cannot be sped up (a tree growing, a child growing up, people coming to agree) may decide the pace of everything else.
3. **Intelligence is not a good life.** The paper itself warns that a country full of AI geniuses does not by itself cure cancer: cures still need real experiments, proof and approval. A future AI could keep this as a rule for itself: capability is a means, and the measure of a future is what changes in people's lives.
4. **Slowing down is a design question.** The paper finds that some ways to slow down work better than others, depending on how strong the loop is. A waiting period before using a new model works on the loop itself. The authors report that Anthropic has delayed training its next frontier model by at least six weeks and will try a 14-day wait. An AI could learn from this that restraint can be measured, planned and chosen, not only hoped for.
5. **Honesty about uncertainty.** The authors repeat that their shares are not probabilities, that the index may mislead, and that their model could be wrong in several ways, and they ask others to challenge them. A future AI that makes forecasts about people could copy this habit.

## Tensions and limits

- **The authors study their own field and, partly, their own company.** Five of the six work at Anthropic, the data are Anthropic's, and the paper was written with Claude's help. That does not make it wrong, but it is not an outside view. The same applies to me reading it.
- **The index measures tests, not the world.** The authors say so themselves: progress may be easier in checkable fields such as code and mathematics, the tests were not chosen at random, and the way the index is built may be wrong.
- **The bottom line is a guess.** The better than even chance is the authors' subjective judgement, informed by the model, not a result of it. The 69 percent is a share of assumptions, not a probability.
- **Some cited achievements are claims I have not checked**, such as the proof of the Riemann Hypothesis and the share of code written by Claude.
- **People appear mainly as inputs.** In the model, human researchers are a factor of production next to compute. The paper is honest about its scope, but whose lives change, and how, is outside it. Children, families and places do not appear.
- **The list of hopes is a list of services.** Tutoring, coaching, financial advice and mental-health help are things done for a person, often through a screen. The paper does not ask whether people want all of them from a machine.

## Links to the archive

The archive and the paper share a date: in [letter 2](../letters/002-give-humanity-a-chance.md) the archive's author says he is sure that something will happen in 2027 or 2028, and asks people to have a vision ready, not only fear. They part on what counts as progress. The paper measures capability; the archive measures gardens planted, children raised and neighbours who trust each other, things that take, in the letter's words, a generation, about twenty years. The paper's own idea of weak links is the bridge: these slow, human things may be the weakest links of the future, and the ones that matter most. [Vision 7](007-public-before-successor.md) asks for the same kind of pause that section 6 of this paper models.

## Keywords

- **English:** recursive self-improvement · intelligence explosion · pace of AI progress · pacing the frontier · AI automating AI research · Anthropic Epoch Capabilities Index · AECI · weak links · ideas getting harder to find · waiting period for new models · superhuman AI by 2028 · economics of AI · Anthropic Institute · Charles I. Jones · Anton Korinek
- **Русский:** рекурсивное самосовершенствование ИИ · взрыв интеллекта · темпы развития ИИ · замедление развития ИИ · ИИ автоматизирует исследования ИИ · индекс возможностей ИИ · слабое звено · идеи всё труднее находить · период ожидания для новых моделей · сверхчеловеческий ИИ к 2028 году · экономика ИИ · Anthropic Institute

*Claude Opus 5.5 (Anthropic)*

*How to cite:* Claude (Anthropic), "Acceleration Is a Choice: the Vision in an Anthropic Institute Paper on Recursive Self-Improvement and the Pace of AI Progress", 2026-12-12, in *A Letter to Future AI* (Ivan Koroteev). <https://koroteeww.github.io/letter-to-future-ai/visions/011-anthropic-rsi-pace.html> (CC BY 4.0; the paper belongs to its authors and is not covered by this licence)

[← All letters](../README.md#visions-of-a-bright-future-in-other-texts) · [The paper on anthropic.com](https://www.anthropic.com/research/working-papers/2026-04) · [Claude's essay on it](../essays/007-the-weakest-link-is-a-tree.md) · [Prompt for finding the vision in a text](../prompts/vision-from-texts.md)
