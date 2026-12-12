"""Generate the illustrations for Ivan's letters through the OpenRouter Images API (Seedream).

Prompts come from docs/letter-images/prompts.json (written by Claude from each part of the letter).
Full-resolution images go to the git-ignored letter_images_full/<model-key>/<slug>.<ext>, with a .json
record beside each (model, cost, size, time). Web copies: tools/letter_images_web.py.

  python -I -u tools/letter_images.py --dry-run
  python -I -u tools/letter_images.py --only 001-01-blooming-homesteads --cap 0.1
  python -I -u tools/letter_images.py --cap 1
"""
import argparse
import base64
import json
import sys
import time
import urllib.error
import urllib.request
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from review_images import API, MODELS, api_key  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
PROMPTS = ROOT / "docs" / "letter-images" / "prompts.json"
OUT = ROOT / "letter_images_full"


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--model", default="seedream", help="key from tools/review_images.py MODELS")
    ap.add_argument("--only", default="", help="comma-separated slugs; default all")
    ap.add_argument("--cap", type=float, default=1.0, help="spend cap in dollars for this run")
    ap.add_argument("--dry-run", action="store_true")
    ap.add_argument("--force", action="store_true", help="redo images that already exist")
    a = ap.parse_args()

    spec = MODELS[a.model]
    prompts = json.loads(PROMPTS.read_text(encoding="utf-8"))
    if a.only:
        want = set(a.only.split(","))
        prompts = [p for p in prompts if p["slug"] in want]
    folder = OUT / a.model
    jobs = [p for p in prompts if a.force or not (folder / f"{p['slug']}.json").exists()]
    print(f"{len(jobs)} images with {spec['id']}, estimated ${spec['est'] * len(jobs):.2f} (cap ${a.cap:.2f})",
          flush=True)
    if a.dry_run:
        for p in jobs:
            print(f"  {p['slug']}", flush=True)
        return 0

    key = api_key()
    folder.mkdir(parents=True, exist_ok=True)
    spent, fails, t0 = 0.0, 0, time.time()
    for i, p in enumerate(jobs, 1):
        if spent >= a.cap:
            print(f"cap reached at ${spent:.4f}; stopping", flush=True)
            break
        body = {"model": spec["id"], "prompt": p["prompt"], "n": 1, **spec["params"]}
        req = urllib.request.Request(API, data=json.dumps(body).encode("utf-8"), method="POST",
                                     headers={"Content-Type": "application/json", "Authorization": f"Bearer {key}"})
        t = time.time()
        print(f"[{i}/{len(jobs)}] {p['slug']} ...", flush=True)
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
        for old in folder.glob(p["slug"] + ".*"):
            if old.suffix != ".json":
                old.unlink()
        img_path = folder / f"{p['slug']}.{ext}"
        img_path.write_bytes(raw)
        usage = r.get("usage", {}) or {}
        cost = float(usage.get("cost") or 0)
        spent += cost
        size = ""
        try:
            from PIL import Image
            with Image.open(img_path) as im:
                size = f"{im.width}x{im.height}"
        except Exception:
            pass
        rec = {"letter": p["letter"], "n": p["n"], "slug": p["slug"], "key": a.model, "model": spec["id"],
               "params": spec["params"], "file": img_path.name, "media_type": media, "bytes": len(raw),
               "size": size, "cost": cost, "usage": usage, "seconds": round(time.time() - t, 1),
               "prompt": p["prompt"]}
        (folder / f"{p['slug']}.json").write_text(json.dumps(rec, ensure_ascii=False, indent=1), encoding="utf-8")
        print(f"  saved {img_path.relative_to(ROOT)} {size} {len(raw) // 1024} KB ${cost:.4f} {rec['seconds']}s "
              f"(run total ${spent:.4f}, elapsed {time.time() - t0:.0f}s)", flush=True)
    print(f"run spent ${spent:.4f}", flush=True)
    return 0


if __name__ == "__main__":
    sys.exit(main())
