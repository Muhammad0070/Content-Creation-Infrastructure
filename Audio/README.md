# Audio: الصوت والكلام

المرحلة التانية: تحوّل الكلام لنص، أو تحوّل النص لتعليق صوتي، وتنضّف الصوت.

## الأدوات

| الأداة | الرخصة | بتعمل إيه |
| --- | --- | --- |
| faster-whisper | MIT | تفريغ الكلام لنص (الأساسي هنا) |
| Whisper | MIT | الموديل الأصلي |
| whisper.cpp | MIT | تفريغ على أي جهاز بدون كارت شاشة |
| WhisperX | BSD-2-Clause | توقيت لكل كلمة |
| Piper | GPL-3.0 | تحويل النص لكلام، فيه أصوات عربية |
| eSpeak NG | GPL-3.0 | تحويل نص لكلام بديل |
| Audacity | GPL-2.0+ | تنضيف الصوت باليد |
| FFmpeg | LGPL-2.1+ | فلاتر صوت بالأمر |

## ١. تفريغ صوت أو فيديو لنص

```bash
python Audio/transcribe.py "ملف.mp4"
```

بيطلعلك ملف نصي جنب الملف الأصلي. ولو عايز ترجمة بتوقيتها:

```bash
python Audio/transcribe.py "ملف.mp4" --srt
```

خيارات مفيدة:

```bash
# موديل أدق (بيقعد أطول)
python Audio/transcribe.py "ملف.mp4" --model medium

# موديل أسرع وأخف
python Audio/transcribe.py "ملف.mp4" --model small

# كلام إنجليزي
python Audio/transcribe.py "file.mp4" --lang en
```

الموديلات بتنزل أول مرة بس، وبعد كده بتشتغل من غير إنترنت.

## ٢. تحويل النص لكلام (تعليق صوتي)

Piper هو الأسهل والأخف:

```bash
pip install piper-tts
```

نزّل صوت عربي من صفحة الأصوات في [مستودع Piper](https://github.com/OHF-Voice/piper1-gpl)، وبعدها:

```bash
echo "النص اللي عايزه" | piper --model ar_JO-kareem-medium.onnx --output_file out.wav
```

ملاحظة صريحة: جودة الأصوات العربية في Piper متفاوتة. جرّب أكتر من صوت واختار الأنسب. لو محتاج جودة أعلى، فيه موديلات تانية على Hugging Face، بس راجع رخصتها الأول، كتير منها مش مسموح بالاستخدام التجاري.

## ٣. تنضيف الصوت

بـ FFmpeg، من غير أي برنامج:

```bash
# شيل النويز
ffmpeg -i in.wav -af "afftdn=nf=-25" out.wav

# ظبط مستوى الصوت لمعيار النشر
ffmpeg -i in.wav -af "loudnorm=I=-16:TP=-1.5:LRA=11" out.wav

# شيل السكوت
ffmpeg -i in.wav -af "silenceremove=stop_periods=-1:stop_duration=0.4:stop_threshold=-40dB" out.wav
```

للتشغيل على دفعة ملفات:

```bash
for f in *.wav; do ffmpeg -i "$f" -af "loudnorm=I=-16:TP=-1.5:LRA=11" "clean_$f"; done
```

وللتنضيف اليدوي الدقيق، افتح الملف في Audacity، اختار جزء من النويز بس، وبعدها Effect > Noise Removal.
