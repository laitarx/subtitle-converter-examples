import os, requests

rows = requests.post(
    "https://api.apify.com/v2/acts/1TZtEJ0iL0yPB7fB1/run-sync-get-dataset-items",
    params={"token": os.environ["APIFY_TOKEN"]},
    json={"items": [{
        "name": "lesson.srt", "languageCode": "ar",
        "content": open("lesson.srt", encoding="utf-8").read(),
        "removeSoundCues": True, "normalizeArabicDigits": True,
    }]}, timeout=120).json()
print(rows[0]["plainText"])
