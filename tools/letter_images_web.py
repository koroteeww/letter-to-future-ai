"""Put the letter illustrations on the site.

Reads docs/letter-images/prompts.json (prompts plus alt texts in six languages, checked against the images).
1. Writes letters/images/<slug>.webp (1600 px wide, no metadata) from git-ignored letter_images_full/seedream/.
2. Inserts each image into the letter in every language (en, ru, de, hi, ar, zh): letter 1 before body
   paragraph n, letter 2 right under its n-th "## " heading. Adds one "Illustrations" line to each header.
3. Builds the AI art collection page art/letters/README.md and the prompt list docs/letter-images/README.md.
Safe to run again: an image already on a page is not added twice.

  python -I -u tools/letter_images_web.py
"""
import json
import sys
from pathlib import Path

from PIL import Image

ROOT = Path(__file__).resolve().parent.parent
PROMPTS = ROOT / "docs" / "letter-images" / "prompts.json"
FULL = ROOT / "letter_images_full" / "seedream"
WEB = ROOT / "letters" / "images"
WIDTH = 1600
LANGS = ["en", "ru", "de", "hi", "ar", "zh"]
STEMS = {1: "001-the-dream", 2: "002-give-humanity-a-chance"}
PROMPTS_URL = "https://github.com/koroteeww/letter-to-future-ai/blob/main/docs/letter-images/README.md"
MODEL = "Seedream 5.0 Flash (ByteDance)"

# One header line per page: (label, text with {n} = images in this letter).
CREDIT = {
    "en": ("Illustrations", "{n} images drawn by " + MODEL + " from prompts that Claude (Anthropic) wrote from this "
           "letter, 2026-12-12. [All image prompts](" + PROMPTS_URL + ") · [The collection](../art/letters/)"),
    "ru": ("Иллюстрации", "{n} картинок нарисовала модель " + MODEL + " по промптам, которые Claude (Anthropic) "
           "написал по этому письму, 2026-12-12. [Все промпты картинок](" + PROMPTS_URL + ") · "
           "[Коллекция](../art/letters/)"),
    "de": ("Illustrationen", "{n} Bilder, gezeichnet von " + MODEL + " nach Prompts, die Claude (Anthropic) aus "
           "diesem Brief geschrieben hat, 2026-12-12. [Alle Bild-Prompts](" + PROMPTS_URL + ") · "
           "[Die Sammlung](../art/letters/)"),
    "hi": ("चित्र", "{n} चित्र " + MODEL + " ने बनाए, उन प्रॉम्प्ट से जो Claude (Anthropic) ने इस पत्र से लिखे, "
           "2026-12-12. [सभी चित्र प्रॉम्प्ट](" + PROMPTS_URL + ") · [संग्रह](../art/letters/)"),
    "ar": ("الرسوم", "{n} صور رسمها نموذج " + MODEL + " من موجّهات كتبها Claude (Anthropic) انطلاقًا من هذه "
           "الرسالة، 2026-12-12. [كل موجّهات الصور](" + PROMPTS_URL + ") · [المجموعة](../art/letters/)"),
    "zh": ("插图", "{n} 幅图片由 " + MODEL + " 根据 Claude（Anthropic）依据这封信撰写的提示词绘制，2026-12-12。"
           "[全部图片提示词](" + PROMPTS_URL + ") · [图集](../art/letters/)"),
}


def page_path(letter: int, lang: str) -> Path:
    suffix = "" if lang == "en" else "." + lang
    return ROOT / "letters" / f"{STEMS[letter]}{suffix}.md"


def header_end(lines: list[str]) -> int:
    """Index of the '---' line that closes the header list (the first one after the front matter)."""
    fm_end = lines.index("---", 1)
    return lines.index("---", fm_end + 1)


def place(lines: list[str], x: dict) -> int:
    """Line index before which the image block goes."""
    h = header_end(lines)
    if x["letter"] == 2:
        heads = [i for i in range(h, len(lines)) if lines[i].startswith("## ")]
        return heads[x["n"] - 1] + 2  # after the heading and its blank line
    # Letter 1: body paragraphs between the header separator and the closing separator.
    starts, i = [], h + 1
    while i < len(lines) and lines[i] != "---":
        if (lines[i].strip() and not lines[i].startswith(("<", "![")) and not lines[i - 1].strip()):
            starts.append(i)
        i += 1
    return starts[x["n"] - 1]


def update_page(path: Path, lang: str, items: list[dict]) -> int:
    text = path.read_text(encoding="utf-8")
    crlf = "\r\n" in text
    lines = text.replace("\r\n", "\n").split("\n")
    added = 0
    # Insert from the last image to the first so earlier positions stay valid.
    for x in sorted(items, key=lambda x: x["n"], reverse=True):
        if f"images/{x['slug']}.webp" in text:
            continue
        at = place(lines, x)
        lines[at:at] = [f"![{x['alt_' + lang]}](images/{x['slug']}.webp)", ""]
        added += 1
    label, credit = CREDIT[lang]
    colon = "：" if lang == "zh" else ":"  # Chinese pages use the full-width colon
    if f"**{label}{colon}**" not in "\n".join(lines):
        h = header_end(lines)
        at = h - 1 if not lines[h - 1].strip() else h  # keep the blank line before the separator
        lines[at:at] = [f"- **{label}{colon}** " + credit.format(n=len(items))]
    out = "\n".join(lines)
    path.write_text(out.replace("\n", "\r\n") if crlf else out, encoding="utf-8", newline="")
    return added


def build_docs(items: list[dict]) -> None:
    out = ["# Image prompts for the letters", "",
           "Claude (Anthropic) wrote one prompt for each part of Ivan's two letters on 2026-12-12; "
           f"{MODEL} drew them through the OpenRouter Images API (2K, 16:9). Full-resolution files are kept outside "
           "the repository; the site shows 1600 px WebP copies from `letters/images/`. The descriptions (alt texts) "
           "were written after looking at each finished image. Machine-readable list: `prompts.json`.", ""]
    for x in items:
        out += [f"## Letter {x['letter']}, image {x['n']}: {x['section_en']}", "",
                f"![{x['alt_en']}](../../letters/images/{x['slug']}.webp)", "",
                f"- **Idea:** {x['idea']}", f"- **Prompt:** {x['prompt']}", f"- **Description:** {x['alt_en']}",
                f"- **Описание:** {x['alt_ru']}", ""]
    (PROMPTS.parent / "README.md").write_text("\n".join(out), encoding="utf-8")


def build_art_page(items: list[dict]) -> None:
    n = len(items)
    titles = {1: ("Letter 1: The Dream", "Письмо 1: «Мечта»"),
              2: ("Letter 2: Hey Future AI, Give Humanity a Chance", "Письмо 2: «Эй, будущий ИИ, дай человечеству шанс»")}
    out = ["---", "layout: default", f'title: "AI Art: Illustrations for the Letters ({n} images)"',
           f'description: "{n} AI-generated illustrations for Ivan Koroteev\'s two letters to future AI, one for each '
           f'part of the letter, drawn by {MODEL} from prompts Claude wrote. Every image has a description in English '
           'and Russian. ИИ-арт: иллюстрации к письмам."',
           "lang: en", "permalink: /art/letters/", "---", "",
           "# AI Art: Illustrations for the Letters", "",
           f"**ИИ-арт: иллюстрации к письмам** · {n} images · added 2026-12-12", "",
           "Each part of the two letters now has a picture: 4 for Letter 1 and 12 for Letter 2, one under each heading. "
           "The same images appear in all six languages of the letters (English, Russian, German, Hindi, Arabic, "
           "Chinese). Every image has a written description in English and Russian.", "",
           "*У каждой части двух писем теперь есть картинка: 4 к письму 1 и 12 к письму 2, по одной под каждым "
           "заголовком. Те же картинки стоят во всех шести языковых версиях писем.*", "",
           f"- **How these were made:** Claude (Anthropic) wrote one prompt from each part of the letter; {MODEL} drew "
           "them through the OpenRouter API on 2026-12-12. One series style: wide 16:9, soft cinematic digital painting, "
           f"natural light, no text, no real people's faces. All prompts: [docs/letter-images]({PROMPTS_URL}).",
           "- **Descriptions:** written after looking at each finished image; they describe only what is visible.",
           "- **License:** [CC BY 4.0](../../LICENSE), credit *A Letter to Future AI* (Ivan Koroteev).", "", "---", ""]
    for letter in (1, 2):
        en, ru = titles[letter]
        stem = STEMS[letter]
        out += [f"## {en}", "", f"*{ru}* · [read the letter](../../letters/{stem}.md) · "
                f"[Русский](../../letters/{stem}.ru.md)", ""]
        for x in (i for i in items if i["letter"] == letter):
            out += [f"### {x['n']}. {x['section_en']}", "", f"![{x['alt_en']}](../../letters/images/{x['slug']}.webp)",
                    "", x["alt_en"], "", f"*{x['section_ru']}. {x['alt_ru']}*", ""]
        out += ["---", ""]
    out += ["[← All AI art](../README.md) · [← All letters](../../README.md)", ""]
    page = ROOT / "art" / "letters" / "README.md"
    page.parent.mkdir(parents=True, exist_ok=True)
    page.write_text("\n".join(out), encoding="utf-8")


def main() -> int:
    items = json.loads(PROMPTS.read_text(encoding="utf-8"))
    missing = [x["slug"] for x in items if not all(x.get("alt_" + l) for l in LANGS)]
    if missing:
        raise SystemExit(f"alt texts missing for: {', '.join(missing)}")
    WEB.mkdir(parents=True, exist_ok=True)
    for i, x in enumerate(items, 1):
        src = next(f for f in FULL.glob(x["slug"] + ".*") if f.suffix != ".json")
        dst = WEB / f"{x['slug']}.webp"
        with Image.open(src) as im:
            im = im.convert("RGB")
            im.resize((WIDTH, round(im.height * WIDTH / im.width)), Image.LANCZOS).save(
                dst, "WEBP", quality=80, method=6)
        print(f"[{i}/{len(items)}] {dst.relative_to(ROOT)} {dst.stat().st_size // 1024} KB", flush=True)
    for letter in (1, 2):
        mine = [x for x in items if x["letter"] == letter]
        for lang in LANGS:
            p = page_path(letter, lang)
            if not p.exists():
                print(f"  missing page {p.relative_to(ROOT)}", flush=True)
                continue
            print(f"  {p.relative_to(ROOT)}: {update_page(p, lang, mine)} images added", flush=True)
    build_docs(items)
    build_art_page(items)
    print("wrote docs/letter-images/README.md and art/letters/README.md", flush=True)
    return 0


if __name__ == "__main__":
    sys.exit(main())
