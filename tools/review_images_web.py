"""Make web copies of the review images and put each one on its review page (English and Russian).

Reads docs/review-images/prompts.json. For each review, takes the full-resolution image drawn by the
model of the reviewer's family (see tools/review_images.py) from git-ignored review_images_full/,
writes reviews/images/<slug>.webp (1600 px wide, no metadata) and adds the image, with its alt text and
a credit line, under the header list of reviews/<slug>.md and .ru.md. Safe to run again.

  python -I -u tools/review_images_web.py
"""
import json
import sys
from pathlib import Path

from PIL import Image

sys.path.insert(0, str(Path(__file__).resolve().parent))
from review_images import OUT, PROMPTS, model_for  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
WEB = ROOT / "reviews" / "images"
WIDTH = 1600
NAMES = {"seedream": "Seedream 5.0 Flash (ByteDance)", "gemini31": "Gemini 3.1 Flash Image (Google)",
         "gptflare": "GPT Image 2.5 Flare (OpenAI)"}
PROMPTS_URL = "https://github.com/koroteeww/letter-to-future-ai/blob/main/docs/review-images/README.md"


def insert(page: Path, block: str, marker: str) -> bool:
    text = page.read_text(encoding="utf-8")
    if f"images/{page.name.split('.')[0]}.webp" in text:
        return False
    # The archive's own summary heading always comes first; some reviews repeat it inside their text.
    if marker not in text:
        raise SystemExit(f"{page}: no '{marker.strip()}' heading")
    page.write_text(text.replace(marker, block + marker, 1), encoding="utf-8")
    return True


def main() -> int:
    prompts = json.loads(PROMPTS.read_text(encoding="utf-8"))
    WEB.mkdir(parents=True, exist_ok=True)
    done = missing = 0
    for i, p in enumerate(prompts, 1):
        key = model_for(p["slug"])
        src = next((f for f in (OUT / key).glob(p["slug"] + ".*") if f.suffix != ".json"), None)
        if not src:
            print(f"[{i}/{len(prompts)}] review {p['review']}: no image yet in {key}", flush=True)
            missing += 1
            continue
        dst = WEB / f"{p['slug']}.webp"
        with Image.open(src) as im:
            im = im.convert("RGB")
            h = round(im.height * WIDTH / im.width)
            im.resize((WIDTH, h), Image.LANCZOS).save(dst, "WEBP", quality=80, method=6)
        en = (f"![{p['alt_en']}](images/{p['slug']}.webp)\n\n"
              f"*Image: drawn by {NAMES[key]} from a prompt that Claude (Anthropic) wrote from this review. "
              f"[All image prompts]({PROMPTS_URL})*\n\n")
        ru = (f"![{p['alt_ru']}](images/{p['slug']}.webp)\n\n"
              f"*Картинка: нарисовала модель {NAMES[key]} по промпту, который Claude (Anthropic) написал по этому "
              f"отзыву. [Все промпты картинок]({PROMPTS_URL})*\n\n")
        a = insert(ROOT / "reviews" / f"{p['slug']}.md", en, "## In short")
        b = insert(ROOT / "reviews" / f"{p['slug']}.ru.md", ru, "## Коротко")
        done += 1
        print(f"[{i}/{len(prompts)}] review {p['review']}: {key} -> {dst.name} "
              f"{dst.stat().st_size // 1024} KB{' (pages updated)' if a or b else ''}", flush=True)
    print(f"{done} images on pages, {missing} missing", flush=True)
    return 0


if __name__ == "__main__":
    sys.exit(main())
