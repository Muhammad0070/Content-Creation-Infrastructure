# مسار العمل الكامل: من الفكرة للفيديو المنشور

ده القالب اللي بيتمشي عليه كل مشروع. انسخه، غيّر الأسماء، ونفّذ.

## شكل مجلد المشروع

اعمل مجلد لكل فيديو، جواه المجلدات دي:

```
2026-12-14_اسم-الفيديو/
├── 01_script/
│   ├── idea.md              الفكرة والزاوية
│   └── script.md            السكريبت النهائي
├── 02_audio/
│   ├── voice_raw.wav        التسجيل الخام
│   ├── voice_clean.wav      بعد التنضيف
│   └── voice.srt            الترجمة
├── 03_images/
│   ├── raw/                 صور خام
│   └── final/               صور نهائية (مقاس 1080x1920)
├── 04_video/
│   ├── video_silent.mp4     الفيديو بدون صوت
│   └── video_final.mp4      الفيديو النهائي
└── 05_publish/
    ├── title.txt
    ├── description.txt
    └── thumbnail.png
```

## الخطوات

### الخطوة ١: السكريبت

```bash
cp Scripts/script_template.md "01_script/script.md"
```

املا القالب. قبل ما تكمّل، اتأكد إن كل معلومة في السكريبت ليها مصدر.

### الخطوة ٢: الصوت

سجّل بصوتك، أو حوّل السكريبت لتعليق صوتي بـ Piper:

```bash
echo "نص السكريبت" | piper --model ar_JO-kareem-medium.onnx --output_file 02_audio/voice_raw.wav
```

نضّف الصوت وظبط مستواه:

```bash
ffmpeg -i 02_audio/voice_raw.wav -af "afftdn=nf=-25,loudnorm=I=-16:TP=-1.5:LRA=11" 02_audio/voice_clean.wav
```

### الخطوة ٣: الترجمة

```bash
python Audio/transcribe.py 02_audio/voice_clean.wav --srt --model small
```

هيطلع ملف `.srt` جنب الصوت. افتحه في Subtitle Edit لو محتاج تصلّح كلمة.

### الخطوة ٤: الصور

شيل خلفية أي صورة محتاجها:

```bash
python Visuals/remove_background.py 03_images/raw --out 03_images/final
```

اكتب العنوان العربي على أول صورة:

```bash
python Visuals/arabic_text_on_image.py "03_images/final/cover.png" \
  --text "العنوان" --font "Amiri-Bold.ttf" --size 96 --position top --box \
  --out "03_images/final/cover_text.png"
```

ظبّط مقاس كل الصور على 1080x1920 (لو عندك ImageMagick):

```bash
magick mogrify -resize 1080x1920^ -gravity center -extent 1080x1920 -format png "03_images/final/*.png"
```

### الخطوة ٥: تجميع الفيديو

```bash
python Video_Automation/assemble_video.py 03_images/final \
  --audio 02_audio/voice_clean.wav \
  --out 04_video/video_silent.mp4
```

### الخطوة ٦: حرق الترجمة

```bash
bash Video_Automation/burn_subtitles.sh \
  "04_video/video_silent.mp4" \
  "02_audio/voice.srt" \
  "04_video/video_final.mp4"
```

### الخطوة ٧: المراجعة قبل النشر

- [ ] شوف الفيديو كامل من الأول للآخر
- [ ] الترجمة ظاهرة وواضحة ومش مقصوصة
- [ ] الصوت مفهوم ومش عالي أو واطي عن اللزوم
- [ ] مفيش اسم ملف أو معلومة خاصة ظاهرة في الفيديو
- [ ] العنوان والوصف متكتبين في `05_publish`

### الخطوة ٨: ضغط للنشر (لو الملف كبير)

```bash
ffmpeg -i 04_video/video_final.mp4 -vcodec libx264 -crf 23 -preset medium -acodec aac -b:a 128k 04_video/publish.mp4
```

---

## نصائح من الشغل الفعلي

1. **خلي الأسماء ثابتة.** نفس التسميات فوق في كل مشروع، وبعد شهر هتلاقي كل حاجة.
2. **متعملش كل حاجة من الأول.** جرّب خطوة واحدة كاملة على فيديو قصير، وبعدها وسّع.
3. **الموديلات بتغيّر حجم الملفات.** احتفظ بمجلد `03_images/raw` لو محتاج تعيد التصدير بمقاس تاني.
4. **النسخة الاحتياطية على Drive أو هارد، مش على GitHub.** المستودع ده للكود والقوالب، مش للفيديوهات.
5. **متحطش توكن ولا باسورد في أي ملف من دول.** لو احتجت مفتاح، خليه في متغير بيئة على جهازك.
