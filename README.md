# Viral Engine

Viral Engine is an open-source agent skill for niche social feed research. It helps an OpenClaw/Codex-style agent guide a connected Android phone or browser session, inspect short-form content, classify niche relevance, and produce daily content briefs.

It is research-first by design. The default workflow observes, classifies, logs, and reports. It does not encourage mass liking, following, commenting, or platform abuse.

## What It Does

- Defines niche research configs.
- Guides TikTok, Instagram Reels, YouTube Shorts, or X feed research.
- Classifies content as `strong_match`, `weak_match`, `off_niche`, or `avoid`.
- Logs hooks, creators, captions, hashtags, sounds, formats, and notes.
- Generates a concise daily content intelligence brief.

## Repo Layout

```text
viral-engine/
  SKILL.md
  agents/openai.yaml
  references/
  scripts/build_brief.py
  examples/
```

## Quick Start

1. Add this repo or folder to your agent's skills path.
2. Give the agent a niche config like `examples/ai-agency-local-business.yaml`.
3. Connect a phone/browser tool if you want live feed research.
4. Log useful posts as JSONL.
5. Build a brief:

```bash
python scripts/build_brief.py examples/session-log.example.jsonl --niche ai-agency-local-business
```

## Example Prompt

```text
Use Viral Engine to research TikTok for the ai-agency-local-business niche.
Observe 50 posts, save only approved research items, classify each useful post,
and produce a daily brief with hooks, creators, formats, and 10 post ideas.
```

## License

MIT

