# Subtitle Converter Examples

Disclosure: we developed the Apify Actor linked below; these are usage examples for it.

Convert and clean caption files you own or have the right to use. The Actor accepts SRT, WebVTT, SBV, TTML/timedtext XML and YouTube json3 objects, and returns readable paragraphs, timestamped text, clean SRT/VTT and timed JSON segments in one run. It does not download videos or captions from any website.

Arabic-first details: Arabic-Indic digits can be normalized (١٢٣ → 123), Arabic sound cues such as `[موسيقى]` can be removed, and mixed Arabic/English text keeps its order and punctuation. It can also shift timing to fix subtitle drift and split long cues for Shorts/Reels-style captions.

Try the built-in sample first: open the Actor and click Start with empty input.
https://apify.com/magnetic_taproom/subtitle-converter-cleaner

Pricing: $0.003 per successfully converted user file ($3.00 per 1,000). Error rows and the built-in sample are free; platform usage is included.

#### Before
```srt
1
00:00:00,000 --> 00:00:02,500
[موسيقى] هلا والله ١٢٣

2
00:00:02,500 --> 00:00:05,000
هلا والله ١٢٣

3
00:01:00,000 --> 00:01:03,000
<i>Welcome</i> &amp; hello
```

#### After — plain text
```text
هلا والله 123 Welcome & hello
```

#### API — curl
```bash
curl -X POST "https://api.apify.com/v2/acts/1TZtEJ0iL0yPB7fB1/run-sync-get-dataset-items?token=YOUR_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"items":[{"name":"lesson.srt","languageCode":"ar","content":"1\n00:00:00,000 --> 00:00:02,000\nمرحبا بالعالم\n","removeSoundCues":true,"normalizeArabicDigits":true}]}'
```

#### API — Python
```python
import requests

rows = requests.post(
    "https://api.apify.com/v2/acts/1TZtEJ0iL0yPB7fB1/run-sync-get-dataset-items",
    params={"token": "YOUR_TOKEN"},
    json={"items": [{
        "name": "lesson.srt",
        "languageCode": "ar",
        "content": open("lesson.srt", encoding="utf-8").read(),
        "removeSoundCues": True,
        "normalizeArabicDigits": True,
    }]},
    timeout=120,
).json()
print(rows[0]["plainText"])
```

## تحويل وتنظيف ملفات الترجمة

حوّل ملفات الترجمة التي تملكها أو يحق لك استخدامها بين SRT وWebVTT وSBV وTTML، واستخرج منها نصًا عربيًا مقروءًا أو نصًا موقوتًا أو ملف SRT/VTT نظيفًا. يدعم تنظيف مؤشرات الصوت العربية مثل [موسيقى]، وتطبيع الأرقام العربية المشرقية، وإصلاح انحراف التوقيت، وتقسيم الجمل الطويلة لتناسب المقاطع القصيرة. جرّب العينة المدمجة مجانًا من صفحة الأداة على Apify، وصفوف الخطأ مجانية.
