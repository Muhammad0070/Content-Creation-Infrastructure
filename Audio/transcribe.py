#!/usr/bin/env python3
"""
تفريغ صوت أو فيديو لنص باستخدام faster-whisper.

أمثلة:
    python Audio/transcribe.py "interview.mp4"
    python Audio/transcribe.py "interview.mp4" --srt
    python Audio/transcribe.py "interview.mp4" --model medium --lang ar

المخرجات: ملف .txt فيه النص، وملف .srt فيه الترجمة بتوقيتها (لو طلبت --srt).
كل حاجة بتشتغل على جهازك، مفيش إنترنت بعد أول تنزيل للموديل، ومفيش فلوس.
"""

import argparse
import sys
from pathlib import Path


def format_time(seconds: float) -> str:
    """تحويل الثواني لصيغة الترجمة 00:00:00,000"""
    ms = int(round(seconds * 1000))
    hours, ms = divmod(ms, 3_600_000)
    minutes, ms = divmod(ms, 60_000)
    secs, ms = divmod(ms, 1000)
    return f"{hours:02d}:{minutes:02d}:{secs:02d},{ms:03d}"


def main() -> int:
    parser = argparse.ArgumentParser(description="تفريغ صوت/فيديو لنص")
    parser.add_argument("input", help="مسار ملف الصوت أو الفيديو")
    parser.add_argument("--model", default="small",
                        help="حجم الموديل: tiny, base, small, medium, large-v3 (افتراضي: small)")
    parser.add_argument("--lang", default="ar", help="لغة الكلام، افتراضي ar (عربي)")
    parser.add_argument("--srt", action="store_true", help="اطلع ملف ترجمة .srt كمان")
    parser.add_argument("--out", default=None, help="مسار ملف المخرجات (اختياري)")
    args = parser.parse_args()

    src = Path(args.input)
    if not src.exists():
        print(f"مش لاقي الملف: {src}", file=sys.stderr)
        return 1

    try:
        from faster_whisper import WhisperModel
    except ImportError:
        print("محتاج تثبّت المكتبة الأول: pip install faster-whisper", file=sys.stderr)
        return 1

    print(f"بيحمّل الموديل: {args.model} ...")
    # int8 بيشتغل على المعالج العادي من غير كارت شاشة، وأخف في الرام
    model = WhisperModel(args.model, device="auto", compute_type="int8")

    print("بيفرّغ ...")
    segments, info = model.transcribe(
        str(src),
        language=args.lang,
        vad_filter=True,
        beam_size=5,
    )

    out_txt = Path(args.out) if args.out else src.with_suffix(".txt")
    out_srt = src.with_suffix(".srt")

    lines = []
    srt_blocks = []
    for i, seg in enumerate(segments, start=1):
        text = seg.text.strip()
        if not text:
            continue
        lines.append(text)
        srt_blocks.append(
            f"{i}\n{format_time(seg.start)} --> {format_time(seg.end)}\n{text}\n"
        )

    out_txt.write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(f"تم: {out_txt}")

    if args.srt:
        out_srt.write_text("\n".join(srt_blocks), encoding="utf-8")
        print(f"تم: {out_srt}")

    print(f"اللغة المكتشفة: {info.language} (ثقة {info.language_probability:.0%})")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
