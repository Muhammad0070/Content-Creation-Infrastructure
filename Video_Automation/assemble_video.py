#!/usr/bin/env python3
"""
تجميع فيديو من صور + ملف صوت، جاهز للريلز والشورتس (1080x1920).

أمثلة:
    python Video_Automation/assemble_video.py "images" --audio "voice.wav" --out "video.mp4"
    python Video_Automation/assemble_video.py "images" --audio "voice.wav" --seconds 4
    python Video_Automation/assemble_video.py "images" --out "video.mp4" --seconds 3

بيشتغل بـ MoviePy 2.x (pip install "moviepy>=2.2").
كل صورة بتتحط في نص الشاشة على خلفية سودا، من غير ما شكلها يتلخبط.
"""

import argparse
import sys
from pathlib import Path

EXTS = {".jpg", ".jpeg", ".png", ".webp", ".bmp"}
WIDTH, HEIGHT, FPS = 1080, 1920, 30


def main() -> int:
    parser = argparse.ArgumentParser(description="تجميع فيديو من صور وصوت")
    parser.add_argument("images", help="مجلد الصور")
    parser.add_argument("--audio", default=None, help="ملف الصوت (اختياري)")
    parser.add_argument("--out", default="video.mp4", help="اسم ملف المخرج")
    parser.add_argument("--seconds", type=float, default=None,
                        help="مدة كل صورة بالثواني (لو مش محدد، الصوت بيتقسم بالتساوي)")
    parser.add_argument("--fps", type=int, default=FPS, help="عدد الإطارات في الثانية")
    args = parser.parse_args()

    folder = Path(args.images)
    if not folder.is_dir():
        print(f"مش لاقي المجلد: {folder}", file=sys.stderr)
        return 1

    images = sorted(p for p in folder.iterdir() if p.suffix.lower() in EXTS)
    if not images:
        print("مفيش صور في المجلد ده.", file=sys.stderr)
        return 1

    try:
        from moviepy import AudioFileClip, ColorClip, CompositeVideoClip, ImageClip, concatenate_videoclips
    except ImportError:
        print('محتاج تثبّت المكتبة الأول: pip install "moviepy>=2.2"', file=sys.stderr)
        return 1

    audio = None
    duration = None
    if args.audio:
        audio_path = Path(args.audio)
        if not audio_path.exists():
            print(f"مش لاقي ملف الصوت: {audio_path}", file=sys.stderr)
            return 1
        audio = AudioFileClip(str(audio_path))
        duration = audio.duration

    if args.seconds:
        per_image = args.seconds
    elif duration:
        per_image = duration / len(images)
    else:
        per_image = 3.0

    print(f"{len(images)} صورة، {per_image:.2f} ثانية للصورة")

    clips = []
    for path in images:
        layer = ImageClip(str(path)).with_duration(per_image)
        # نكبّر أو نصغّر الصورة لعرض الشاشة مع الحفاظ على الشكل
        layer = layer.resized(width=WIDTH)
        if layer.h > HEIGHT:
            layer = layer.resized(height=HEIGHT)
        background = ColorClip(size=(WIDTH, HEIGHT), color=(0, 0, 0), duration=per_image)
        clips.append(CompositeVideoClip([background, layer.with_position("center")], size=(WIDTH, HEIGHT)))

    video = concatenate_videoclips(clips, method="compose")
    if audio is not None:
        video = video.with_audio(audio)
        # لو الصوت أطول من الصور، نقص على طول الصوت
        video = video.with_duration(min(video.duration, audio.duration))

    out = Path(args.out)
    print("بيبني الفيديو ...")
    video.write_videofile(
        str(out),
        fps=args.fps,
        codec="libx264",
        audio_codec="aac",
        preset="medium",
        threads=4,
    )
    print(f"تم: {out}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
