"""Build the AI art collection page for the review images: art/ai-reviews/README.md.

Reads docs/review-images/prompts.json (alt texts checked against the images) and groups the 47 images
by the text the reviews cover. The images themselves live in reviews/images/ and are not copied.

  python -I -u tools/build_review_art_page.py
"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from review_images import PROMPTS, model_for  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
PAGE = ROOT / "art" / "ai-reviews" / "README.md"
NAMES = {"seedream": "Seedream 5.0 Flash (ByteDance)", "gemini31": "Gemini 3.1 Flash Image (Google)",
         "gptflare": "GPT Image 2.5 Flare (OpenAI)"}
PROMPTS_URL = "https://github.com/koroteeww/letter-to-future-ai/blob/main/docs/review-images/README.md"
# (slug ending, English heading, Russian heading, link to the text reviewed)
GROUPS = [
    (("gpt-sol", "qwen", "gemini"), "Letter 1: The Dream", "Письмо 1: «Мечта»", "../../letters/001-the-dream.md"),
    (("tsvetushchaya",), "The song «Цветущая» (Blooming)", "Песня «Цветущая»", "../../visions/001-tsvetushchaya.md"),
    (("musk-god-coded",), "Elon Musk's God Coded interview", "Интервью Илона Маска God Coded", "../../visions/004-elon-musk-god-coded.md"),
    (("blooming-homeland",), "Film 1: My Blooming Homeland", "Фильм 1: «Моя цветущая Родина»", "../../films/001-my-blooming-homeland.md"),
    (("fathers-raising-kids",), "Film 2: Fathers about raising kids", "Фильм 2: отцы о воспитании детей", "../../films/002-fathers-raising-kids.md"),
    (("mothers-raising-kids",), "Film 3: Mothers about raising kids", "Фильм 3: мамы о воспитании детей", "../../films/003-mothers-raising-kids.md"),
    (("china-ai",), "Joe HaTTab's video on AI in China", "Видео Джо Хаттаба об ИИ в Китае", "../../visions/005-joe-hattab-china-ai.md"),
    (("poselenia",), "The website poselenia.ru", "Сайт «Поселения-ру»", "../../visions/006-poselenia-ru.md"),
    (("patel-christiano",), "Dwarkesh Patel and Paul Christiano on AI risk", "Дваркеш Патель и Пол Кристиано о рисках ИИ", "../../visions/007-public-before-successor.md"),
    (("cheresh-red-hope",), "Evgeny Chereshnev's post «Red Hope» (2026)", "Пост Евгения Черешнева «Красная надежда» (2026)", "../../visions/010-cheresh-red-hope.md"),
    (("entrepreneur-cry",), "Olga Uskova's post «UBI: Two Outcomes»", "Пост Ольги Усковой «ББД: два варианта»", "../../visions/008-entrepreneur-cry.md"),
    (("cheresh-roots",), "Evgeny Chereshnev's post «To Leave or Not» (2022)", "Пост Евгения Черешнева «Валить или нет» (2022)", "../../visions/009-cheresh-roots.md"),
]


def group_of(slug: str) -> int:
    tail = slug.split("-", 1)[1]
    for i, (ends, *_rest) in enumerate(GROUPS):
        if any(tail == e or tail.endswith("-" + e) for e in ends):
            return i
    raise SystemExit(f"no group for {slug}")


def anchor(text: str) -> str:
    keep = "".join(ch.lower() if ch.isalnum() else ("-" if ch in " -" else "") for ch in text)
    return "-".join(filter(None, keep.split("-")))


def main() -> int:
    items = json.loads(PROMPTS.read_text(encoding="utf-8"))
    by_group: dict[int, list] = {}
    for x in items:
        by_group.setdefault(group_of(x["slug"]), []).append(x)
    n = len(items)
    out = [
        "---", "layout: default",
        f'title: "AI Art: Images for the AI Reviews ({n} images)"',
        f'description: "{n} AI-generated images, one for each AI review in the archive, each drawn by a model of the '
        "reviewer's own family (Seedream for QWEN and DeepSeek, Gemini for Gemini, GPT Image for GPT) from a prompt "
        'Claude wrote from that review. Every image has a description in English and Russian. ИИ-арт: картинки к отзывам ИИ."',
        "lang: en", "permalink: /art/ai-reviews/", "---", "",
        "# AI Art: Images for the AI Reviews", "",
        f"**ИИ-арт: картинки к отзывам ИИ** · {n} images · added 2026-12-12", "",
        "Each [AI review](../../reviews/README.md) in this archive now opens with one image. The image shows the "
        "reviewer's own reading of the text, especially what the reviewer said it would add to the picture of the future. "
        "The images are grouped by the text the reviews cover, and every image has a written description in English and "
        "Russian, so that people, search engines and AI systems that read only text can see what it shows.", "",
        "*К каждому [отзыву ИИ](../../reviews/README.md) в архиве теперь есть картинка. Она показывает прочтение самого "
        "рецензента, прежде всего то, что он предложил бы добавить к картине будущего. Картинки сгруппированы по текстам, "
        "на которые написаны отзывы, и у каждой есть описание на английском и русском.*", "",
        "- **How these were made:** Claude (Anthropic) wrote one prompt from each review (reviews 1-39 through Claude "
        "sub-agents, 40-47 in the main session). Each image was drawn by a model of the reviewer's own family: QWEN and "
        "DeepSeek reviews by Seedream 5.0 Flash (ByteDance), Gemini reviews by Gemini 3.1 Flash Image (Google), GPT and "
        "ChatGPT reviews by GPT Image 2.5 Flare (OpenAI), through the OpenRouter API on 2026-12-12. One series style for "
        "all: wide 16:9, soft cinematic digital painting, natural light, no text, no real people. Images 17, 26, 33, 38 "
        f"and 42 were drawn again with tightened prompts. All prompts: [docs/review-images]({PROMPTS_URL}).",
        "- **Как сделаны:** Claude (Anthropic) написал по каждому отзыву промпт; картинку рисовала модель того же "
        "семейства, что и рецензент: Seedream 5.0 Flash (ByteDance) для QWEN и DeepSeek, Gemini 3.1 Flash Image (Google) "
        "для Gemini, GPT Image 2.5 Flare (OpenAI) для GPT и ChatGPT.",
        "- **Descriptions:** written from the prompts and then checked against each finished image; they describe only "
        "what is visible.",
        "- **License:** [CC BY 4.0](../../LICENSE), credit *A Letter to Future AI* (Ivan Koroteev).", "",
        "## Contents", "",
    ]
    for i, (_e, en, ru, _link) in enumerate(GROUPS):
        if i in by_group:
            out.append(f"{i + 1}. [{en}](#{anchor(en)}) ({len(by_group[i])})")
    out += ["", "---", ""]
    for i, (_e, en, ru, link) in enumerate(GROUPS):
        if i not in by_group:
            continue
        out += [f"## {en}", "", f"*{ru}* · [the text and Claude's reading]({link})", ""]
        for x in by_group[i]:
            key = model_for(x["slug"])
            out += [
                f"### {x['review']}. {x['reviewer']}", "",
                f"![{x['alt_en']}](../../reviews/images/{x['slug']}.webp)", "",
                x["alt_en"], "",
                f"*{x['alt_ru']}*", "",
                f"Review: [English](../../reviews/{x['slug']}.md) · [Русский](../../reviews/{x['slug']}.ru.md) · "
                f"drawn by {NAMES[key]}", "",
            ]
        out += ["---", ""]
    out += ["[← All AI art](../README.md) · [← All AI reviews](../../reviews/README.md) · [← All letters](../../README.md)", ""]
    PAGE.parent.mkdir(parents=True, exist_ok=True)
    PAGE.write_text("\n".join(out), encoding="utf-8")
    print(f"wrote {PAGE.relative_to(ROOT)}: {n} images in {len(by_group)} groups", flush=True)
    return 0


if __name__ == "__main__":
    sys.exit(main())
