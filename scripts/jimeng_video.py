"""
即梦视频 (火山引擎 ARK / Seedance) i2v 生成脚本

用法:
  python scripts/jimeng_video.py --episode series/001-rejected-luna/episodes/ep001
  python scripts/jimeng_video.py --episode <dir> --shots s001,s005 --duration 5

输入:
  <episode>/shots.json
  <episode>/images/<shot_id>.png  (作为首帧)

输出:
  <episode>/videos/<shot_id>.mp4

ARK Seedance 是异步任务,提交后轮询。文档:
  https://www.volcengine.com/docs/82379/1521757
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
MODEL = env("JIMENG_VIDEO_MODEL", "doubao-seedance-1-0-pro-250528")
API_KEY = env("VOLC_ARK_API_KEY")

CAMERA_ZH = {
    "close-up": "镜头保持特写不动",
    "medium": "镜头保持中景缓慢呼吸式微动",
    "wide": "镜头缓慢拉远展现全景",
    "over-the-shoulder": "越肩视角,镜头微微推进",
    "tracking": "镜头水平跟随人物平滑移动",
    "dolly-in": "镜头缓慢推进,逐渐逼近人物",
    "dolly-out": "镜头缓慢后拉,逐渐远离",
    "dutch-angle": "镜头保持倾斜构图,15 度倾角",
}


def build_motion_prompt(shot: dict) -> str:
    cam = CAMERA_ZH.get(shot.get("camera", ""), "镜头平稳呼吸感")
    action = shot.get("action", "")
    mood = shot.get("mood", "")
    return f"{cam}。{action}。情绪氛围:{mood}。电影感运镜,流畅自然。"


@retry(stop=stop_after_attempt(3), wait=wait_exponential(min=2, max=20))
def submit_task(image_b64: str, prompt: str, duration: int) -> str:
    url = f"{ARK_BASE}/contents/generations/tasks"
    headers = {
        "Authorization": f"Bearer {API_KEY}",
        "Content-Type": "application/json",
    }
    payload = {
        "model": MODEL,
        "content": [
            {"type": "text", "text": f"{prompt} --duration {duration} --ratio 16:9"},
            {
                "type": "image_url",
                "image_url": {"url": f"data:image/png;base64,{image_b64}"},
                "role": "first_frame",
            },
        ],
    }
    r = requests.post(url, headers=headers, json=payload, timeout=60)
    if r.status_code >= 400:
        raise RuntimeError(f"submit error {r.status_code}: {r.text[:500]}")
    return r.json()["id"]


def poll_task(task_id: str, timeout_sec: int = 300) -> str:
    url = f"{ARK_BASE}/contents/generations/tasks/{task_id}"
    headers = {"Authorization": f"Bearer {API_KEY}"}
    deadline = time.time() + timeout_sec
    while time.time() < deadline:
        r = requests.get(url, headers=headers, timeout=30)
        if r.status_code >= 400:
            raise RuntimeError(f"poll error {r.status_code}: {r.text[:500]}")
        body = r.json()
        status = body.get("status")
        if status == "succeeded":
            return body["content"]["video_url"]
        if status == "failed":
            raise RuntimeError(f"task failed: {body.get('error')}")
        time.sleep(5)
    raise TimeoutError(f"task {task_id} did not finish in {timeout_sec}s")


def download(url: str, out: Path) -> None:
    r = requests.get(url, stream=True, timeout=120)
    r.raise_for_status()
    with out.open("wb") as f:
        for chunk in r.iter_content(chunk_size=8192):
            f.write(chunk)


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--episode", required=True)
    ap.add_argument("--shots", help="comma-separated shot ids; default: all")
    ap.add_argument("--duration", type=int, default=5, choices=[5, 10])
    args = ap.parse_args()

    if not API_KEY:
        log("[FATAL] VOLC_ARK_API_KEY missing in .env")
        return 2

    ep = episode_dir(args.episode)
    shots = load_json(ep / "shots.json")["shots"]
    videos_dir = ep / "videos"
    videos_dir.mkdir(exist_ok=True)

    wanted = set(args.shots.split(",")) if args.shots else None
    tasks = [s for s in shots if not wanted or s["shot_id"] in wanted]

    log(f"[INFO] {len(tasks)} shot(s) to render, {args.duration}s each")
    log(f"[INFO] estimated cost: ¥{len(tasks) * 1.0:.2f}")

    failed: list[dict] = []
    for i, shot in enumerate(tasks, 1):
        sid = shot["shot_id"]
        img = ep / "images" / f"{sid}.png"
        out_mp4 = videos_dir / f"{sid}.mp4"
        if out_mp4.exists():
            log(f"[SKIP] {sid} already exists ({i}/{len(tasks)})")
            continue
        if not img.exists():
            log(f"[FAIL] {sid}: image not found ({img})")
            failed.append({"shot_id": sid, "error": "missing image"})
            continue
        try:
            b64 = base64.b64encode(img.read_bytes()).decode("ascii")
            motion = build_motion_prompt(shot)
            log(f"[POST] {sid} submitting... ({i}/{len(tasks)})")
            tid = submit_task(b64, motion, args.duration)
            log(f"[POLL] {sid} task={tid}")
            video_url = poll_task(tid)
            download(video_url, out_mp4)
            log(f"[OK]   {sid} ✅ ({out_mp4.stat().st_size // 1024} KB)")
        except Exception as e:
            log(f"[FAIL] {sid}: {e}")
            failed.append({"shot_id": sid, "error": str(e)})

    if failed:
        dump_json(videos_dir / "_failed.json", failed)
        log(f"\n[DONE] {len(tasks) - len(failed)}/{len(tasks)} ok, {len(failed)} failed")
        return 1
    log(f"\n[DONE] all {len(tasks)} videos rendered ✅")
    return 0


if __name__ == "__main__":
    sys.exit(main())
