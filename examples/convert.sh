#!/bin/sh
curl -X POST "https://api.apify.com/v2/acts/1TZtEJ0iL0yPB7fB1/run-sync-get-dataset-items?token=$APIFY_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"items":[{"name":"lesson.srt","languageCode":"ar","content":"1\n00:00:00,000 --> 00:00:02,000\nمرحبا بالعالم\n","removeSoundCues":true,"normalizeArabicDigits":true}]}'
