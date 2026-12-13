#!/usr/bin/env python3
"""
كتابة نص عربي على صورة، بشكل صحيح ومتصل، باستخدام Pillow + arabic-reshaper + python-bidi.

أمثلة:
    python Visuals/arabic_text_on_image.py "bg.png" --text "الذكاء الاصطناعي بالعربي" --out "final.png"
    python Visuals/arabic_text_on_image.py "bg.png" --text "سطر أول
سطر تاني" --font "Amiri-Bold.ttf" --size 90 --color white --position bottom

لو محددتش خط، بيستخدم الخط الافتراضي في النظام، وهو غالبًا مش هيدعم العربي كويس.
نزّل خط عربي زي Amiri من https://github.com/aliftype/amiri/releases وحط مساره في --font.
"""

import argparse
import sys
from pathlib import Path


def prepare_arabic(text: str) -> str:
    """يظبط شكل الحروف المتصلة واتجاه السطر قبل الرسم."""
    import arabic_reshaper
    from bidi.algorithm import get_display

    reshaper = arabic_reshaper.ArabicReshaper(
        configuration={"delete_harakat": False, "support_ligatures": True}
    )
    return get_display(reshaper.reshape(text))


def wrap(draw, text: str, font, max_width: int) -> list:
    """يقسّم النص لسطور تناسب عرض الصورة."""
    lines = []
    for raw_line in text.split("\n"):
        words = raw_line.split()
        current = ""
        for word in words:
            trial = (current + " " + word).strip()
            width = draw.textbbox((0, 0), trial, font=font)[2]
            if width <= max_width or not current:
                current = trial
            else:
                lines.append(current)
                current = word
        lines.append(current)
    return lines


def main() -> int:
    parser = argparse.ArgumentParser(description="كتابة نص عربي على صورة")
    parser.add_argument("image", help="مسار الصورة الأصلية")
    parser.add_argument("--text", required=True, help="النص المطلوب كتابته")
    parser.add_argument("--out", default=None, help="مسار الصورة الناتجة")
    parser.add_argument("--font", default=None, help="مسار ملف الخط (ttf/otf)")
    parser.add_argument("--size", type=int, default=72, help="حجم الخط (افتراضي 72)")
    parser.add_argument("--color", default="white", help="لون النص (افتراضي white)")
    parser.add_argument("--position", default="bottom",
                        choices=["top", "center", "bottom"], help="مكان النص")
    parser.add_argument("--margin", type=int, default=80, help="المسافة من الحافة")
    parser.add_argument("--box", action="store_true",
                        help="يحط خلفية سوداء شفافة تحت النص لتحسين القراءة")
    args = parser.parse_args()

    try:
        from PIL import Image, ImageDraw, ImageFont
    except ImportError:
        print("محتاج تثبّت المكتبة الأول: pip install pillow", file=sys.stderr)
        return 1

    try:
        import arabic_reshaper  # noqa: F401
        from bidi.algorithm import get_display  # noqa: F401
    except ImportError:
        print("محتاج: pip install arabic-reshaper python-bidi", file=sys.stderr)
        return 1

    src = Path(args.image)
    if not src.exists():
        print(f"مش لاقي الصورة: {src}", file=sys.stderr)
        return 1

    image = Image.open(src).convert("RGBA")
    draw = ImageDraw.Draw(image, "RGBA")

    if args.font and Path(args.font).exists():
        font = ImageFont.truetype(args.font, args.size)
    else:
        if args.font:
            print(f"تحذير: مش لاقي الخط {args.font}، هستخدم الخط الافتراضي.", file=sys.stderr)
        font = ImageFont.load_default()

    max_width = image.width - 2 * args.margin
    lines = wrap(draw, prepare_arabic(args.text), font, max_width)

    # حساب ارتفاع كل النص عشان نعرف نبدأ منين
    line_heights = [draw.textbbox((0, 0), line, font=font)[3] for line in lines]
    spacing = int(args.size * 0.35)
    total_height = sum(line_heights) + spacing * (len(lines) - 1)

    if args.position == "top":
        y = args.margin
    elif args.position == "center":
        y = (image.height - total_height) // 2
    else:
        y = image.height - args.margin - total_height

    if args.box:
        pad = int(args.size * 0.4)
        draw.rectangle(
            [(0, y - pad), (image.width, y + total_height + pad)],
            fill=(0, 0, 0, 150),
        )

    for line, height in zip(lines, line_heights):
        width = draw.textbbox((0, 0), line, font=font)[2]
        x = (image.width - width) // 2
        draw.text((x, y), line, font=font, fill=args.color)
        y += height + spacing

    out = Path(args.out) if args.out else src.with_name(src.stem + "_text" + src.suffix)
    image.convert("RGB").save(out)
    print(f"تم: {out}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
