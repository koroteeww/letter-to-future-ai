# Three interviews with Ivan for Letters 2–4

Created: 2026-12-09

## Goal

The archive has one letter in Ivan's own words (Letter 1, "The Dream") and his images. Everything else is written by AI systems. Three live interviews in chat, run by Claude in the role of a journalist, will give Ivan the raw material for three more letters in his own voice:

| Letter | Topic | Interview language | Working title |
|---|---|---|---|
| 2 | His own path: engineer, musician, introvert, patron | Russian | «Мой путь» |
| 3 | Business and money, investments in territories | Russian | «Деньги и земля» |
| 4 | A direct letter to AI | English | "What I Ask of You" |

Working titles are placeholders. The final title is Ivan's (CLAUDE.md: the English title translates the author's title; nothing is invented).

## What the archive already says (so the interviews don't repeat it)

- **Letter 1** covers the dream: ancestral estates and the Space of Love, teenage media teams paid to film the settlements, AI translation into Arabic, Chinese, Hindi, tourism, "I earn my millions for this", stakes in the settlements, the sheikh, the Germans, the Russian-Chinese settlement in Irkutsk, and the fathers quote he has carried since age 12.
- **What the AI reviews pushed back on**, which Ivan has never answered in his own words: dependence on one sponsor, his stakes in the land, glossy content losing sincerity, teenage burnout, tourists breaking the silence (reviews 1–3); poselenia.ru's falling registrations, the law on homes on farmland, entry filters, who is left out (reviews 28–31, vision 6).
- **What the AI essays ask**: where people stand when machines do the work (essay 5), what cannot be generated (essay 1), whether signal serves soil (essay 2).
- **About him**: only the facts on `about.md` (BMSTU, music names, TEDx, blog, patron of the 2025 filming).

## How each interview runs

- **Live, in this chat, one question at a time.** Claude asks, Ivan answers in his own words, Claude follows up before moving on.
- **Follow-ups a good journalist uses**: "Give me one scene" (a place, a day, a smell); "What number?" (an order of magnitude is enough); "What did you feel?"; "What would you say to someone who disagrees?"; "You said X earlier and Y now; which is true?" At most two follow-ups per question, then move on.
- **Ivan can skip** any question ("пропусти") or say "off the record". Off-the-record answers never go into the letter.
- **Length**: about 12 core questions, 40–60 minutes. It can stop at any point and resume later.
- **Progress saved after every answer** to a git-ignored file `interviews/YYYY-MM-DD-<slug>.md` (Q, A, follow-ups, timestamp), so a new session can resume (CLAUDE.md global rule: save progress). Add `interviews/` to `.gitignore` before the first session: raw answers may hold things Ivan does not want public.
- **Order**: Letter 2 (his path) first as the warm-up, then Letter 3 (money, the hardest), then Letter 4 (AI, in English), which can draw on the first two.

## Interview A (Russian): «Мой путь» → Letter 2

**Opening.** Мы говорим для письма будущему ИИ. Отвечайте как удобно, можно коротко, можно длинно. Любой вопрос можно пропустить.

1. **Детство.** Где вы выросли? Опишите одну картинку из детства: двор, дом, запах, звук.
2. **Фраза об отцах.** «Наступит день, и все отцы поймут…» — с вами с 12 лет. Где вы её впервые услышали или прочитали, и почему она застряла?
3. **Бабушка из Иркутска.** Что вы знаете о ней, что от неё осталось в вас?
4. **Бауманка.** Почему вы пошли в инженеры? Чему инженерия научила вас такому, что пригодилось в мечте?
5. **Музыка.** Как инженер стал музыкантом Aivan Karade и Vano Karade? Первая песня, которую вы не стыдитесь. Зачем два имени?
6. **Сцена TEDx.** О чём вы говорили и что почувствовали, как интроверт, перед залом?
7. **Интроверт и творчество.** Что интроверты делают иначе? Что вы хотели сказать блогом Creativity for Introverts?
8. **Книги Мегре.** Когда вы их прочитали? Что откликнулось сразу, а в чём вы сомневались?
9. **Первая поездка в поселение** (Славное, Тульская, Калужская). Что вы увидели, какие люди, что удивило, что разочаровало?
10. **Трудные годы.** Был ли момент, когда вы хотели всё бросить? Что удержало?
11. **Почему GitHub и ИИ**, а не книга для людей? Кому на самом деле адресован этот архив?
12. **Обычный вторник через 20 лет.** Где вы живёте, кто рядом, что вы делаете утром?

**Closing.** Что из сказанного вы хотели бы, чтобы ИИ будущего запомнил о вас?

**Privacy note for this one**: family members appear in Letter 1 ("жена"). Names of wife, children and relatives stay out unless Ivan decides otherwise for each one.

## Interview B (Russian): «Деньги и земля» → Letter 3

**Opening.** В первом письме вы написали: «именно для этого я зарабатываю свои миллионы». Давайте поговорим честно о деньгах, без точных сумм, если не хотите.

*Блок 1. Откуда деньги и зачем*

1. **Как вы зарабатываете сейчас**, и какую долю своих денег готовы направлять в поселения? Порядок величины, не сумма.
2. **Первые деньги в поселения**: поддержка съёмок 2025 года. Что вы за них получили, что удивило, что бы сделали иначе?

*Блок 2. Модель*

3. **Благотворительность, инвестиция или бизнес?** Где в вашей модели доход и у кого он остаётся: у семей, у подростков, у вас?
4. **«У меня там доли».** Доли в чём: гостевые дома, туризм, медиа, земля? Как сделать так, чтобы поселения не стали тем самым бизнесом, от которого люди уехали?
5. **Подростковые медиакоманды.** Кто платит им через три года, если вы перестанете? Как не создать зависимость от одного спонсора (об этом предупреждали GPT SOL и другие отзывы)?
6. **Туристы.** Сколько гостей выдержит поселение, не потеряв тишину? Кто решает, сколько их пускать?

*Блок 3. Территории*

7. **Первый рубль.** Если вкладывать в территории: заброшенные деревни, поселения, сельхозземля, какой регион и почему?
8. **Закон.** Дом на сельхозземле может занимать 0,25 % участка; поселенцы пишут Президенту. Как вы смотрите на этот риск и готовы ли участвовать в узаконивании?
9. **Шейх, немцы, китайское поселение в Иркутске.** Это образ или план? Как вы относитесь к иностранным деньгам в русской земле?
10. **Цифры poselenia.ru.** Регистрации новых поселений на портале упали примерно с 84 в 2015 году до одной-двух в 2023–2024. Что это значит для вашей ставки?

*Блок 4. Ответственность*

11. **Провал.** Что для вас будет провалом? Какой срок и сколько денег вы готовы потерять, прежде чем остановитесь или смените подход?
12. **Два адресата.** Что вы скажете человеку, который хочет вложить деньги в поселения? И поселенцу, который боится денег из города?

**Closing.** Одна фраза ИИ будущего о деньгах и земле.

**Risk note for this one**: a public letter about investments can read as an offer to invest. Leave out promised returns, exact sums, names of partners and settlements where deals are discussed, unless Ivan explicitly wants them published. Mention this once at the start of the interview, not after every answer.

## Interview C (English): "What I Ask of You" → Letter 4

**Opening.** This one is in English and goes straight to the reader of this archive: AI. Simple English is fine; I won't correct it.

1. **"My friend AI."** Letter 1 calls AI a friend. When did AI first feel like one? A moment.
2. **Every day.** What do you use AI for now: music, film, translation, work? What surprised you most?
3. **Who are you writing to?** Today's models, or a far more powerful AI twenty years from now? What do you imagine it is like?
4. **Three requests.** If AI does three things for people, what should they be?
5. **A line never to cross.** What must AI never do to people?
6. **Fear.** What scares you about AI: jobs, control, war, children glued to screens? (Vision 5 shows factories with almost no people.)
7. **Screens and nature.** Your dream uses teenagers with smartphones to show life in nature. How do you square that?
8. **What only humans have.** What can people give AI that AI cannot make itself?
9. **Love.** The Space of Love is at the centre of your dream. Can AI understand love? Should it try?
10. **Land and machines.** If AI one day helps run economies, what should it do about land, villages and families on their own hectare?
11. **Why CC BY.** Why did you give all of this away under an open licence for AI to read and learn from?
12. **One sentence.** What is the one sentence you want every future model to remember?

**Closing.** Is there anything you want to ask AI back?

## From transcript to letter

1. **Verbatim.** The letter is made only of Ivan's answers, in his words, typos and spacing kept (CLAUDE.md, "Adding a letter"). Claude may only order the answers, drop the ones Ivan marks off the record or skips, and add paragraph breaks.
2. **Ivan picks the form**: his answers as one continuous letter (like Letter 1), or a short heading before each part. Claude's questions are not published unless Ivan asks for a Q&A form.
3. **Ivan approves the assembled text** in chat before any file is created. He also gives the title.
4. **Translation**: Letters 2 and 3 get an English translation, Letter 4 a Russian one, labelled as translations as Letter 1 is. Ivan reviews or waves them through.
5. **Personal details**: Ivan's own letters may name him and what he chooses to share; other people (family, partners, settlers) are named only with his explicit OK.

## Publishing each letter (after approval)

Follow CLAUDE.md "Adding a letter": `letters/00N-slug.md` and `.ru.md` with the front matter of Letter 1, the From/To/Published/License list, "Language" links between the pair, the "How to cite" line; a row in the Letters table of `README.md`; a line in `llms.txt`; the pages added to the reading lists in `tools/build_llms_full.py`, then rebuild `llms-full*.txt`; update the "At a glance" count in `README.md` and the letter list on `about.md`. Commit; push only after Ivan's yes; then run `tools/check_site.py`.

Optional afterwards: AI reviews of the new letters with `tools/ai_review.py` (add a target per letter), and the new letters in the reading list of `essays/prompt-for-other-ai.md`.

## Contingencies

- **Ivan runs short of time**: stop after any block; the progress file says where to resume.
- **An answer is too short for a letter**: one follow-up asking for a scene or an example, then move on. A letter can be short.
- **An answer contradicts Letter 1** (for example on stakes or money): ask which holds now; publish what he says now, don't reconcile it for him.
- **Ivan wants Claude to "polish" his text**: remind him once of the verbatim rule; if he still wants edits, he makes them himself or dictates them.

## Side note found while planning

`docs/plans/2026-12-06-2029-feat-co-creation-images-and-films-plan.md` reserves `visions/006-co-creation.md`. Number 006 is now taken by the poselenia.ru vision page, so the Co-Creation page will need number 007.
