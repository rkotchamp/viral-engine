# Session Log Schema

Write one JSON object per line. Keep screenshots/media paths local when available.

```json
{
  "timestamp": "2026-05-21T01:30:00+03:00",
  "platform": "tiktok",
  "session_id": "2026-05-21-ai-agency-001",
  "niche": "ai-agency-local-business",
  "source": "search:ai automation agency",
  "creator": "@example",
  "url": "https://www.tiktok.com/@example/video/123",
  "caption": "How local businesses can recover missed calls with AI",
  "hashtags": ["#aiautomation", "#smallbusiness"],
  "sound": "original sound",
  "hook": "Your business is losing leads while you sleep",
  "format": "problem-demo-offer",
  "classification": "strong_match",
  "scores": {
    "topic_fit": 5,
    "audience_fit": 5,
    "format_value": 4,
    "commercial_intent": 5,
    "brand_safety": 4
  },
  "action_taken": "watched_saved_logged",
  "notes": "Good angle for AI receptionist offer."
}
```

Required fields for `scripts/build_brief.py`:

- `platform`
- `creator`
- `caption`
- `hook`
- `format`
- `classification`
- `notes`

Optional but useful:

- `url`
- `hashtags`
- `scores`
- `source`
- `action_taken`

