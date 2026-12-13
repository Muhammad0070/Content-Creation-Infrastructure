#!/usr/bin/env bash
# حرق ملف ترجمة على فيديو باستخدام FFmpeg.
#
# الاستخدام:
#   bash Video_Automation/burn_subtitles.sh "video.mp4" "video.srt" "final.mp4"
#   bash Video_Automation/burn_subtitles.sh "video.mp4" "video.srt" "final.mp4" "Amiri" 18
#
# محتاج نسخة FFmpeg فيها دعم libass. للتأكد: ffmpeg -filters | grep subtitles

set -euo pipefail

INPUT="${1:-}"
SUBS="${2:-}"
OUTPUT="${3:-final.mp4}"
FONT="${4:-Amiri}"
FONT_SIZE="${5:-18}"

if [ -z "$INPUT" ] || [ -z "$SUBS" ]; then
  echo "الاستخدام: bash burn_subtitles.sh <فيديو> <ملف الترجمة> [المخرج] [الخط] [حجم الخط]" >&2
  exit 1
fi

if [ ! -f "$INPUT" ]; then
  echo "مش لاقي الفيديو: $INPUT" >&2
  exit 1
fi

if [ ! -f "$SUBS" ]; then
  echo "مش لاقي ملف الترجمة: $SUBS" >&2
  exit 1
fi

# بنستخدم مسار نسبي جوه مجلد الترجمة عشان نتفادى مشاكل علامات المسارات في فلتر FFmpeg
SUBS_DIR="$(cd "$(dirname "$SUBS")" && pwd)"
SUBS_NAME="$(basename "$SUBS")"

STYLE="FontName=${FONT},FontSize=${FONT_SIZE},PrimaryColour=&H00FFFFFF,OutlineColour=&H00000000,BorderStyle=1,Outline=2,Shadow=0,Alignment=2,MarginV=60"

echo "بيحرق الترجمة ..."

ffmpeg -y -i "$INPUT" \
  -vf "subtitles=${SUBS_NAME}:force_style='${STYLE}'" \
  -c:v libx264 -crf 20 -preset medium \
  -c:a copy \
  "$OUTPUT" \
  -loglevel warning

echo "تم: $OUTPUT"
