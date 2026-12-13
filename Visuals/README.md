# Visuals: الصور

المرحلة التالتة: توليد صور، شيل الخلفية، وكتابة نص عربي على الصورة.

## الأدوات

| الأداة | الرخصة | بتعمل إيه |
| --- | --- | --- |
| ComfyUI | GPL-3.0 | توليد صور بموديلات مفتوحة |
| Diffusers | Apache-2.0 | توليد صور بالكود |
| rembg | MIT | شيل الخلفية |
| Pillow | HPND | قص، تحجيم، كتابة نص |
| OpenCV | Apache-2.0 | معالجة متقدمة |
| ImageMagick | ImageMagick License | تحويل دفعات صور |
| Upscayl | AGPL-3.0 | تكبير الصور |
| arabic-reshaper + python-bidi | MIT + LGPL-3.0 | ظبط العربي قبل الكتابة على الصورة |
| Amiri | OFL-1.1 | خط عربي مجاني |

## ١. شيل الخلفية

```bash
python Visuals/remove_background.py "صورة.jpg"
```

أو على مجلد كامل:

```bash
python Visuals/remove_background.py "مجلد_الصور"
```

بيطلع PNG بخلفية شفافة، جنب الصورة الأصلية. أول مرة بينزّل الموديل (حوالي ١٧٠ ميجا) وبعد كده بيشتغل من غير إنترنت.

## ٢. كتابة نص عربي على صورة

```bash
python Visuals/arabic_text_on_image.py "صورة.png" --text "الذكاء الاصطناعي بالعربي" --out "نهائي.png"
```

ولو عايز تحدد الخط والمقاس:

```bash
python Visuals/arabic_text_on_image.py "صورة.png" \
  --text "أول سطر
سطر تاني" \
  --font "Amiri-Bold.ttf" --size 90 --color white --position bottom --out "نهائي.png"
```

نزّل خط Amiri من [صفحة Amiri على Google Fonts](https://fonts.google.com/specimen/Amiri) (زر Download family) وحط مسار ملف الـ ttf في `--font`. ينفع أي خط عربي تاني عندك.

**ليه محتاجين `arabic-reshaper` و`python-bidi`؟** لأن Pillow بيرسم الحروف منفصلة وبترتيب غلط. الأداتين دول بيظبطوا شكل الحروف المتصلة واتجاه السطر من اليمين للشمال قبل الرسم.

## ٣. توليد صور

**ComfyUI** أسهل بداية:

```bash
git clone https://github.com/Comfy-Org/ComfyUI
cd ComfyUI
pip install -r requirements.txt
python main.py
```

بيفتحلك صفحة في المتصفح على `http://127.0.0.1:8188`، بتكتب الوصف وتضغط Run.

**ملاحظة عن رخصة الموديلات:** كود ComfyUI حر، لكن الموديل نفسه (ملف الـ `.safetensors`) ليه رخصة لوحده، وغالبًا فيها شروط استخدام. راجع رخصة الموديل قبل ما تستخدمه في شغل تجاري.

## ٤. تحجيم وتغيير صيغة على دفعة صور

بـ ImageMagick:

```bash
magick mogrify -resize 1080x1920 -format png "مجلد/*.jpg"
```

وبـ Pillow من بايثون:

```python
from PIL import Image
for name in ["a.jpg", "b.jpg"]:
    Image.open(name).resize((1080, 1920)).save(name.replace(".jpg", ".png"))
```
