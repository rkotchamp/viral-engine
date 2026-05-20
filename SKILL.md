---
name: viral-engine
description: Research and warm niche social feeds with a connected Android phone or browser session, then produce content intelligence briefs. Use when Codex/OpenClaw needs to guide TikTok, Instagram Reels, YouTube Shorts, or X niche research; collect hooks, creators, captions, hashtags, sounds, formats, and trend patterns; evaluate whether feed content matches a niche; or create a safe account-warmup/content-research loop with human oversight.
---

# Viral Engine

## Operating Principle

Use Viral Engine as a research-first social intelligence workflow. Prefer observing, classifying, saving, and reporting over mass engagement. Keep humans in control for posting, commenting, following, paid actions, and anything that can affect a real account reputation.

## Quick Workflow

1. Define the niche with a short `goal`, `include`, `exclude`, `keywords`, `hashtags`, and `target_audience`.
2. Open the target app or site on a connected phone/browser.
3. Start from an intentional seed: search query, hashtag, creator profile, saved sound, or curated URL.
4. Inspect each item using visible text, captions, hashtags, sounds, creator bio, comments, and screenshot/vision when available.
5. Classify the item as `strong_match`, `weak_match`, `off_niche`, or `avoid`.
6. Apply the action policy below.
7. Log useful posts in JSONL using the schema in `references/log-schema.md`.
8. Build a short daily brief with `scripts/build_brief.py` or write the same sections manually.

## Action Policy

Use this conservative default:

- `strong_match`: watch meaningfully, capture hook/caption/format, save/bookmark if the user has approved saving.
- `weak_match`: watch briefly, capture only if the hook or format is useful.
- `off_niche`: skip.
- `avoid`: skip and do not engage.

Do not mass-like, mass-follow, mass-comment, evade rate limits, bypass platform controls, or impersonate the user. When the user asks for posting, commenting, following, or account growth tactics, pause for explicit approval and keep actions low-volume and account-safe.

## Niche Classifier

Score each item against these dimensions:

- `topic_fit`: Does the content match the niche keywords, customer pain, or offer?
- `audience_fit`: Is the creator speaking to the user/customer segment?
- `format_value`: Is the structure useful to model, even if the topic is only adjacent?
- `commercial_intent`: Does the content connect to buying intent, leads, revenue, or a business problem?
- `brand_safety`: Would this association be safe for the account or client?

Use this decision rule:

- `strong_match`: topic and audience fit are clear, and brand safety is acceptable.
- `weak_match`: topic or audience fit is partial, but format value is useful.
- `off_niche`: no meaningful fit.
- `avoid`: unsafe, inflammatory, misleading, illegal, adult, exploitative, or reputationally risky.

## Session Structure

Keep sessions bounded:

- `setup`: confirm account, platform, niche, and action permissions.
- `seed`: run 3-5 searches/hashtags/profiles.
- `observe`: review 30-100 items per platform session.
- `collect`: log the best 10-25 items.
- `brief`: summarize hooks, angles, creators, formats, and recommended next posts.

For account warmup, prefer short repeated sessions over long unattended runs. Stop on login challenges, unusual prompts, warnings, app instability, or unclear account state.

## Tool Guidance

Use whatever screen-control tools are available in the active environment:

- Android/ADB/mobile node tools for real devices.
- Browser automation for web-accessible feeds.
- OCR/vision tools for screenshots.
- Local files for logs and reports.

If no device-control tool is available, run Viral Engine as a planning/reporting skill: generate the niche config, manual collection checklist, and brief template.

## Outputs

Produce one of these outputs depending on the task:

- `niche-config`: a reusable YAML/JSON niche definition.
- `session-log`: JSONL rows following `references/log-schema.md`.
- `daily-brief`: concise report with hooks, creators, angles, formats, and next actions.
- `content-plan`: 5-15 post ideas derived from observed winning patterns.

## References

- Read `references/niche-config.md` when creating or editing niche definitions.
- Read `references/log-schema.md` when logging posts or using the brief generator.
- Read `references/safety.md` before enabling real account actions beyond observing and saving.

