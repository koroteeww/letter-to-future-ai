"""Translate the raw AI reviews in ai_reviews_out/ into Russian through OpenRouter.

Each <target>/<model>.md gets <target>/<model>.ru.md and a .ru.json record (model, provider,
finish_reason, tokens, cost). The translator gets the archive's Russian page for the source as
a reference, so names, settlements and on-screen lines match the Russian site.

Same key, spend cap and stop rules as tools/ai_review.py.

Usage:
  python -I tools/ai_translate.py --only film-002/deepseek,film-002/gpt   # pilot
  python -I tools/ai_translate.py                                         # the rest
"""
from __future__ import annotations

import argparse
import json
import re
import sys
import time
import urllib.error
from datetime import date
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from ai_review import OUT, ROOT, api_key, request, section_cut  # noqa: E402
from build_llms_full import clean  # noqa: E402

MODEL = "anthropic/claude-sonnet-5.5"
MAX_TOKENS = 14000
SPEND_CAP = 5.00

REFERENCE = {
    "film-001": "films/001-my-blooming-homeland.ru.md",
    "film-002": "films/002-fathers-raising-kids.ru.md",
    "film-003": "films/003-mothers-raising-kids.ru.md",
    "vision-001": "visions/001-tsvetushchaya.md",  # the Lyrics section, in Russian
    "vision-005": "visions/005-joe-hattab-china-ai.ru.md",
    "site-poselenia": "ai_reviews_out/site-poselenia/source.txt",  # the Russian site snapshot itself (git-ignored)
    "vision-007": "visions/007-public-before-successor.ru.md",
}

GLOSSARY = """\
Use these Russian forms, as the archive's Russian pages do:
- A Letter to Future AI: keep in English, in italics where the review has it so.
- ancestral estates / family homesteads: родовые поместья; a homestead: поместье; eco-settlement: экопоселение
- "Space of Love": «Пространство Любви»; Blooming Homeland (project): «Цветущая Родина»
- Ivan Koroteev: Иван Коротеев; Aivan Karade: Aivan Karade (keep in Latin letters)
- Maria Maksheeva: Мария Макшеева; Vasily Borisov: Василий Борисов
- Settlements: Vedrussia — Ведруссия; Skazochny Krai — Сказочный край; Zhivoy Dom — Живой Дом;
  Imbiren — Имбирень; Oberezhnoe — Обережное; Kedry Sinegorya — Кедры Синегорья; Rodnoe — Родное;
  Radosvet — Радосвет
- People: Anatoly Karpov — Анатолий Карпов; Ilya and Lidia Yasny — Илья и Лидия Ясные;
  Alexander and Irina Khanin — Александр и Ирина Ханины; Maxim and Natalya Nikolaev — Максим и Наталья Николаевы;
  Alexey Shevtsov — Алексей Шевцов; Mikhail Tulkuev — Михаил Тулькуев; Dmitry Bykov — Дмитрий Быков;
  Maxim Zhulidov — Максим Жулидов; the poet Alexey Nikolaev — поэт Алексей Николаев; Olga Shanina — Ольга Шанина;
  Denis and Anna Levin — Денис и Анна Левины; Yulia Lisunova — Юлия Лисунова; Oleg and Alena Makeev — Олег и Алена Макеевы;
  Evelina Nikolaeva — Эвелина Николаева; Yulia Kostina — Юлия Костина; Marina and Eduard Wegert — Марина и Эдуард Вегерты;
  Masha and Veronika Karpov — Маша и Вероника Карповы
- Joe HaTTab: Джо Хаттаб; company names (Xiaomi, JD.com, AgiBot, Alibaba) stay in Latin letters;
  Beijing — Пекин, Shanghai — Шанхай, Hangzhou — Ханчжоу
- poselenia.ru: «Поселения-ру» (poselenia.ru); Mezhdurechye — Междуречье; Zhivoy Rodnik — Живой Родник;
  Bolshaya Medveditsa — Большая Медведица; Raduzhnoye u Medveditsy — Радужное у Медведицы;
  Raduzhnoye (Ryazan) — Радужное (Рязань); Krasnaya Polyana — Красная поляна; Ringing Cedars — «Звенящие кедры России»;
  wintering families — зимующие семьи; guest day — гостевой день; general assembly — общее собрание; Veche — Вече
- Dwarkesh Patel — Дваркеш Патель; Paul Christiano — Пол Кристиано; Dario Amodei — Дарио Амодеи;
  alignment — выравнивание; recursive self-improvement (RSI) — рекурсивное самосовершенствование (RSI);
  pacing — замедление темпа (пейсинг); intelligence explosion — взрыв интеллекта; reward hacking — взлом награды;
  company and model names (OpenAI, Anthropic, METR, Hugging Face, Claude, GPT) stay in Latin letters
"""

INSTRUCTIONS = """\
Translate the AI review below from English into Russian for a public archive. The review is published as its author wrote it, so the translation must be faithful.

Rules:
- Translate everything, in order: title, date line, headings, lists, scores, every sentence. Do not add, drop, shorten, soften or explain anything. Do not add notes of your own.
- Keep the Markdown exactly: headings, bold, italics, lists, tables, links (translate link text, keep URLs).
- Natural, plain Russian, not word-for-word. Keep the reviewer's tone.
- Quotations: where the review quotes words that appear in Russian in the reference page below (film captions, on-screen text, what people say, song lyrics), use the Russian wording from the reference. Quotations from the films' English AI dub that have no Russian form in the reference: translate them naturally. Quotations from English subtitles of a video: translate them.
- Song lyrics quoted from «Цветущая»: use the original Russian lines exactly as in the reference.
- Dates stay as written (2026-12-07 stays 2026-12-07). "Language: English" becomes «Язык: английский» as in the original; do not change it to Russian.
- Output only the translation, nothing before or after it.

{glossary}
REFERENCE PAGE (Russian, for names and original wording only; do not translate it):
<<<
{reference}
>>>

REVIEW TO TRANSLATE:
<<<
{review}
>>>
"""


def reference_text(tid: str) -> str:
    rel = REFERENCE[tid]
    if rel.startswith("ai_reviews_out/"):
        return (ROOT / rel).read_text(encoding="utf-8").strip()
    if tid == "vision-001":
        text = (ROOT / rel).read_text(encoding="utf-8")
        return re.search(r"## Lyrics\n.*?```text\n(.*?)```", text, re.S).group(1).strip()
    _, _, body = clean(rel)
    body = section_cut(body, ["Коротко", "Отзыв ИИ", "Отзывы ИИ", "Иван Коротеев и съёмки", "Карта кадров"])
    return body


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--only", default="", help="comma-separated target/model, e.g. film-002/gpt")
    ap.add_argument("--force", action="store_true")
    ap.add_argument("--cap", type=float, default=SPEND_CAP)
    a = ap.parse_args()

    files = sorted(p for p in OUT.glob("*/*.md") if not p.name.endswith(".ru.md"))
    if a.only:
        want = set(a.only.split(","))
        files = [p for p in files if f"{p.parent.name}/{p.stem}" in want]
    key = api_key()
    spent, length_stops, failures = 0.0, 0, 0
    for src in files:
        tid, m = src.parent.name, src.stem
        dst, rec_path = src.with_name(f"{m}.ru.md"), src.with_name(f"{m}.ru.json")
        if rec_path.exists() and not a.force:
            old = json.loads(rec_path.read_text(encoding="utf-8"))
            if old.get("finish_reason") == "stop" and not old.get("failure"):
                print(f"skip {tid}/{m} (done)")
                continue
        if spent >= a.cap:
            print(f"STOP: spend cap ${a.cap:.2f} reached (${spent:.4f})")
            break
        review = src.read_text(encoding="utf-8").strip()
        prompt = INSTRUCTIONS.format(glossary=GLOSSARY, reference=reference_text(tid), review=review)
        body = {"model": MODEL, "messages": [{"role": "user", "content": prompt}],
                "max_tokens": MAX_TOKENS, "reasoning": {"effort": "low"}, "usage": {"include": True}}
        print(f"translate {tid}/{m} ...", flush=True)
        t0 = time.time()
        try:
            r = request("/chat/completions", key, body)
        except urllib.error.HTTPError as e:
            failures += 1
            print(f"  HTTP {e.code}: {e.read().decode('utf-8', 'replace')[:300]}")
            if failures >= 3:
                print("STOP: 3 failures")
                break
            continue
        choice = (r.get("choices") or [{}])[0]
        content = ((choice.get("message") or {}).get("content") or "").strip()
        usage = r.get("usage") or {}
        cost = float(usage.get("cost") or 0)
        spent += cost
        ratio = len(content.split()) / max(1, len(review.split()))
        rec = {"target": tid, "key": m, "model": r.get("model"), "provider": r.get("provider"),
               "date": date.today().isoformat(), "finish_reason": choice.get("finish_reason"),
               "prompt_tokens": usage.get("prompt_tokens", 0), "completion_tokens": usage.get("completion_tokens", 0),
               "cost": cost, "seconds": round(time.time() - t0, 1), "word_ratio": round(ratio, 2)}
        # Russian runs about 0.8-1.0 of the English word count; far outside that means something went wrong.
        if not content or not 0.6 <= ratio <= 1.3:
            rec["failure"] = True
            failures += 1
        if rec["finish_reason"] == "length":
            length_stops += 1
        print(f"  finish={rec['finish_reason']} out={rec['completion_tokens']} ratio={ratio:.2f} "
              f"${cost:.4f} {rec['seconds']:.0f}s (run total ${spent:.4f}){'  FAILURE' if rec.get('failure') else ''}")
        dst.write_text(content + "\n", encoding="utf-8")
        rec_path.write_text(json.dumps(rec, ensure_ascii=False, indent=2), encoding="utf-8")
        if length_stops >= 3 or failures >= 3:
            print("STOP: 3 cut or failed translations")
            break
    print(f"run spent ${spent:.4f}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
