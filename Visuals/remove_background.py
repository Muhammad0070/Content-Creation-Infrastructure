#!/usr/bin/env python3
"""
شيل خلفية صورة أو مجلد صور كامل باستخدام rembg.

أمثلة:
    python Visuals/remove_background.py "photo.jpg"
    python Visuals/remove_background.py "images_folder"
    python Visuals/remove_background.py "images_folder" --out "clean"

المخرجات: ملفات PNG بخلفية شفافة.
أول تشغيل بينزّل الموديل، وبعد كده بيشتغل من غير إنترنت.
"""

import argparse
import sys
from pathlib import Path

EXTS = {".jpg", ".jpeg", ".png", ".webp", ".bmp"}


def main() -> int:
    parser = argparse.ArgumentParser(description="شيل خلفية الصور")
    parser.add_argument("input", help="مسار صورة أو مجلد صور")
    parser.add_argument("--out", default=None, help="مجلد المخرجات (اختياري)")
    parser.add_argument("--model", default="u2net",
                        help="اسم الموديل: u2net, u2netp, isnet-general-use (افتراضي: u2net)")
    args = parser.parse_args()

    src = Path(args.input)
    if not src.exists():
        print(f"مش لاقي: {src}", file=sys.stderr)
        return 1

    try:
        from rembg import new_session, remove
    except ImportError:
        print("محتاج تثبّت المكتبة الأول: pip install rembg", file=sys.stderr)
        return 1

    if src.is_file():
        files = [src]
        out_dir = Path(args.out) if args.out else src.parent
    else:
        files = sorted(p for p in src.iterdir() if p.suffix.lower() in EXTS)
        out_dir = Path(args.out) if args.out else src / "no_bg"

    if not files:
        print("مفيش صور في المسار ده.", file=sys.stderr)
        return 1

    out_dir.mkdir(parents=True, exist_ok=True)
    print(f"بيحمّل الموديل: {args.model} ...")
    session = new_session(args.model)

    done = 0
    for i, path in enumerate(files, start=1):
        target = out_dir / (path.stem + ".png")
        try:
            data = remove(path.read_bytes(), session=session)
            target.write_bytes(data)
            done += 1
            print(f"[{i}/{len(files)}] {target}")
        except Exception as exc:  # مفيش داعي نوقف الدفعة كلها عشان صورة واحدة
            print(f"[{i}/{len(files)}] فشلت {path.name}: {exc}", file=sys.stderr)

    print(f"خلص: {done} من {len(files)} صورة.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
