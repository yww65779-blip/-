"""
ffmpeg 最终拼接脚本

用法:
  python scripts/ffmpeg_assemble.py --episode <dir> [--burn-subs]

输入:
  <episode>/shots.json           — 决定 video 顺序
  <episode>/videos/<sid>.mp4     — 即梦 i2v 出的片段
  <episode>/audio/_timeline.json — 配音时间轴
  <episode>/audio/line*.mp3      — 单行配音
  <episode>/subtitles.srt        — 字幕

输出:
  <episode>/final.mp4
"""
from __future__ import annotations

import argparse
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

from _common import episode_dir, load_json, log


def run(cmd: list[str]) -> None:
    log(f"$ {' '.join(cmd)}")
    res = subprocess.run(cmd, capture_output=True, text=True)
    if res.returncode != 0:
        log(res.stderr[-1500:])
        raise RuntimeError(f"ffmpeg failed: {' '.join(cmd[:3])}...")


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--episode", required=True)
    ap.add_argument("--burn-subs", action="store_true", help="burn srt into video")
    ap.add_argument("--bgm", help="path to background music mp3 (optional)")
    args = ap.parse_args()

    if not shutil.which("ffmpeg"):
        log("[FATAL] ffmpeg not installed. apt install ffmpeg")
        return 2

    ep = episode_dir(args.episode)
    shots = load_json(ep / "shots.json")["shots"]
    timeline = load_json(ep / "audio" / "_timeline.json")
    out = ep / "final.mp4"

    with tempfile.TemporaryDirectory() as td:
        tmp = Path(td)

        # 1. concat videos in shots.json order
        concat_list = tmp / "concat.txt"
        with concat_list.open("w") as f:
            for s in shots:
                mp4 = ep / "videos" / f"{s['shot_id']}.mp4"
                if not mp4.exists():
                    log(f"[WARN] missing {mp4.name}, skipping")
                    continue
                f.write(f"file '{mp4.resolve()}'\n")
        video_only = tmp / "video.mp4"
        run([
            "ffmpeg", "-y", "-f", "concat", "-safe", "0",
            "-i", str(concat_list),
            "-c:v", "libx264", "-preset", "medium", "-crf", "20",
            "-pix_fmt", "yuv420p", "-r", "30",
            "-an", str(video_only),
        ])

        # 2. build audio track by placing each line.mp3 at its start time
        # use ffmpeg's adelay + amix
        n = len(timeline["lines"])
        if n == 0:
            log("[FATAL] no audio lines")
            return 2
        inputs: list[str] = []
        filter_parts: list[str] = []
        for i, ln in enumerate(timeline["lines"]):
            inputs += ["-i", str((ep / "audio" / ln["file"]).resolve())]
            delay_ms = int(ln["start"] * 1000)
            filter_parts.append(
                f"[{i}:a]adelay={delay_ms}|{delay_ms},apad[a{i}]"
            )
        labels = "".join(f"[a{i}]" for i in range(n))
        mix = f"{labels}amix=inputs={n}:duration=longest:dropout_transition=0[aout]"
        audio_only = tmp / "voice.m4a"
        run([
            "ffmpeg", "-y", *inputs,
            "-filter_complex", ";".join(filter_parts + [mix]),
            "-map", "[aout]", "-c:a", "aac", "-b:a", "192k",
            str(audio_only),
        ])

        # 3. mux video + voice (+ optional bgm)
        muxed = tmp / "muxed.mp4"
        if args.bgm and Path(args.bgm).exists():
            run([
                "ffmpeg", "-y",
                "-i", str(video_only),
                "-i", str(audio_only),
                "-stream_loop", "-1", "-i", args.bgm,
                "-filter_complex", "[1:a]volume=1.0[v];[2:a]volume=0.10[m];[v][m]amix=inputs=2:duration=first[a]",
                "-map", "0:v", "-map", "[a]",
                "-c:v", "copy", "-c:a", "aac", "-b:a", "192k",
                "-shortest", str(muxed),
            ])
        else:
            run([
                "ffmpeg", "-y",
                "-i", str(video_only),
                "-i", str(audio_only),
                "-map", "0:v", "-map", "1:a",
                "-c:v", "copy", "-c:a", "aac", "-b:a", "192k",
                "-shortest", str(muxed),
            ])

        # 4. burn subs (optional)
        if args.burn_subs and (ep / "subtitles.srt").exists():
            run([
                "ffmpeg", "-y", "-i", str(muxed),
                "-vf", f"subtitles={ep / 'subtitles.srt'}:force_style='FontSize=22,OutlineColour=&H40000000,BorderStyle=3'",
                "-c:a", "copy", str(out),
            ])
        else:
            shutil.copy(muxed, out)

    size_mb = out.stat().st_size / 1024 / 1024
    log(f"\n[DONE] {out} ({size_mb:.1f} MB)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
