# البنية التحتية لصناعة المحتوى

مستودع فيه أدوات **مجانية ومفتوحة المصدر ١٠٠٪** تغطي كل مراحل صناعة المحتوى: من الفكرة والسكريبت، للصوت، للصور، للمونتاج والترجمة.

مفيش اشتراك، مفيش أداة مدفوعة، ومفيش مفتاح API بفلوس. كل الأدوات بتشتغل على جهازك أو على سيرفر بتاعك.

---

## إيه اللي جوه؟

| المجلد | بيعمل إيه |
| --- | --- |
| `Scripts` | توليد الأفكار، البحث، وكتابة السكريبت |
| `Audio` | تفريغ الكلام لنص، تحويل النص لكلام، تنضيف الصوت |
| `Visuals` | توليد الصور، شيل الخلفية، كتابة نص عربي على الصور |
| `Video_Automation` | تجميع الفيديو من صور وصوت، حرق الترجمة، ضغط الفيديو |

كل مجلد فيه ملف `README.md` صغير يشرح أدواته وطريقة تشغيلها.

---

## إزاي الأدوات بتمشي مع بعض

المسار الكامل من الفكرة لحد الفيديو الجاهز:

```
الفكرة  ->  البحث  ->  السكريبت
                          |
                          v
                  الصوت (تعليق صوتي أو تفريغ)
                          |
                          v
        الصور (توليد / شيل خلفية / كتابة عربي)
                          |
                          v
     التجميع بـ FFmpeg أو MoviePy  ->  حرق الترجمة  ->  فيديو نهائي
```

كل خطوة تقدر تعملها لوحدها، وتقدر توصلهم كلهم في مسار واحد. فيه مثال كامل خطوة بخطوة في `Video_Automation/WORKFLOW.md`.

---

## الأدوات والرخصة

الرخصة مكتوبة جنب كل أداة، وكلها رخص مفتوحة المصدر معروفة (MIT / Apache-2.0 / GPL / ISC / OFL).

### 1. الأفكار والبحث والسكريبت

| الأداة | الرخصة | بتعمل إيه |
| --- | --- | --- |
| [Ollama](https://github.com/ollama/ollama) | MIT | تشغّل موديلات لغوية على جهازك بأمر واحد، بدون إنترنت وبدون فلوس |
| [llama.cpp](https://github.com/ggml-org/llama.cpp) | MIT | المحرك اللي تحت Ollama، وبيشتغل على أجهزة ضعيفة (للمتقدمين) |
| [Fabric](https://github.com/danielmiessler/Fabric) | MIT | مكتبة برومبتات جاهزة (تلخيص، إعادة صياغة، استخراج أفكار) من التيرمنال |
| [LLM](https://github.com/simonw/llm) | Apache-2.0 | أداة سطر أوامر بسيطة للتعامل مع الموديلات وحفظ النتايج |
| [Transformers](https://github.com/huggingface/transformers) | Apache-2.0 | المكتبة الأساسية لأي شغل موديلات بايثون |
| [SearXNG](https://github.com/searxng/searxng) | AGPL-3.0 | محرك بحث بتاعك انت، يجمع نتايج من محركات كتير بدون إعلانات (اختياري، للمتقدمين) |

### 2. الصوت

| الأداة | الرخصة | بتعمل إيه |
| --- | --- | --- |
| [faster-whisper](https://github.com/SYSTRAN/faster-whisper) | MIT | تفريغ الكلام لنص عربي، أسرع وأخف من Whisper الأصلي (ده اللي هنستخدمه) |
| [Whisper](https://github.com/openai/whisper) | MIT | الموديل الأصلي من OpenAI، مرجع لكل الباقي |
| [whisper.cpp](https://github.com/ggml-org/whisper.cpp) | MIT | نفس Whisper بس بلغة C++، بيشتغل على أي جهاز بدون كارت شاشة |
| [WhisperX](https://github.com/m-bain/whisperX) | BSD-2-Clause | تفريغ بتوقيت لكل كلمة، مطلوب للترجمة الدقيقة |
| [Piper](https://github.com/OHF-Voice/piper1-gpl) | GPL-3.0 | تحويل النص لكلام سريع وخفيف، فيه أصوات عربية |
| [eSpeak NG](https://github.com/espeak-ng/espeak-ng) | GPL-3.0 | تحويل نص لكلام بديل، صوته آلي بس بيشتغل على أي حاجة |
| [Audacity](https://github.com/audacity/audacity) | GPL-2.0+ | تنضيف الصوت باليد: شيل نويز، ظبط مستوى الصوت |
| [FFmpeg](https://github.com/FFmpeg/FFmpeg) | LGPL-2.1+ / GPL-2.0 | فلاتر صوت بالأمر: شيل نويز، ظبط الصوت، قص السكوت |

### 3. الصور

| الأداة | الرخصة | بتعمل إيه |
| --- | --- | --- |
| [ComfyUI](https://github.com/Comfy-Org/ComfyUI) | GPL-3.0 | توليد صور بموديلات مفتوحة، بواجهة سحب وإفلات |
| [Diffusers](https://github.com/huggingface/diffusers) | Apache-2.0 | نفس التوليد بالكود، لما تحتاج تتحكم في كل حاجة |
| [rembg](https://github.com/danielgatis/rembg) | MIT | شيل خلفية الصور بأمر واحد، على دفعة صور مرة واحدة |
| [Pillow](https://github.com/python-pillow/Pillow) | HPND | تعديل الصور بالكود: قص، تحجيم، كتابة نص |
| [OpenCV](https://github.com/opencv/opencv) | Apache-2.0 | معالجة صور متقدمة (للمتقدمين) |
| [ImageMagick](https://github.com/ImageMagick/ImageMagick) | ImageMagick License | تحويل وتغيير حجم مئات الصور بأمر واحد |
| [Upscayl](https://github.com/upscayl/upscayl) | AGPL-3.0 | تكبير الصور من غير ما تخسر جودتها |
| [arabic-reshaper](https://github.com/mpcabd/python-arabic-reshaper) | MIT | يظبط شكل الحروف العربية المتصلة (مهم جدًا لكتابة عربي على صورة) |
| [python-bidi](https://github.com/MeirKriheli/python-bidi) | LGPL-3.0 | يظبط اتجاه العربي من اليمين للشمال |
| [Amiri](https://github.com/aliftype/amiri) | OFL-1.1 | خط عربي مجاني شكله حلو للعناوين |

### 4. المونتاج والفيديو

| الأداة | الرخصة | بتعمل إيه |
| --- | --- | --- |
| [FFmpeg](https://github.com/FFmpeg/FFmpeg) | LGPL-2.1+ / GPL-2.0 | العمود الفقري: قص، دمج، حرق ترجمة، ضغط، تحويل صيغ |
| [MoviePy](https://github.com/Zulko/moviepy) | MIT | تجميع فيديو بالكود من صور وصوت وترجمة |
| [auto-editor](https://github.com/WyattBlue/auto-editor) | Unlicense | يقص السكوت من الفيديو أوتوماتيك |
| [Subtitle Edit](https://github.com/SubtitleEdit/subtitleedit) | MIT | تعديل ملفات الترجمة باليد (ويندوز) |
| [libass](https://github.com/libass/libass) | ISC | محرك رسم الترجمة اللي FFmpeg بيستخدمه في الحرق |
| [OBS Studio](https://github.com/obsproject/obs-studio) | GPL-2.0 | تسجيل الشاشة والكاميرا |
| [Shotcut](https://github.com/mltframework/shotcut) | GPL-3.0 | مونتاج باليد بواجهة سهلة |
| [HandBrake](https://github.com/HandBrake/HandBrake) | GPL-2.0 | ضغط الفيديو من غير ما الجودة تنزل كتير |

---

## أول مرة: التجهيز

### ١. نزّل Python 3.12

نزّله من [python.org](https://www.python.org/downloads/) واختار **Add Python to PATH** وانت بتثبّت.

مهم: بعض الأدوات (زي `rembg`) محتاجة Python 3.12 على الأقل.

### ٢. نزّل FFmpeg

FFmpeg مش بيتثبت بأمر بايثون، لازم تنزّله لوحده:

- **ويندوز:** نزّل نسخة جاهزة من [ffmpeg.org/download.html](https://ffmpeg.org/download.html) وفك الضغط، وضيف مجلد `bin` للـ PATH.
- **ماك:** `brew install ffmpeg`
- **لينكس:** `sudo apt install ffmpeg`

اتأكد إنه شغال:

```bash
ffmpeg -version
```

### ٣. نزّل أدوات بايثون

```bash
pip install -r requirements.txt
```

### ٤. جرّب أول أمر

```bash
python Audio/transcribe.py "فيديو.mp4" --srt
```

هيطلعلك ملف `فيديو.srt` فيه الكلام مكتوب بتوقيته.

---

## القواعد اللي المستودع ده مبني عليها

1. **مجاني ومفتوح المصدر بس.** أي أداة مدفوعة أو محتاجة اشتراك مكانها هنا مش موجود.
2. **مفيش مفاتيح ولا أسرار.** ممنوع تحط توكن أو باسورد أو مفتاح API في أي ملف هنا. لو محتاج مفتاح لأي سبب، خليه في متغير بيئة على جهازك، مش في المستودع.
3. **مفيش حاجة بتشتغل على حسابك لوحدها.** كل الأدوات دي بتشتغل على جهازك وبس. مفيش أداة هنا بتنشر أو تبعت حاجة لحسابك، عشان الحساب ميتقفلش ولا يتعلّم عليه.
4. **بلاش أدوات تخالف شروط المنصات.** عشان كده مش هتلاقي هنا أدوات تحميل فيديوهات من يوتيوب أو غيره. استخدم محتوى انت مالكه أو متاح لك بشكل قانوني.
5. **الملفات كلها نصية ومفهومة.** مفيش ملفات مشفرة ولا حاجات مش مفهومة، عشان أي حد يقدر يقرا ويعدّل.

---

## ملاحظات صريحة

- الموديلات اللغوية اللي بتشتغل على الجهاز (`Ollama`) محتاجة رام كويس (٨ جيجا على الأقل) وكارت شاشة أفضل، بس بتشتغل من غير كارت ببطء.
- `faster-whisper` بموديل `small` كفاية جدًا للعربي، و`medium` أدق وبيقعد أطول.
- `rembg` و`ComfyUI` محتاجين مساحة على الهارد (موديلات بحجم جيجابايت).
- الأسعار والرخص بتتغير. لو لقيت حاجة اتغيرت، صحّحها هنا، المستودع ده مرجعك انت.

---

## الرخصة

كود ومحتوى المستودع ده تحت رخصة MIT. راجع ملف `LICENSE`.
كل أداة من الأدوات المذكورة فوق ليها رخصتها الخاصة، ومكتوبة في الجدول.
