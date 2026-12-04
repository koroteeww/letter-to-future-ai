"""Check the published site for the things search engines and AI agents rely on.

Fetches live pages and verifies: machine-readable files are served, every JSON-LD block
parses and has the expected fields, language versions link to each other, the FAQ's
structured data matches its visible questions, and links in README.md and llms.txt resolve.

Usage:
    python tools/check_site.py            # check https://koroteeww.github.io/letter-to-future-ai/
    python tools/check_site.py --no-links # skip the slower link check
Exit code 0 means every check passed.
"""

from __future__ import annotations

import html
import json
import re
import ssl
import sys
import urllib.error
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SITE = "https://koroteeww.github.io/letter-to-future-ai/"
UA = {"User-Agent": "letter-to-future-ai-site-check/1.0"}

# Verify against certifi's CA bundle when it is installed. On Windows, urllib otherwise
# reads the system store, and a stale intermediate there (such as the ISRG Root X2
# cross-signature that expired in September 2025) makes valid sites fail as "expired".
try:
    import certifi

    SSL_CONTEXT = ssl.create_default_context(cafile=certifi.where())
except ImportError:
    SSL_CONTEXT = ssl.create_default_context()

failures: list[str] = []


def fail(msg: str) -> None:
    failures.append(msg)
    print("FAIL", msg)


def fetch(url: str) -> tuple[int, str]:
    req = urllib.request.Request(url, headers=UA)
    try:
        with urllib.request.urlopen(req, timeout=30, context=SSL_CONTEXT) as r:
            return r.status, r.read().decode("utf-8", "replace")
    except urllib.error.HTTPError as e:
        return e.code, ""
    except Exception as e:  # network errors count as failures
        return 0, str(e)


def status(url: str, retry: bool = True) -> int:
    req = urllib.request.Request(url, headers=UA, method="HEAD")
    try:
        with urllib.request.urlopen(req, timeout=30, context=SSL_CONTEXT) as r:
            return r.status
    except urllib.error.HTTPError as e:
        if e.code in (403, 405):  # some hosts refuse HEAD
            return fetch(url)[0]
        return e.code
    except Exception:
        # A long run of requests sometimes drops one connection; try once more.
        return status(url, retry=False) if retry else 0


def graph(page_html: str, url: str) -> list[dict]:
    nodes: list[dict] = []
    blocks = re.findall(r'<script type="application/ld\+json">(.*?)</script>', page_html, re.S)
    if not blocks:
        fail(f"{url}: no JSON-LD")
    for block in blocks:
        try:
            data = json.loads(block)
        except json.JSONDecodeError as e:
            fail(f"{url}: JSON-LD does not parse ({e})")
            continue
        nodes.extend(data.get("@graph", [data]))
    return nodes


def main_node(nodes: list[dict], url: str) -> dict:
    for n in nodes:
        if str(n.get("@id", "")).endswith("#main"):
            return n
    fail(f"{url}: no main page node")
    return {}


def hreflang(page_html: str) -> dict[str, str]:
    return {m.group(1): m.group(2) for m in re.finditer(r'<link rel="alternate" hreflang="([^"]+)" href="([^"]+)"', page_html)}


def check_files() -> None:
    for path in ("robots.txt", "llms.txt", "llms-full.txt", "llms-full.ru.txt", "sitemap.xml"):
        code = status(SITE + path)
        if code != 200:
            fail(f"{path}: HTTP {code}")
    code, robots = fetch(SITE + "robots.txt")
    if "Sitemap:" not in robots or "GPTBot" not in robots:
        fail("robots.txt: missing sitemap line or AI crawler entries")


def check_pages() -> None:
    expectations = {
        "": {"@type": "CollectionPage"},
        "letters/001-the-dream.html": {"@type": "CreativeWork", "author": True},
        "films/001-my-blooming-homeland.html": {"@type": "VideoObject", "video": True},
        "art/videos/001-i-will-build-a-house.html": {"@type": "VideoObject", "video": True, "author": True},
        "essays/004-where-the-children-are-looking.html": {"@type": "Article", "creator": "Codex (GPT-6)"},
        "reviews/002-qwen.html": {"@type": "Article", "creator": "QWEN"},
        "about.html": {"@type": "ProfilePage"},
        "faq.html": {"@type": "FAQPage"},
        "art/chosen/": {"@type": "ImageGallery"},
    }
    for path, exp in expectations.items():
        url = SITE + path
        code, body = fetch(url)
        if code != 200:
            fail(f"{url}: HTTP {code}")
            continue
        nodes = graph(body, url)
        person = [n for n in nodes if n.get("@type") == "Person"]
        if not person or "Vano Karade" not in person[0].get("alternateName", []) or not person[0].get("sameAs"):
            fail(f"{url}: Person node incomplete")
        node = main_node(nodes, url)
        if node.get("@type") != exp["@type"]:
            fail(f"{url}: type {node.get('@type')} != {exp['@type']}")
        for key in ("url", "name", "inLanguage", "license", "isPartOf"):
            if not node.get(key):
                fail(f"{url}: main node missing {key}")
        if exp.get("author") and "author" not in node:
            fail(f"{url}: missing author")
        if exp.get("creator"):
            creator = node.get("creator", {})
            if creator.get("name") != exp["creator"] or "author" in node:
                fail(f"{url}: AI page should name {exp['creator']} as creator and no author")
            if "editor" not in node:
                fail(f"{url}: AI page missing editor")
        if exp.get("video"):
            for key in ("uploadDate", "duration", "thumbnailUrl", "embedUrl", "contentUrl"):
                if not node.get(key):
                    fail(f"{url}: VideoObject missing {key}")
        if exp["@type"] == "FAQPage":
            questions = [q["name"] for q in node.get("mainEntity", [])]
            headings = [html.unescape(re.sub(r"<[^>]+>", "", h)).strip() for h in re.findall(r"<h2[^>]*>(.*?)</h2>", body, re.S)]
            if not questions:
                fail(f"{url}: FAQPage has no questions")
            for q in questions:
                if q not in headings:
                    fail(f"{url}: FAQ question not on the page: {q}")
        print("ok  ", url)


def check_hreflang() -> None:
    pairs = [
        ("letters/001-the-dream.html", "letters/001-the-dream.ru.html", "ru"),
        ("faq.html", "faq.ru.html", "ru"),
        ("essays/001-what-i-saw.html", "essays/001-what-i-saw.ar.html", "ar"),
        ("essays/005-behind-the-yellow-line.html", "essays/005-behind-the-yellow-line.ar.html", "ar"),
        ("visions/005-joe-hattab-china-ai.html", "visions/005-joe-hattab-china-ai.ar.html", "ar"),
    ]
    for en, other, lang in pairs:
        _, en_html = fetch(SITE + en)
        _, other_html = fetch(SITE + other)
        if hreflang(en_html).get(lang) != SITE + other:
            fail(f"{en}: hreflang {lang} should point to {other}")
        if hreflang(other_html).get("en") != SITE + en:
            fail(f"{other}: hreflang en should point to {en}")
    _, solo = fetch(SITE + "essays/")
    if hreflang(solo):
        fail("essays/: index page should have no hreflang links")
    print("ok   hreflang pairs")


def check_links() -> None:
    urls: set[str] = set()
    llms = (ROOT / "llms.txt").read_text(encoding="utf-8")
    urls.update(re.findall(r"\((https?://[^)\s]+)\)", llms))
    readme = (ROOT / "README.md").read_text(encoding="utf-8")
    for target in re.findall(r"\]\(([^)\s]+)\)", readme) + re.findall(r'href="([^"]+)"', readme):
        if target.startswith("#"):
            continue
        if target.startswith("http"):
            urls.add(target)
            continue
        path = target.split("#")[0]
        if not (ROOT / path).exists():
            fail(f"README.md: link target not in repo: {target}")
    for url in sorted(urls):
        code = status(url)
        if code != 200:
            fail(f"link {url}: HTTP {code}")
    print(f"ok   {len(urls)} external links checked")


def main() -> int:
    check_files()
    check_pages()
    check_hreflang()
    if "--no-links" not in sys.argv[1:]:
        check_links()
    print(f"\n{len(failures)} failure(s)")
    return 1 if failures else 0


if __name__ == "__main__":
    sys.exit(main())
