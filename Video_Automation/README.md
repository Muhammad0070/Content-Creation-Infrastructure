# Video_Automation: المونتاج والفيديو

المرحلة الأخيرة: تجميع الفيديو، حرق الترجمة، والضغط.

## الأدوات

| الأداة | الرخصة | بتعمل إيه |
| --- | --- | --- |
| FFmpeg | LGPL-2.1+ | قص، دمج، حرق ترجمة، ضغط، تحويل صيغ |
| MoviePy | MIT | تجميع فيديو بالكود |
| auto-editor | Unlicense | قص السكوت أوتوماتيك |
| Subtitle Edit | MIT | تعديل الترجمة باليد |
| libass | ISC | محرك رسم الترجمة |
| OBS Studio | GPL-2.0 | تسجيل الشاشة |
| Shotcut | GPL-3.0 | مونتاج باليد |
| HandBrake | GPL-2.0 | ضغط الفيديو |

## ١. تجميع فيديو من صور وصوت

```bash
python Video_Automation/assemble_video.py "مجلد_الصور" --audio "voice.wav" --out "video.mp4"
```

بياخد كل الصور في المجلد بالترتيب، بيقسّم مدة الصوت عليها بالتساوي، وبيطلع فيديو 1080x1920 جاهز للريلز.

تحديد مدة كل صورة بدل التقسيم التلقائي:

```bash
python Video_Automation/assemble_video.py "مجلد_الصور" --audio "voice.wav" --seconds 4
```

## ٢. حرق الترجمة على الفيديو

```bash
bash Video_Automation/burn_subtitles.sh "video.mp4" "video.srt" "final.mp4"
```

لو الترجمة عايزها بخط وشكل معين:

```bash
bash Video_Automation/burn_subtitles.sh "video.mp4" "video.srt" "final.mp4" "Amiri" 18
```

**ملاحظة:** الأمر ده محتاج نسخة FFmpeg فيها دعم `libass`. النسخ الجاهزة من [ffmpeg.org](https://ffmpeg.org/download.html) فيها الدعم ده عادةً. للتأكد:

```bash
ffmpeg -filters | grep subtitles
```

## ٣. أوامر FFmpeg اللي هتحتاجها كل يوم

```bash
# قص جزء من فيديو (من الدقيقة ١ لـ ١:٣٠)
ffmpeg -ss 00:01:00 -to 00:01:30 -i in.mp4 -c copy out.mp4

# تحويل فيديو لصيغة تانية
ffmpeg -i in.mov -c:v libx264 -c:a aac out.mp4

# ضغط فيديو من غير ما الجودة تنزل كتير
ffmpeg -i in.mp4 -vcodec libx264 -crf 23 -preset medium -acodec aac -b:a 128k out.mp4

# تحويل صور متسلسلة لفيديو
ffmpeg -framerate 30 -i frame_%04d.png -c:v libx264 -pix_fmt yuv420p out.mp4

# استخراج الصوت من فيديو
ffmpeg -i in.mp4 -vn -acodec copy audio.aac

# دمج صورة مع صوت (فيديو ثابت)
ffmpeg -loop 1 -i cover.png -i voice.wav -c:v libx264 -tune stillimage -c:a aac -shortest out.mp4
```

## ٤. قص السكوت أوتوماتيك

```bash
pip install auto-editor
auto-editor "ملف.mp4" --margin 0.2s
```

## ٥. الشغل اليدوي

- **Subtitle Edit** (ويندوز): تظبيط ملفات الترجمة باليد، إصلاح التوقيتات.
- **Shotcut**: مونتاج بالماوس، مجاني بالكامل.
- **HandBrake**: ضغط الفيديو قبل الرفع.
- **OBS Studio**: تسجيل الشاشة لو بتشرح برنامج.

المسار الكامل من الفكرة للنشر موجود في `WORKFLOW.md`.
