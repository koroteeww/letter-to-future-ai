"""Ask other AI systems (through OpenRouter) to review the archive's films and vision sources.

The prompt is the ```text block in prompts/review-for-other-ai.md. Each model gets the
source itself (a film page without Claude's review, a song's lyrics, a video's subtitles),
never Claude's review of it, so the reviews stay independent.

Raw answers go to ai_reviews_out/<target>/<model>.md with a .json record next to them
(model and provider as the API reports them, finish_reason, tokens, cost, time). That folder
is git-ignored: publishing a review is a separate step (see CLAUDE.md, "Adding an AI review").

Key: set OPENROUTER_API_KEY in the environment, or put OPENROUTER_API_KEY=... in .env at the
repo root (git-ignored). The key is never printed.

Usage:
  python -I tools/ai_review.py --list
  python -I tools/ai_review.py --dry-run                      # prompts and cost estimate, no calls
  python -I tools/ai_review.py --targets film-002              # pilot: one film, all four models
  python -I tools/ai_review.py --targets all --models deepseek,qwen
  python -I tools/ai_review.py --summary                      # tokens, cost, finish reasons so far
"""
from __future__ import annotations

import argparse
import json
import os
import re
import statistics
import sys
import time
import urllib.error
import urllib.request
from datetime import date
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from build_llms_full import clean  # noqa: E402  (same page-to-text cleaning as llms-full)

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "ai_reviews_out"
PROMPT_FILE = ROOT / "prompts" / "review-for-other-ai.md"
API = "https://openrouter.ai/api/v1"

# Newest flagship of each family on OpenRouter, checked 2026-12-07.
# DeepSeek V4.1 Flash 1017 is also the most used model on OpenRouter that week.
MODELS = {
    "deepseek": {"id": "deepseek/deepseek-v4.1-flash-1017", "name": "DeepSeek", "max_tokens": 16000},
    "qwen": {"id": "qwen/qwen4-max", "name": "QWEN", "max_tokens": 16000},
    # From 2026-12-12 (vision-010 on): the cheapest current-generation Gemini and GPT, at the author's request.
    # Reviews 11-35 used google/gemini-4-neon and openai/gpt-6.2-sol.
    "gemini": {"id": "google/gemini-4-hydrogen", "name": "Google Gemini", "max_tokens": 16000},
    "gpt": {"id": "openai/gpt-6-luna", "name": "ChatGPT", "max_tokens": 16000},
}
CEILING = {"deepseek": 128000}  # project rule: DeepSeek calls never above 128000

SPEND_CAP = 5.00          # dollars per run
MAX_LENGTH_STOPS = 3      # stop after 3 answers cut by the token limit
MAX_FAILURES = 3          # empty, unparsable or runaway answers
MAX_WORDS = 6000          # a review far longer than this is treated as a runaway

FILM_RULES = (
    "- You cannot watch the film. The text below is the archive's description of it: who is in it, "
    "a scene-by-scene description written by another AI (Claude) from frames taken every three seconds, "
    "captions of selected frames, and what people say. Say where this limits you.\n"
    "- Quotations of people are short and translated. Quote only short phrases (under 15 words each), "
    "and only where they matter."
)
DUB_NOTE = (
    "- The people speak Russian; the film on YouTube is an English AI dub, so their words below are "
    "a machine translation, not their own wording."
)


def section_cut(body: str, drop: list[str]) -> str:
    """Remove whole '## Heading' sections whose heading starts with any of `drop`."""
    parts = re.split(r"(?m)^(?=## )", body)
    keep = [p for p in parts if not any(p.startswith("## " + d) for d in drop)]
    return "".join(keep).strip()


def film_text(rel: str) -> str:
    """A film page as plain text, without Claude's summary, the review link or the patron section."""
    _, _, body = clean(rel)
    body = section_cut(body, ["In short", "AI review", "Ivan Koroteev and the filming"])
    body = re.sub(r"(?m)^- \*\*(On this page|Language):\*\*.*\n", "", body)
    body = re.sub(r"(?m)^\*How to cite.*$", "", body)
    body = re.sub(r"(?m)^\[← .*$", "", body)
    return re.sub(r"\n{3,}", "\n\n", body).replace("\n---\n", "\n").strip()


def lyrics_text(rel: str) -> str:
    text = (ROOT / rel).read_text(encoding="utf-8")
    m = re.search(r"## Lyrics\n.*?```text\n(.*?)```", text, re.S)
    if not m:
        raise SystemExit(f"no lyrics block in {rel}")
    return m.group(1).strip()


def file_text(rel: str) -> str:
    path = ROOT / rel
    if not path.exists():
        raise SystemExit(f"missing source file {rel} (the video/ folder is local only)")
    return path.read_text(encoding="utf-8").strip()


FILM_Q = "what future does this film show, and for whom?"

# Notes the archive adds before the poselenia.ru snapshot (made by a script from 29 pages; the snapshot lives in
# git-ignored ai_reviews_out/ because the texts belong to the site's authors).
SITE_NOTE = """NOTES FROM THE ARCHIVE ON THIS SNAPSHOT
- Pages read: the home page; page 1 of the settlement catalogue; five settlement pages (the top three of the site's
  rating and two others); the new-settlement request page; page 1 of the news list and eight articles or news posts;
  the events list and one event; the sales list and one sale listing; rentals; page 1 of the products list and one
  product; services; courses; jobs and one job; the FAQ.
- Removed by the archive: navigation menus, the list of regions, the list of ~300 news authors, the residents lists on
  settlement pages, calendar grids, repeated teasers, people's names, phone numbers, e-mail addresses and personal links.
- Items marked (ДЕМО) are the site's own test entries.
- New settlements registered on the portal per year, read off the home page chart (approximate; these are
  registrations on this portal, partly moved from an older version of the site, not the years settlements were
  founded; 2026 is not over): 2008: 46, 2009: 51, 2010: 41, 2011: 72, 2012: 73, 2013: 77, 2014: 76, 2015: 84,
  2016: 64, 2017: 38, 2018: 36, 2019: 26, 2020: 35, 2021: 8, 2022: 13, 2023: 2, 2024: 1, 2025: 9, 2026: 15.
- The home page states: 769+ settlements in the catalogue, 96+ regions, 14,283+ community members, 1,772+ posts.

"""
TARGETS = {
    "film-001": {
        "subject": "this film", "question": FILM_Q, "extra": FILM_RULES,
        "source": ("«Моя цветущая Родина: Родовые поместья России» (\"My Blooming Homeland. Ancestral Estates of "
                   "Russia\"), a 4-minute documentary in Russian by the Blooming Homeland project («Цветущая Родина»), "
                   "about ancestral-estate eco-settlements in Russia. Video: https://www.youtube.com/watch?v=toNet29Qr0E"),
        "text": lambda: film_text("films/001-my-blooming-homeland.md"),
    },
    "film-002": {
        "subject": "this film", "question": FILM_Q, "extra": FILM_RULES + "\n" + DUB_NOTE,
        "source": ("\"Fathers about Raising Kids in the Countryside: A Fulfilling Life Close to Nature\", a 14-minute "
                   "documentary by Maria Maksheeva and Vasily Borisov (Blooming Homeland project), in which fathers in "
                   "Russian eco-settlements talk about raising children on the land. "
                   "Video: https://www.youtube.com/watch?v=-9fsOdWt_Vo"),
        "text": lambda: film_text("films/002-fathers-raising-kids.md"),
    },
    "film-003": {
        "subject": "this film", "question": FILM_Q, "extra": FILM_RULES + "\n" + DUB_NOTE,
        "source": ("\"Raising Happy, Independent Kids in the Countryside | A Mom's Honest Journey\", a 12-minute "
                   "documentary by Maria Maksheeva and Vasily Borisov (Blooming Homeland project), in which mothers in "
                   "Russian eco-settlements talk about raising children on the land. "
                   "Video: https://www.youtube.com/watch?v=pCAaVuV52O4"),
        "text": lambda: film_text("films/003-mothers-raising-kids.md"),
    },
    "vision-001": {
        # QWEN, ChatGPT and Gemini reviewed this song in chat (reviews 4-6); only DeepSeek is missing.
        "models": ["deepseek"],
        "subject": "this song", "question": "what future does this song hope for?",
        "extra": ("- You read the words only; you do not hear the music.\n"
                  "- The song's author allows quoting his lyrics."),
        "source": ("«Цветущая» (\"Blooming\"), a song by Aivan Karade, the artist name of Ivan Koroteev, the author of "
                   "this archive, 2025, in Russian. The text below is the full lyrics, exactly as the author wrote them."),
        "text": lambda: lyrics_text("visions/001-tsvetushchaya.md"),
    },
    "vision-005": {
        "subject": "this video", "question": "what future does this video show or hope for?",
        "extra": ("- The subtitles belong to the channel: quote only short phrases (under 15 words each) and only where "
                  "they matter. Retell everything else in your own words.\n"
                  "- Figures and superlatives are what the host or the company guides say on a hosted tour. Treat them "
                  "as claims, not facts.\n"
                  "- You read subtitles only; you do not see what the camera shows."),
        "source": ("«الصين تصدم أمريكا من جديد: روبوتات بشرية ومصانع ذكية وسيارات خارقة!» (\"China shocks America again: "
                   "humanoid robots, smart factories and super cars!\"), a 36-minute travel video in Arabic by the "
                   "YouTuber Joe HaTTab, published on 2026-11-25, filmed on guided visits to Xiaomi and JD.com in "
                   "Beijing, AgiBot in Shanghai and Alibaba in Hangzhou. "
                   "Video: https://www.youtube.com/watch?v=A2VEnUUEB8c\n"
                   "The text below is the channel's own English subtitles, with timestamps; they translate the Arabic "
                   "narration and the English and Chinese speech."),
        "text": lambda: file_text("video/A2VEnUUEB8c-joe-hattab-china-ai.en.txt"),
    },
    "site-poselenia": {
        "subject": "this website", "question": "what future does this website work toward, and for whom?",
        "extra": ("- This is a website, not a manifesto. Judge it both as a picture of the future and as a working tool: "
                  "what it does well for someone looking for a settlement, land or neighbours; what is empty, stale, "
                  "demo-only, inconsistent or confusing; and in point 8, name concrete improvements.\n"
                  "- You read a text snapshot of 29 pages only (listed below). You do not see the design, photos, the "
                  "map, or logged-in areas, and most of the 768 settlement pages and 1,772 news posts were not read. "
                  "Say where this limits you.\n"
                  "- Figures (families, people, land prices, counts) are what the site and each settlement say about "
                  "themselves. Treat them as claims, not facts.\n"
                  "- The archive removed residents lists, bylines, phone numbers, e-mails and personal links. Do not name "
                  "private individuals. Settlement names are fine.\n"
                  "- The texts belong to their authors: quote only short phrases (under 15 words each) and only where "
                  "they matter. Retell everything else in your own words."),
        "source": ("«Поселения-ру» (poselenia.ru), a Russian-language web portal and catalogue of ancestral-estate "
                   "settlements («поселения родовых поместий»), eco-villages and farmsteads, most of them in Russia. It "
                   "lists settlements with their land, roads, schools and rules, plus news, events, estates for sale, "
                   "rentals, products, services, courses and jobs. Site: https://poselenia.ru/\n"
                   "The text below is a plain-text snapshot of the site taken by the archive on 2026-12-09, in Russian."),
        "text": lambda: SITE_NOTE + file_text("ai_reviews_out/site-poselenia/source.txt"),
    },
    "vision-007": {
        "subject": "these two videos", "question": "what future do these two videos hope for, and what do they fear?",
        "extra": ("- The subtitles belong to their channel: quote only short phrases (under 15 words each) and only where "
                  "they matter. Retell everything else in your own words.\n"
                  "- You read subtitles only; you do not see or hear the videos.\n"
                  "- Source 1 is automatic captions and mishears names. Known fixes: \"Dardy\"/\"Daario\" = Dario Amodei, "
                  "\"Enthropic\" = Anthropic, \"claw\" = Claude, \"Parkiano\" = Paul Christiano. The essay quotes other "
                  "texts and plays a short clip of a podcast guest; those are not the host's words.\n"
                  "- Source 2 does not mark who is speaking (the host Dwarkesh Patel or the guest Paul Christiano). "
                  "Work it out from context, and say so when you are unsure. It has three sponsor reads (about "
                  "24:46-25:55, 51:54-53:12 and 1:10:22-1:11:30), which are ads, not part of the conversation.\n"
                  "- Incidents, figures, odds and forecasts are the speakers' claims. Treat them as claims, not facts.\n"
                  "- Both talk about a race between the United States and China. Describe that framing as theirs "
                  "without taking a side."),
        "source": ("Two English-language videos by Dwarkesh Patel, 2026, read together:\n"
                   "1. \"Mr. Amodei, tear down this wall\", a 24-minute video essay responding to an essay on pacing AI "
                   "development by Dario Amodei, head of Anthropic. Video: https://www.youtube.com/watch?v=f-D4266zN_U\n"
                   "2. \"AIs might overthrow the government within a year – Paul Christiano\", a 99-minute interview of "
                   "Paul Christiano (head of the Alignment Research Center, member of OpenAI's board, speaking for "
                   "himself) by Dwarkesh Patel. Video: https://www.youtube.com/watch?v=SyHM5hNPAEo\n"
                   "The text below is the subtitles of both, with timestamps."),
        "text": lambda: file_text("ai_reviews_out/vision-007/source.txt"),
    },
    "vision-008": {
        "subject": "this post", "question": "what future do these letters hope for, and what do they fear?",
        "extra": ("- The post belongs to its author and the letters to their writer: quote only short phrases (under 15 words "
                  "each) and only where they matter. Retell everything else in your own words.\n"
                  "- The letters are full of swearing and crude jokes, some about women. Describe their tone; do not repeat "
                  "the swearing or the insults.\n"
                  "- The letter writer is not named and must stay unnamed. One private person's name was removed by the "
                  "archive.\n"
                  "- Dates, the Swiss experiment, the citizenship, the sale of the company and the Sam Altman quotation are "
                  "as written in the post. Treat them as claims, not facts."),
        "source": ("«ББД: ДВА ВАРИАНТА» (\"UBI: two outcomes\"), a post by Olga Uskova on her VKontakte page, December 2026, "
                   "in Russian, about 640 words. https://vk.ru/wall515330305_380452\n"
                   "Uskova writes a short frame and quotes two letters from an entrepreneur she knows: the first, dated "
                   "2019, about leaving work for money and moving to Switzerland for a basic income; the second, some years "
                   "later. Between them she quotes Sam Altman on basic income. The text below is the full post."),
        "text": lambda: file_text("ai_reviews_out/vision-008/source.txt"),
    },
    "vision-009": {
        "subject": "this blog post", "question": "what future does this post hope for, and what does it fear?",
        "extra": ("- The post belongs to its author: quote only short phrases (under 15 words each) and only where they "
                  "matter. Retell everything else in your own words.\n"
                  "- The post takes one side in the war between Russia and Ukraine and makes claims about other countries "
                  "and groups of people. Describe his framing as his, without taking a side, and be equally strict with "
                  "every side's claims.\n"
                  "- Figures and claims about history, sanctions and other people are the author's. Treat them as claims, "
                  "not facts.\n"
                  "- The text is a plain-text copy of the web page: links and photos are not included."),
        "source": ("«ВАЛИТЬ ИЛИ НЕТ ™» (\"To leave or not\"), a Russian-language blog post by Evgeny Chereshnev, who "
                   "describes himself as an international top manager, engineer, inventor and author of a book on staying "
                   "human in the age of AI. Published 14 October 2022, about 5,800 words: why he and his family did not "
                   "leave Russia, family memory, strong family lines, and emigration. "
                   "https://blog.cheresh.me/2022/10/14/togo-nottogo/\n"
                   "The text below is the full text of the post, in Russian."),
        "text": lambda: file_text("ai_reviews_out/vision-009/source.txt"),
    },
    "vision-010": {
        "subject": "this blog post", "question": "what future does this post hope for, and what does it fear?",
        "extra": ("- The posts belong to their author: quote only short phrases (under 15 words each) and only where "
                  "they matter. Retell everything else in your own words.\n"
                  "- The post takes one side in the war between Russia and Ukraine and makes many claims about other "
                  "countries and people. Describe his framing as his, without taking a side, and be equally strict with "
                  "every side's claims.\n"
                  "- Figures, events, quotations and forecasts are the author's claims. Many events of 2026 may be after "
                  "your knowledge; do not confirm or deny them from guesswork, and say when you cannot check something.\n"
                  "- The text is a plain-text copy of the web pages: links, photos and charts are not included.\n"
                  "- Name public figures as the post does; do not add claims about them of your own."),
        "source": ("«ЗВЁЗДНЫЕ ВОЙНЫ ЭПИЗОД 09/2026: КРАСНАЯ НАДЕЖДА» (\"Star Wars Episode 09/2026: Red Hope\"), a "
                   "Russian-language blog post by Evgeny Chereshnev, who describes himself as an international top "
                   "manager, engineer, inventor and author of a book on staying human in the age of AI. Published "
                   "25 September 2026, about 15,000 words: the wars of 2026, the race for chips, energy and AI, Europe, "
                   "Russia and Ukraine, AI in war, and forecasts for 2026-2027. "
                   "https://blog.cheresh.me/2026/09/25/war-ukraine-russia-usa-iran-china-september2026status/\n"
                   "The text below is the full text of the post, in Russian."),
        "text": lambda: file_text("ai_reviews_out/vision-010/source.txt"),
    },
    "clay-house-almaty": {  # vision 14
        "subject": "this video", "question": "what future does this video show or hope for?",
        "extra": ("- The captions belong to the channel: quote only short phrases (under 15 words each) and only where "
                  "they matter. Retell everything else in your own words.\n"
                  "- You read automatic captions only; you do not see or hear the video. They mishear words and rarely "
                  "mark who is speaking (the husband, the wife or the interviewer). Work it out from context, and say so "
                  "when you are unsure.\n"
                  "- The archive replaced the couple's names with [муж] (husband) and [жена] (wife). Do not name them.\n"
                  "- Costs, sizes, building claims and sums are the couple's own. Treat them as claims, not facts."),
        "source": ("«Глина, солома и любовь: Супруги из Алматы 10 лет лепили сказочный дом» (\"Clay, Straw and Love: a "
                   "Couple from Almaty Spent 10 Years Moulding a Fairy-Tale House\"), a 34-minute house tour and "
                   "interview in Russian by Kursiv Media, published on 2026-05-21, about a cob house in the mountains of "
                   "Almaty, Kazakhstan. Video: https://www.youtube.com/watch?v=X4LjG9DrLG8\n"
                   "The text below is YouTube's automatic Russian captions, with timestamps."),
        "text": lambda: file_text("ai_reviews_out/clay-house-almaty/source-for-reviewers.txt"),
    },
    "essay-008-mollick": {  # essay 8
        "subject": "this article", "question": "what future does this article show, and for whom?",
        "extra": ("- The article belongs to its author: quote only short phrases (under 15 words each), three at most, and "
                  "only where they matter. Retell everything else in your own words.\n"
                  "- You read the text only. You do not see the films, the game, the brass machine or the jobs map; the "
                  "three images are described by the archive in square brackets.\n"
                  "- Several AI models are named, and one of them may come from the company that made you. Say so if it "
                  "does, and be equally strict with all of them.\n"
                  "- Figures, costs and test results are the author's claims, many of them produced and graded by AI. "
                  "Treat them as claims, not facts. The events may be after your knowledge; do not confirm or deny them "
                  "from guesswork."),
        "source": ("\"Machines I Built in My Sleep\", an article by Ethan Mollick, a professor at the Wharton School who "
                   "studies AI, work and education, in his newsletter One Useful Thing, December 2026, in English. "
                   "https://www.oneusefulthing.org/p/machines-i-built-in-my-sleep\n"
                   "The text below is the full text of the article."),
        "text": lambda: file_text("ai_reviews_out/essay-008-mollick/source.txt"),
    },
    # vision-002 (a song by another author, Oles Schastlivy) and vision-003 (Ivan's prayers, which mention
    # other people) are not here yet: their source texts are not in the repo. Add them once the author
    # says what the models should read.
}


def template() -> str:
    m = re.search(r"```text\n(.*?)```", PROMPT_FILE.read_text(encoding="utf-8"), re.S)
    if not m:
        raise SystemExit(f"no ```text block in {PROMPT_FILE}")
    return m.group(1).strip()


def build_prompt(tid: str) -> str:
    t = TARGETS[tid]
    return (template()
            .replace("{source}", t["source"])
            .replace("{subject}", t["subject"])
            .replace("{question}", t["question"])
            .replace("{extra_rules}", t["extra"])
            .replace("{date}", date.today().isoformat())
            .replace("{text}", t["text"]()))


def api_key() -> str:
    key = os.environ.get("OPENROUTER_API_KEY", "").strip()
    env = ROOT / ".env"
    if not key and env.exists():
        for line in env.read_text(encoding="utf-8").splitlines():
            if line.strip().startswith("OPENROUTER_API_KEY="):
                key = line.split("=", 1)[1].strip().strip('"').strip("'")
    if not key:
        raise SystemExit("No key: set OPENROUTER_API_KEY or put OPENROUTER_API_KEY=... in .env at the repo root.")
    return key


def request(path: str, key: str | None = None, body: dict | None = None, timeout: int = 900) -> dict:
    # No HTTP-Referer or X-Title: nothing about the project or its author goes to OpenRouter's app rankings.
    headers = {"Content-Type": "application/json"}
    if key:
        headers["Authorization"] = f"Bearer {key}"
    data = json.dumps(body).encode("utf-8") if body is not None else None
    req = urllib.request.Request(API + path, data=data, headers=headers, method="POST" if data else "GET")
    with urllib.request.urlopen(req, timeout=timeout) as resp:
        return json.loads(resp.read().decode("utf-8"))


def catalogue() -> dict[str, dict]:
    return {m["id"]: m for m in request("/models")["data"]}


def price(model: dict) -> tuple[float, float]:
    p = model.get("pricing", {})
    return float(p.get("prompt", 0)) * 1e6, float(p.get("completion", 0)) * 1e6


def jobs(targets: list[str], models: list[str]) -> list[tuple[str, str]]:
    out = []
    for tid in targets:
        allowed = TARGETS[tid].get("models", list(MODELS))
        out += [(tid, m) for m in models if m in allowed]
    return out


def summary() -> None:
    recs = [json.loads(p.read_text(encoding="utf-8")) for p in sorted(OUT.glob("*/*.json"))
            if not p.name.endswith(".ru.json")]
    if not recs:
        print("no results yet")
        return
    print(f"{'target':11} {'model':9} {'finish':8} {'out tok':>8} {'reason':>7} {'words':>6} {'cost $':>8} {'secs':>6}")
    for r in recs:
        print(f"{r['target']:11} {r['key']:9} {str(r['finish_reason']):8} {r['completion_tokens']:>8} "
              f"{r['reasoning_tokens']:>7} {r['words']:>6} {r['cost']:>8.4f} {r['seconds']:>6.0f}")
    toks = sorted(r["completion_tokens"] for r in recs)
    p95 = toks[min(len(toks) - 1, int(round(0.95 * (len(toks) - 1))))]
    print(f"\n{len(recs)} answers, total ${sum(r['cost'] for r in recs):.4f}; output tokens mean "
          f"{statistics.mean(toks):.0f}, p95 {p95}, max {toks[-1]}")


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--targets", default="all", help="comma-separated target ids, or 'all'")
    ap.add_argument("--models", default=",".join(MODELS), help="comma-separated: " + ",".join(MODELS))
    ap.add_argument("--dry-run", action="store_true", help="write prompts and estimate cost, make no paid calls")
    ap.add_argument("--force", action="store_true", help="redo answers that already exist")
    ap.add_argument("--cap", type=float, default=SPEND_CAP, help="spend cap in dollars for this run")
    ap.add_argument("--list", action="store_true")
    ap.add_argument("--summary", action="store_true")
    a = ap.parse_args()

    if a.list:
        for tid, t in TARGETS.items():
            print(tid, "->", ",".join(t.get("models", list(MODELS))))
        return 0
    if a.summary:
        summary()
        return 0

    targets = list(TARGETS) if a.targets == "all" else a.targets.split(",")
    models = a.models.split(",")
    for t in targets:
        if t not in TARGETS:
            raise SystemExit(f"unknown target {t}; see --list")
    for m in models:
        if m not in MODELS:
            raise SystemExit(f"unknown model {m}; choose from {','.join(MODELS)}")

    cat = catalogue()
    for m in models:
        if MODELS[m]["id"] not in cat:
            raise SystemExit(f"{MODELS[m]['id']} is not on OpenRouter any more; update MODELS")

    todo = jobs(targets, models)
    prompts = {tid: build_prompt(tid) for tid in targets}
    for tid, text in prompts.items():
        (OUT / tid).mkdir(parents=True, exist_ok=True)
        (OUT / tid / "prompt.txt").write_text(text, encoding="utf-8")

    est_total = 0.0
    for tid, m in todo:
        pin, pout = price(cat[MODELS[m]["id"]])
        est = len(prompts[tid]) / 3.5 / 1e6 * pin + 8000 / 1e6 * pout  # ~8k output incl. reasoning
        est_total += est
        if a.dry_run:
            print(f"{tid:11} {m:9} prompt ~{len(prompts[tid]) / 3.5:,.0f} tok  est ${est:.3f}")
    print(f"{len(todo)} calls, estimated ${est_total:.2f} (cap ${a.cap:.2f})")
    if a.dry_run:
        print(f"prompts written to {OUT}")
        return 0

    key = api_key()
    spent, length_stops, failures = 0.0, 0, 0
    for tid, m in todo:
        md, js = OUT / tid / f"{m}.md", OUT / tid / f"{m}.json"
        if js.exists() and not a.force:
            old = json.loads(js.read_text(encoding="utf-8"))
            if old.get("finish_reason") != "length" and not old.get("failure"):
                print(f"skip {tid} {m} (done)")
                continue
        if spent >= a.cap:
            print(f"STOP: spend cap ${a.cap:.2f} reached (${spent:.4f})")
            break
        spec = MODELS[m]
        max_tokens = min(spec["max_tokens"], CEILING.get(m, spec["max_tokens"]))
        body = {
            "model": spec["id"],
            "messages": [{"role": "user", "content": prompts[tid]}],
            "max_tokens": max_tokens,
            "reasoning": {"effort": "medium"},
            "usage": {"include": True},
        }
        print(f"call {tid} {m} ({spec['id']}) ...", flush=True)
        t0 = time.time()
        try:
            r = request("/chat/completions", key, body)
        except urllib.error.HTTPError as e:
            failures += 1
            print(f"  HTTP {e.code}: {e.read().decode('utf-8', 'replace')[:300]}")
            if failures >= MAX_FAILURES:
                print("STOP: 3 failures")
                break
            continue
        secs = time.time() - t0
        choice = (r.get("choices") or [{}])[0]
        content = ((choice.get("message") or {}).get("content") or "").strip()
        finish = choice.get("finish_reason")
        usage = r.get("usage") or {}
        cost = float(usage.get("cost") or 0)
        spent += cost
        words = len(content.split())
        rec = {
            "target": tid, "key": m, "model_requested": spec["id"], "model": r.get("model"),
            "provider": r.get("provider"), "id": r.get("id"), "date": date.today().isoformat(),
            "finish_reason": finish, "native_finish_reason": choice.get("native_finish_reason"),
            "prompt_tokens": usage.get("prompt_tokens", 0), "completion_tokens": usage.get("completion_tokens", 0),
            "reasoning_tokens": (usage.get("completion_tokens_details") or {}).get("reasoning_tokens", 0) or 0,
            "cost": cost, "seconds": round(secs, 1), "words": words, "max_tokens": max_tokens,
        }
        print(f"  finish={finish} out={rec['completion_tokens']} reasoning={rec['reasoning_tokens']} "
              f"words={words} ${cost:.4f} {secs:.0f}s  (run total ${spent:.4f})")
        if finish == "length":
            length_stops += 1
        if not content or words > MAX_WORDS:
            failures += 1
            print(f"  FAILURE: {'empty answer' if not content else f'{words} words, runaway'}")
            rec["failure"] = True
        md.write_text(content + "\n", encoding="utf-8")
        js.write_text(json.dumps(rec, ensure_ascii=False, indent=2), encoding="utf-8")
        if length_stops >= MAX_LENGTH_STOPS:
            print("STOP: 3 answers cut by the token limit")
            break
        if failures >= MAX_FAILURES:
            print("STOP: 3 failures")
            break
    print(f"run spent ${spent:.4f}")
    summary()
    return 0


if __name__ == "__main__":
    sys.exit(main())
