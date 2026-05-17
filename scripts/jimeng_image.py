"""
即梦 (火山引擎 ARK) 图片生成脚本

用法:
  python scripts/jimeng_image.py --episode series/001-rejected-luna/episodes/ep001
  python scripts/jimeng_image.py --episode <dir> --shots s001,s005,s012
  python scripts/jimeng_image.py --check    # 仅校验环境变量

输入:
  <episode>/prompts/_index.json  — 由 prompt-engineer 生成
  <episode>/prompts/<shot_id>.txt — 每个 shot 的 prompt

输出:
  <episode>/images/<shot_id>.png
  <episode>/images/_failed.json   — 失败任务清单

ARK 端点参考: https://www.volcengine.com/docs/82379
"""
from __future__ import annotations

import argparse
import base64
import sys
import time
from pathlib import Path

import requests
from tenacity import retry, stop_after_attempt, wait_exponential

from _common import dump_json, env, episode_dir, load_json, log

ARK_BASE = env("VOLC_ARK_BASE_URL", "https://ark.cn-beijing.volces.com/api/v3")
MODEL = env("JIMENG_IMAGE_MODEL", "doubao-seedream-3-0-t2i-250415")
API_KEY = env("VOLC_ARK_API_KEY")


@retry(stop=stop_after_attempt(3), wait=wait_exponential(min=2, max=20))
def call_jimeng(prompt: str, aspect: str = "16:9") -> bytes:
    """Call Jimeng image gen via ARK images/generations endpoint. Returns PNG bytes."""
    url = f"{ARK_BASE}/images/generations"
    headers = {
        "Authorization": f"Bearer {API_KEY}",
        "Content-Type": "application/json",
    }
    size = {"16:9": "1280x720", "9:16": "720x1280", "1:1": "1024x1024"}.get(
        aspect, "1280x720"
    )
    payload = {
        "model": MODEL,
        "prompt": prompt,
        "size": size,
        "response_format": "b64_json",
        "n": 1,
    }
    r = requests.post(url, headers=headers, json=payload, timeout=120)
    if r.status_code >= 400:
        raise RuntimeError(f"ARK error {r.status_code}: {r.text[:500]}")
    data = r.json()
    b64 = data["data"][0]["b64_json"]
    return base64.b64decode(b64)


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--episode", help="path to episode dir")
    ap.add_argument("--shots", help="comma-separated shot ids; default: all")
    ap.add_argument("--aspect", default="16:9", choices=["16:9", "9:16", "1:1"])
    ap.add_argument("--check", action="store_true", help="just verify env")
    args = ap.parse_args()

    if args.check:
        if not API_KEY:
            log("[FAIL] VOLC_ARK_API_KEY missing")
            return 2
        log(f"[OK] ARK_BASE={ARK_BASE}")
        log(f"[OK] MODEL={MODEL}")
        log("[OK] API_KEY present")
        return 0

    if not args.episode:
        log("[FATAL] --episode required")
        return 2
    if not API_KEY:
        log("[FATAL] VOLC_ARK_API_KEY missing in .env")
        return 2

    ep = episode_dir(args.episode)
    index_path = ep / "prompts" / "_index.json"
    if not index_path.exists():
        log(f"[FATAL] {index_path} not found. Run prompt-engineer first.")
        return 2

    index = load_json(index_path)
    images_dir = ep / "images"
    images_dir.mkdir(exist_ok=True)

    wanted = set(args.shots.split(",")) if args.shots else None
    tasks = [s for s in index["shots"] if not wanted or s["shot_id"] in wanted]

    log(f"[INFO] {len(tasks)} shot(s) to render at {args.aspect}")
    log(f"[INFO] estimated cost: ¥{len(tasks) * 0.1:.2f}")

    failed: list[dict] = []
    for i, shot in enumerate(tasks, 1):
        sid = shot["shot_id"]
        prompt_file = ep / "prompts" / shot["prompt_file"]
        out_file = images_dir / f"{sid}.png"
        if out_file.exists():
            log(f"[SKIP] {sid} already exists ({i}/{len(tasks)})")
            continue
        try:
            prompt = prompt_file.read_text(encoding="utf-8").strip()
            png = call_jimeng(prompt, aspect=args.aspect)
            out_file.write_bytes(png)
            log(f"[OK]   {sid} ✅ ({i}/{len(tasks)})")
            time.sleep(0.5)  # gentle rate limit
        except Exception as e:
            log(f"[FAIL] {sid}: {e}")
            failed.append({"shot_id": sid, "error": str(e)})

    if failed:
        dump_json(images_dir / "_failed.json", failed)
        log(f"\n[DONE] {len(tasks) - len(failed)}/{len(tasks)} ok, {len(failed)} failed")
        log("See images/_failed.json for details. Do NOT auto-retry — review first.")
        return 1
    log(f"\n[DONE] all {len(tasks)} shots rendered ✅")
    return 0


if __name__ == "__main__":
    sys.exit(main())
