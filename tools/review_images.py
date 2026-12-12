"""Generate one image per AI review through the OpenRouter Images API.

Prompts come from docs/review-images/prompts.json (written by Claude from each review).
Full-resolution images go to the git-ignored review_images_full/<model-key>/<slug>.<ext>,
with a .json record beside each (model, cost, size, time). Web WebP copies are made later.

  python -I -u tools/review_images.py --models qwen3 --reviews 1,24,37 --dry-run
  python -I -u tools/review_images.py --models qwen3,seedream,nano3 --reviews 1,24,37 --cap 1
"""
import argparse
import base64
import json
import os
import sys
import time
import urllib.error
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PROMPTS = ROOT / "docs" / "review-images" / "prompts.json"
OUT = ROOT / "review_images_full"
API = "https://openrouter.ai/api/v1/images"

# Per-image price in USD for a 16:9 image at about 2K, checked on OpenRouter 2026-12-12.
# Token-priced models (Gemini, GPT Image) are estimates; the real cost comes from usage.cost.
MODELS = {
    "qwen3": {"id": "qwen/qwen-image-3", "params": {"resolution": "2K", "aspect_ratio": "16:9"}, "est": 0.03},
    "seedream": {"id": "bytedance-seed/seedream-5-0-flash", "params": {"resolution": "2K", "aspect_ratio": "16:9"}, "est": 0.018},
    "nano3": {"id": "google/gemini-nano-banana-3", "params": {"resolution": "2K", "aspect_ratio": "16:9"}, "est": 0.05},
    "klein": {"id": "black-forest-labs/flux-3-image-klein", "params": {"resolution": "2K", "aspect_ratio": "16:9"}, "est": 0.014},
    "gemini31": {"id": "google/gemini-3.1-flash-image", "params": {"resolution": "2K", "aspect_ratio": "16:9"}, "est": 0.10},
    "gptflare": {"id": "openai/gpt-image-2.5-flare", "params": {"aspect_ratio": "16:9", "quality": "high", "output_format": "png"}, "est": 0.15},
}

# The author's rule (2026-12-12): each review's image is drawn by a model of the reviewer's own family.
# Chinese reviewers (QWEN, DeepSeek) -> Seedream; Gemini and Claude -> Gemini image; GPT/ChatGPT -> GPT Image.
FAMILY = [("qwen", "seedream"), ("deepseek", "seedream"), ("gemini", "gemini31"), ("claude", "gemini31"),
          ("chatgpt", "gptflare"), ("gpt", "gptflare")]


def model_for(slug: str) -> str:
    name = slug.split("-", 1)[1]
    for fam, key in FAMILY:
        if name.startswith(fam):
            return key
    raise SystemExit(f"no model family for {slug}")


def api_key() -> str:
    key = os.environ.get("OPENROUTER_API_KEY", "").strip()
    env = ROOT / ".env"
    if not key and env.exists():
        for line in env.read_text(encoding="utf-8").splitlines():
            if line.strip().startswith("OPENROUTER_API_KEY="):
                key = line.split("=", 1)[1].strip().strip('"').strip("'")
    if not key:
        raise SystemExit("No key: set OPENROUTER_API_KEY or put it in .env at the repo root.")
    return key


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--models", default="auto", help="'auto' (by reviewer family) or comma-separated keys")
    ap.add_argument("--reviews", default="all", help="comma-separated review numbers, or 'all'")
    ap.add_argument("--cap", type=float, default=5.0, help="spend cap in dollars for this run")
    ap.add_argument("--dry-run", action="store_true")
    ap.add_argument("--force", action="store_true", help="redo images that already exist")
    a = ap.parse_args()

    prompts = json.loads(PROMPTS.read_text(encoding="utf-8"))
    if a.reviews != "all":
        want = {int(x) for x in a.reviews.split(",")}
        prompts = [p for p in prompts if p["review"] in want]
    if a.models == "auto":
        jobs = [(model_for(p["slug"]), p) for p in prompts]
    else:
        models = a.models.split(",")
        for m in models:
            if m not in MODELS:
                raise SystemExit(f"unknown model {m}; choose from {','.join(MODELS)}")
        jobs = [(m, p) for m in models for p in prompts]
    jobs = [(m, p) for m, p in jobs if a.force or not (OUT / m / f"{p['slug']}.json").exists()]
    est = sum(MODELS[m]["est"] for m, _ in jobs)
    print(f"{len(jobs)} images, estimated ${est:.2f} (cap ${a.cap:.2f})", flush=True)
    if a.dry_run:
        for m, p in jobs:
            print(f"  {m:9} review {p['review']:>2} {p['slug']}")
        return 0

    key = api_key()
    spent, fails, t0 = 0.0, 0, time.time()
    for i, (m, p) in enumerate(jobs, 1):
        spec = MODELS[m]
        folder = OUT / m
        folder.mkdir(parents=True, exist_ok=True)
        rec_path = folder / f"{p['slug']}.json"
        if rec_path.exists() and not a.force:
            print(f"[{i}/{len(jobs)}] {m} review {p['review']}: exists, skipped", flush=True)
            continue
        if spent >= a.cap:
            print(f"cap reached at ${spent:.4f}; stopping", flush=True)
            break
        body = {"model": spec["id"], "prompt": p["prompt"], "n": 1, **spec["params"]}
        req = urllib.request.Request(API, data=json.dumps(body).encode("utf-8"), method="POST",
                                     headers={"Content-Type": "application/json", "Authorization": f"Bearer {key}"})
        t = time.time()
        print(f"[{i}/{len(jobs)}] {m} review {p['review']} ({p['slug']}) ...", flush=True)
        try:
            with urllib.request.urlopen(req, timeout=600) as resp:
                r = json.loads(resp.read().decode("utf-8"))
        except urllib.error.HTTPError as e:
            fails += 1
            print(f"  HTTP {e.code}: {e.read().decode('utf-8', 'replace')[:400]}", flush=True)
            if fails >= 3:
                print("3 failures; stopping", flush=True)
                break
            continue
        item = r["data"][0]
        media = item.get("media_type", "image/png")
        ext = {"image/png": "png", "image/jpeg": "jpg", "image/webp": "webp"}.get(media, "png")
        raw = base64.b64decode(item["b64_json"])
        img_path = folder / f"{p['slug']}.{ext}"
        img_path.write_bytes(raw)
        usage = r.get("usage", {}) or {}
        cost = float(usage.get("cost") or 0)
        spent += cost
        size = ""
        try:
            from PIL import Image  # optional, only to record pixel size
            with Image.open(img_path) as im:
                size = f"{im.width}x{im.height}"
        except Exception:
            pass
        rec = {"review": p["review"], "slug": p["slug"], "key": m, "model": spec["id"], "params": spec["params"],
               "file": img_path.name, "media_type": media, "bytes": len(raw), "size": size, "cost": cost,
               "usage": usage, "seconds": round(time.time() - t, 1), "prompt": p["prompt"]}
        rec_path.write_text(json.dumps(rec, ensure_ascii=False, indent=1), encoding="utf-8")
        print(f"  saved {img_path.relative_to(ROOT)} {size} {len(raw)//1024} KB ${cost:.4f} {rec['seconds']}s "
              f"(run total ${spent:.4f}, elapsed {time.time()-t0:.0f}s)", flush=True)
    print(f"run spent ${spent:.4f}", flush=True)
    return 0


if __name__ == "__main__":
    sys.exit(main())
