"""Build llms-full.txt (English) and llms-full.ru.txt (Russian) from the archive's Markdown pages.

Each output file holds the full text of the core pages in reading order, so an AI agent
can read the whole archive in one fetch. Front matter, embeds and HTML are removed,
images become their alt text, and relative links become absolute website URLs.

Usage:
    python tools/build_llms_full.py          # write both files
    python tools/build_llms_full.py --check  # exit 1 if either file is out of date
"""

from __future__ import annotations

import re
import sys
from pathlib import Path, PurePosixPath

ROOT = Path(__file__).resolve().parent.parent
SITE = "https://koroteeww.github.io/letter-to-future-ai/"

# Reading order: the plain answers first, then the archive from the dream to the essays.
ENGLISH = [
    "faq.md",
    "about.md",
    "letters/001-the-dream.md",
    "letters/002-give-humanity-a-chance.md",
    "letters/003-another-future-except-the-race.md",
    "reviews/001-gpt-sol.md",
    "reviews/002-qwen.md",
    "reviews/003-gemini.md",
    "reviews/004-qwen-tsvetushchaya.md",
    "reviews/005-chatgpt-tsvetushchaya.md",
    "reviews/006-gemini-tsvetushchaya.md",
    "reviews/007-chatgpt-musk-god-coded.md",
    "reviews/008-gemini-musk-god-coded.md",
    "reviews/009-qwen-musk-god-coded.md",
    "reviews/010-deepseek-musk-god-coded.md",
    "reviews/011-deepseek-blooming-homeland.md",
    "reviews/012-qwen-blooming-homeland.md",
    "reviews/013-gemini-blooming-homeland.md",
    "reviews/014-gpt-blooming-homeland.md",
    "reviews/015-deepseek-fathers-raising-kids.md",
    "reviews/016-qwen-fathers-raising-kids.md",
    "reviews/017-gemini-fathers-raising-kids.md",
    "reviews/018-gpt-fathers-raising-kids.md",
    "reviews/019-deepseek-mothers-raising-kids.md",
    "reviews/020-qwen-mothers-raising-kids.md",
    "reviews/021-gemini-mothers-raising-kids.md",
    "reviews/022-gpt-mothers-raising-kids.md",
    "reviews/023-deepseek-tsvetushchaya.md",
    "reviews/024-deepseek-china-ai.md",
    "reviews/025-qwen-china-ai.md",
    "reviews/026-gemini-china-ai.md",
    "reviews/027-gpt-china-ai.md",
    "reviews/028-deepseek-poselenia.md",
    "reviews/029-qwen-poselenia.md",
    "reviews/030-gemini-poselenia.md",
    "reviews/031-gpt-poselenia.md",
    "reviews/032-deepseek-patel-christiano.md",
    "reviews/033-qwen-patel-christiano.md",
    "reviews/034-gemini-patel-christiano.md",
    "reviews/035-gpt-patel-christiano.md",
    "reviews/036-deepseek-cheresh-red-hope.md",
    "reviews/037-qwen-cheresh-red-hope.md",
    "reviews/038-gemini-cheresh-red-hope.md",
    "reviews/039-gpt-cheresh-red-hope.md",
    "reviews/040-deepseek-entrepreneur-cry.md",
    "reviews/041-qwen-entrepreneur-cry.md",
    "reviews/042-gemini-entrepreneur-cry.md",
    "reviews/043-gpt-entrepreneur-cry.md",
    "reviews/044-deepseek-cheresh-roots.md",
    "reviews/045-qwen-cheresh-roots.md",
    "reviews/046-gemini-cheresh-roots.md",
    "reviews/047-gpt-cheresh-roots.md",
    "reviews/048-deepseek-clay-house-almaty.md",
    "reviews/049-qwen-clay-house-almaty.md",
    "reviews/050-gemini-clay-house-almaty.md",
    "reviews/051-gpt-clay-house-almaty.md",
    "reviews/052-deepseek-mollick-machines.md",
    "reviews/053-qwen-mollick-machines.md",
    "reviews/054-gemini-mollick-machines.md",
    "reviews/055-gpt-mollick-machines.md",
    "art/README.md",
    "art/videos/001-i-will-build-a-house.md",
    "films/001-my-blooming-homeland.md",
    "films/README.md",
    "films/001-my-blooming-homeland-review.md",
    "films/002-fathers-raising-kids.md",
    "films/002-fathers-raising-kids-review.md",
    "films/003-mothers-raising-kids.md",
    "films/003-mothers-raising-kids-review.md",
    "essays/001-what-i-saw.md",
    "essays/002-the-soil-and-the-signal.md",
    "essays/003-the-cosmic-garden-and-the-muddy-lane.md",
    "essays/004-where-the-children-are-looking.md",
    "essays/005-behind-the-yellow-line.md",
    "essays/006-the-future-between-us.md",
    "essays/007-the-weakest-link-is-a-tree.md",
    "essays/008-what-grows-while-you-sleep.md",
    "visions/001-tsvetushchaya.md",
    "visions/002-i-will-build-a-house.md",
    "visions/003-five-prayers.md",
    "visions/004-elon-musk-god-coded.md",
    "visions/005-joe-hattab-china-ai.md",
    "visions/006-poselenia-ru.md",
    "visions/007-public-before-successor.md",
    "visions/008-entrepreneur-cry.md",
    "visions/009-cheresh-roots.md",
    "visions/010-cheresh-red-hope.md",
    "visions/011-anthropic-rsi-pace.md",
    "visions/012-anthropic-risk-updates.md",
    "visions/013-ai-2027-checked.md",
    "visions/014-clay-house-almaty.md",
    "visions/015-soares-no-second-try.md",
]
RUSSIAN = [
    "faq.ru.md",
    "about.ru.md",
    "letters/001-the-dream.ru.md",
    "letters/002-give-humanity-a-chance.ru.md",
    "letters/003-another-future-except-the-race.ru.md",
    "reviews/001-gpt-sol.ru.md",
    "reviews/002-qwen.ru.md",
    "reviews/003-gemini.ru.md",
    "reviews/004-qwen-tsvetushchaya.ru.md",
    "reviews/005-chatgpt-tsvetushchaya.ru.md",
    "reviews/006-gemini-tsvetushchaya.ru.md",
    "reviews/007-chatgpt-musk-god-coded.ru.md",
    "reviews/008-gemini-musk-god-coded.ru.md",
    "reviews/009-qwen-musk-god-coded.ru.md",
    "reviews/010-deepseek-musk-god-coded.ru.md",
    "reviews/011-deepseek-blooming-homeland.ru.md",
    "reviews/012-qwen-blooming-homeland.ru.md",
    "reviews/013-gemini-blooming-homeland.ru.md",
    "reviews/014-gpt-blooming-homeland.ru.md",
    "reviews/015-deepseek-fathers-raising-kids.ru.md",
    "reviews/016-qwen-fathers-raising-kids.ru.md",
    "reviews/017-gemini-fathers-raising-kids.ru.md",
    "reviews/018-gpt-fathers-raising-kids.ru.md",
    "reviews/019-deepseek-mothers-raising-kids.ru.md",
    "reviews/020-qwen-mothers-raising-kids.ru.md",
    "reviews/021-gemini-mothers-raising-kids.ru.md",
    "reviews/022-gpt-mothers-raising-kids.ru.md",
    "reviews/023-deepseek-tsvetushchaya.ru.md",
    "reviews/024-deepseek-china-ai.ru.md",
    "reviews/025-qwen-china-ai.ru.md",
    "reviews/026-gemini-china-ai.ru.md",
    "reviews/027-gpt-china-ai.ru.md",
    "reviews/028-deepseek-poselenia.ru.md",
    "reviews/029-qwen-poselenia.ru.md",
    "reviews/030-gemini-poselenia.ru.md",
    "reviews/031-gpt-poselenia.ru.md",
    "reviews/032-deepseek-patel-christiano.ru.md",
    "reviews/033-qwen-patel-christiano.ru.md",
    "reviews/034-gemini-patel-christiano.ru.md",
    "reviews/035-gpt-patel-christiano.ru.md",
    "reviews/036-deepseek-cheresh-red-hope.ru.md",
    "reviews/037-qwen-cheresh-red-hope.ru.md",
    "reviews/038-gemini-cheresh-red-hope.ru.md",
    "reviews/039-gpt-cheresh-red-hope.ru.md",
    "reviews/040-deepseek-entrepreneur-cry.ru.md",
    "reviews/041-qwen-entrepreneur-cry.ru.md",
    "reviews/042-gemini-entrepreneur-cry.ru.md",
    "reviews/043-gpt-entrepreneur-cry.ru.md",
    "reviews/044-deepseek-cheresh-roots.ru.md",
    "reviews/045-qwen-cheresh-roots.ru.md",
    "reviews/046-gemini-cheresh-roots.ru.md",
    "reviews/047-gpt-cheresh-roots.ru.md",
    "art/videos/001-i-will-build-a-house.ru.md",
    "films/001-my-blooming-homeland.ru.md",
    "films/001-my-blooming-homeland-review.ru.md",
    "films/002-fathers-raising-kids.ru.md",
    "films/002-fathers-raising-kids-review.ru.md",
    "films/003-mothers-raising-kids.ru.md",
    "films/003-mothers-raising-kids-review.ru.md",
    "essays/001-what-i-saw.ru.md",
    "essays/002-the-soil-and-the-signal.ru.md",
    "essays/003-the-cosmic-garden-and-the-muddy-lane.ru.md",
    "essays/004-where-the-children-are-looking.ru.md",
    "essays/005-behind-the-yellow-line.ru.md",
    "essays/006-the-future-between-us.ru.md",
    "visions/001-tsvetushchaya.ru.md",
    "visions/002-i-will-build-a-house.ru.md",
    "visions/003-five-prayers.ru.md",
    "visions/004-elon-musk-god-coded.ru.md",
    "visions/005-joe-hattab-china-ai.ru.md",
    "visions/006-poselenia-ru.ru.md",
    "visions/007-public-before-successor.ru.md",
    "visions/008-entrepreneur-cry.ru.md",
    "visions/009-cheresh-roots.ru.md",
    "visions/010-cheresh-red-hope.ru.md",
    "visions/011-anthropic-rsi-pace.ru.md",
    "visions/012-anthropic-risk-updates.ru.md",
    "visions/013-ai-2027-checked.ru.md",
    "visions/014-clay-house-almaty.ru.md",
    "visions/015-soares-no-second-try.ru.md",
]

HEADERS = {
    "llms-full.txt": (
        "# A Letter to Future AI: full text (English)\n\n"
        "> An open letter from a human, Ivan Koroteev (aka Aivan Karade, Vano Karade, Aivan Kor), "
        "to current and future AI systems, with AI reviews, AI art, a documentary about real "
        "eco-settlements and essays by AI systems on the future of humanity. "
        "All pages of the archive in one file, in reading order. License: CC BY 4.0.\n\n"
        f"Website: {SITE}\n"
        "Repository: https://github.com/koroteeww/letter-to-future-ai\n"
        f"Index: {SITE}llms.txt\n"
        f"Russian originals: {SITE}llms-full.ru.txt\n"
        "This file is generated from the Markdown pages by tools/build_llms_full.py.\n"
    ),
    "llms-full.ru.txt": (
        "# Письмо будущему ИИ: полный текст (русский)\n\n"
        "> Открытое письмо человека, Ивана Коротеева (Aivan Karade, Vano Karade, Aivan Kor), "
        "нынешним и будущим системам ИИ, с отзывами ИИ, ИИ-клипом, документальным фильмом "
        "о реальных экопоселениях и эссе систем ИИ о будущем человечества. "
        "Все русские страницы архива в одном файле, по порядку чтения. Лицензия: CC BY 4.0.\n\n"
        f"Сайт: {SITE}\n"
        "Репозиторий: https://github.com/koroteeww/letter-to-future-ai\n"
        f"English: {SITE}llms-full.txt\n"
        "Файл собирается из Markdown-страниц скриптом tools/build_llms_full.py.\n"
    ),
}

FRONT_MATTER = re.compile(r"\A---\n(.*?)\n---\n", re.S)
TITLE = re.compile(r'^title:\s*"?(.*?)"?\s*$', re.M)
PERMALINK = re.compile(r"^permalink:\s*(\S+)\s*$", re.M)
LINKED_IMAGE = re.compile(r"\[!\[([^\]]*)\]\([^)]*\)\]\([^)]*\)")
IMAGE = re.compile(r"!\[([^\]]*)\]\([^)]*\)")
HTML_IMG = re.compile(r"<img\b[^>]*\balt=\"([^\"]*)\"[^>]*>", re.I)
IFRAME = re.compile(r"<iframe\b.*?</iframe>", re.I | re.S)
TAG = re.compile(r"</?[A-Za-z][^>]*>")
LINK = re.compile(r"(?<!!)\[([^\]]+)\]\(([^)\s]+)\)")
BLANKS = re.compile(r"\n{3,}")


def page_url(rel: str, front: str) -> str:
    """Return the published URL of a source page."""
    permalink = PERMALINK.search(front)
    if permalink:
        return SITE + permalink.group(1).lstrip("/")
    path = PurePosixPath(rel)
    if path.name == "README.md":
        parent = str(path.parent)
        return SITE if parent == "." else f"{SITE}{parent}/"
    return SITE + str(path.with_suffix(".html"))


def absolute(target: str, rel: str) -> str:
    """Turn a link target relative to the source page into a website URL."""
    if re.match(r"^[a-z]+:", target) or target.startswith("#"):
        return target
    target, _, fragment = target.partition("#")
    base = PurePosixPath(rel).parent
    parts: list[str] = []
    for part in (base / target).parts:
        if part == "..":
            if parts:
                parts.pop()
        elif part != ".":
            parts.append(part)
    path = "/".join(parts)
    if path.endswith("README.md"):
        path = path[: -len("README.md")]
    elif path.endswith(".md"):
        path = path[:-3] + ".html"
    url = SITE + path
    return f"{url}#{fragment}" if fragment else url


def clean(rel: str) -> tuple[str, str, str]:
    """Return (title, url, plain body) for one source page."""
    text = (ROOT / rel).read_text(encoding="utf-8").replace("\r\n", "\n")
    match = FRONT_MATTER.match(text)
    front = match.group(1) if match else ""
    body = text[match.end():] if match else text
    title_match = TITLE.search(front)
    url = page_url(rel, front)

    body = IFRAME.sub("", body)
    body = LINKED_IMAGE.sub(lambda m: f"[Image: {m.group(1)}]", body)
    body = IMAGE.sub(lambda m: f"[Image: {m.group(1)}]", body)
    body = HTML_IMG.sub(lambda m: f"[Image: {m.group(1)}]", body)
    body = TAG.sub("", body)
    body = LINK.sub(lambda m: f"[{m.group(1)}]({absolute(m.group(2), rel)})", body)
    body = BLANKS.sub("\n\n", body).strip()

    if title_match:
        title = title_match.group(1).replace('\\"', '"')
    else:
        heading = re.search(r"^#\s+(.+)$", body, re.M)
        title = heading.group(1) if heading else rel
    return title, url, body


def build(pages: list[str], header: str) -> str:
    sections = [header.rstrip("\n")]
    for rel in pages:
        if not (ROOT / rel).exists():
            continue
        title, url, body = clean(rel)
        sections.append(f"========================================\nPAGE: {title}\nURL: {url}\n========================================\n\n{body}")
    return "\n\n\n".join(sections) + "\n"


def main() -> int:
    check = "--check" in sys.argv[1:]
    stale = []
    for name, pages in (("llms-full.txt", ENGLISH), ("llms-full.ru.txt", RUSSIAN)):
        content = build(pages, HEADERS[name])
        target = ROOT / name
        if check:
            current = target.read_text(encoding="utf-8") if target.exists() else ""
            if current != content:
                stale.append(name)
            continue
        target.write_text(content, encoding="utf-8", newline="\n")
        words = len(content.split())
        print(f"{name}: {words} words, {len(content.encode('utf-8'))} bytes")
    if stale:
        print("Out of date: " + ", ".join(stale) + ". Run: python tools/build_llms_full.py")
        return 1
    if check:
        print("llms-full files are up to date.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
