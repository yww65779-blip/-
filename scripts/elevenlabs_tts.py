"""
ElevenLabs 英文配音脚本

用法:
  python scripts/elevenlabs_tts.py --episode series/001-rejected-luna/episodes/ep001

输入:
  <episode>/script.en.md   — 含 <speaker>: (emotion: ...) text 格式
  <series>/characters/*.md — 含 voice_id

输出:
  <episode>/audio/<lineNNN>_<speaker>.mp3
  <episode>/audio/_timeline.json  — 每条 mp3 的累计开始/结束时间
  <episode>/subtitles.srt         — 字幕
"""
from __future__ import annotations

import argparse
import re
import sys
import wave
from pathlib import Path

import requests
from tenacity import retry, stop_after_attempt, wait_exponential

from _common import dump_json, env, episode_dir, log

API_KEY = env("ELEVENLABS_API_KEY")
BASE = "https://api.elevenlabs.io/v1"

DEFAULT_VOICES = {
    "narrator": env("ELEVENLABS_VOICE_NARRATOR", "onwK4e9ZLuTAKqWW03F9"),
    "female_lead": env("ELEVENLABS_VOICE_FEMALE_LEAD", "21m00Tcm4TlvDq8ikWAM"),
    "male_lead": env("ELEVENLABS_VOICE_MALE_LEAD", "ErXwobaYiN019PkySvjV"),
}

LINE_RE = re.compile(
    r"^\s*<([A-Za-z_][\w\s-]*)>:\s*(?:\(emotion:\s*([^)]+)\))?\s*(.+?)\s*$"
)


def load_character_voices(series_root: Path) -> dict[str, str]:
    """Read characters/*.md, extract voice_id for each character name."""
    voices: dict[str, str] = {}
    chars_dir = series_root / "characters"
    if not chars_dir.exists():
        return voices
    for md in chars_dir.glob("*.md"):
        content = md.read_text(encoding="utf-8")
        name_match = re.search(r"^#\s+(.+)$", content, re.M)
        vid_match = re.search(r"voice_id:\s*([^\s\n]+)", content)
        if name_match and vid_match:
            name = name_match.group(1).strip().lower()
            vid = vid_match.group(1).strip()
            if vid and vid != "未定":
                voices[name] = vid
    return voices


def parse_script(script_path: Path) -> list[dict]:
    lines = []
    for raw in script_path.read_text(encoding="utf-8").splitlines():
        m = LINE_RE.match(raw)
        if not m:
            continue
        speaker, emotion, text = m.groups()
        if text.startswith("["):  # 镜头描述行
            continue
        lines.append({
            "speaker": speaker.strip().lower(),
            "emotion": (emotion or "neutral").strip(),
            "text": text.strip(),
        })
    return lines


def resolve_voice(speaker: str, char_voices: dict[str, str]) -> str:
    if speaker in char_voices:
        return char_voices[speaker]
    if "narrator" in speaker:
        return DEFAULT_VOICES["narrator"]
    return DEFAULT_VOICES["female_lead"]


@retry(stop=stop_after_attempt(3), wait=wait_exponential(min=2, max=10))
def tts(voice_id: str, text: str, emotion: str) -> bytes:
    url = f"{BASE}/text-to-speech/{voice_id}"
    headers = {"xi-api-key": API_KEY, "Content-Type": "application/json"}
    text_with_emotion = f"[{emotion}] {text}" if emotion != "neutral" else text
    payload = {
        "text": text_with_emotion,
        "model_id": "eleven_multilingual_v2",
        "voice_settings": {
            "stability": 0.45,
            "similarity_boost": 0.75,
            "style": 0.4,
            "use_speaker_boost": True,
        },
    }
    r = requests.post(url, json=payload, headers=headers, timeout=120)
    if r.status_code >= 400:
        raise RuntimeError(f"TTS error {r.status_code}: {r.text[:300]}")
    return r.content


def mp3_duration_sec(path: Path) -> float:
    """Rough mp3 duration via mutagen if available, else word-count fallback."""
    try:
        from mutagen.mp3 import MP3  # type: ignore
        return float(MP3(str(path)).info.length)
    except Exception:
        size_kb = path.stat().st_size / 1024
        return size_kb / 16.0  # ~16 KB/s at 128 kbps


def fmt_srt_time(sec: float) -> str:
    h = int(sec // 3600)
    m = int((sec % 3600) // 60)
    s = sec % 60
    return f"{h:02d}:{m:02d}:{s:06.3f}".replace(".", ",")


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--episode", required=True)
    args = ap.parse_args()

    if not API_KEY:
        log("[FATAL] ELEVENLABS_API_KEY missing")
        return 2

    ep = episode_dir(args.episode)
    series_root = ep.parent.parent  # series/<id>/episodes/epNNN -> series/<id>
    script_path = ep / "script.en.md"
    if not script_path.exists():
        log(f"[FATAL] {script_path} not found")
        return 2

    audio_dir = ep / "audio"
    audio_dir.mkdir(exist_ok=True)
    char_voices = load_character_voices(series_root)
    log(f"[INFO] found {len(char_voices)} character voice(s): {list(char_voices)}")

    lines = parse_script(script_path)
    total_chars = sum(len(l["text"]) for l in lines)
    log(f"[INFO] {len(lines)} dialogue lines, {total_chars} characters")
    log(f"[INFO] estimated cost: ${total_chars * 0.00022:.2f} (Creator plan)")

    timeline: list[dict] = []
    srt_entries: list[str] = []
    cursor = 0.0
    failed: list[dict] = []

    for i, line in enumerate(lines, 1):
        out_mp3 = audio_dir / f"line{i:03d}_{line['speaker']}.mp3"
        if not out_mp3.exists():
            try:
                vid = resolve_voice(line["speaker"], char_voices)
                audio = tts(vid, line["text"], line["emotion"])
                out_mp3.write_bytes(audio)
                log(f"[OK]   line{i:03d} {line['speaker']} ✅")
            except Exception as e:
                log(f"[FAIL] line{i:03d} {line['speaker']}: {e}")
                failed.append({"line": i, "speaker": line["speaker"], "error": str(e)})
                continue
        dur = mp3_duration_sec(out_mp3)
        start, end = cursor, cursor + dur
        timeline.append({
            "line": i,
            "speaker": line["speaker"],
            "text": line["text"],
            "file": out_mp3.name,
            "start": round(start, 3),
            "end": round(end, 3),
            "duration": round(dur, 3),
        })
        srt_entries.append(
            f"{i}\n{fmt_srt_time(start)} --> {fmt_srt_time(end)}\n{line['text']}\n"
        )
        cursor = end + 0.2  # 200ms pause between lines

    dump_json(audio_dir / "_timeline.json", {"total_sec": round(cursor, 3), "lines": timeline})
    (ep / "subtitles.srt").write_text("\n".join(srt_entries), encoding="utf-8")
    log(f"\n[DONE] {len(lines) - len(failed)}/{len(lines)} lines, total {cursor:.1f}s")
    log(f"[DONE] subtitles.srt + audio/_timeline.json written")
    if failed:
        dump_json(audio_dir / "_failed.json", failed)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
