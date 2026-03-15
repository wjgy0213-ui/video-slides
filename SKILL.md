---
name: video-slides
description: >
  Generate animated video slides (MP4) and static infographic images (PNG) for video production.
  Creates dark-themed tech-style slides with code highlighting, chat simulations, flow charts,
  data tables, comparison layouts, and summary cards. Use when producing B-roll footage for
  tutorials, explainer videos, or presentations. Supports split-layout, before/after comparisons,
  terminal/editor mockups, chat message animations, attack chain diagrams, cost breakdowns,
  and summary grids. Output is 1920x1080 by default (customizable).
  Triggers on make slides, generate video slides, create B-roll, 录屏素材, 示意图, 制作视频插图, animated infographic.
---

# Video Slides Generator

Generate animated MP4 video clips and static PNG infographics for video production.
Dark tech aesthetic with code highlighting, animations, and professional layouts.

## Quick Start

```bash
# Full pipeline: images + videos
python3 scripts/video_slides.py --file slides.json --out ./output

# Images only (faster)
python3 scripts/video_slides.py --file slides.json --out ./output --images-only

# Videos only
python3 scripts/video_slides.py --file slides.json --out ./output --videos-only

# Vertical video (9:16)
python3 scripts/video_slides.py --file slides.json --out ./output --width 1080 --height 1920
```

## Workflow

1. User describes video topic and key points
2. Build slide definitions as JSON (see format below)
3. Each slide has: `name`, `html` (content), `duration_ms` (video length), optional `css`
4. Run `video_slides.py` to generate MP4 + PNG files
5. User drags files into video editor (剪映/CapCut/DaVinci)

## JSON Input Format

```json
{
  "slides": [
    {
      "name": "01-feature",
      "duration_ms": 12000,
      "html": "<div class='container'>...</div>",
      "css": ".custom { color: red; }"
    }
  ]
}
```

## Built-in CSS Classes

The script injects a comprehensive CSS framework. Key classes:

**Layout**: `.container`, `.left-panel`, `.right-panel`, `.divider`, `.bg-grid`
**Typography**: `.s-number`, `.s-icon`, `.s-title-en`, `.s-title-zh`, `.s-subtitle`
**Cards**: `.info-card`, `.info-card.bad`, `.info-card.good`, `.info-card.warn`
**Badges**: `.card-badge`, `.badge-red`, `.badge-green`, `.badge-orange`, `.badge-cyan`
**Code**: `.code-block`, `.comment`, `.danger`, `.safe`, `.key`, `.str`
**Data**: `.data-table` (with `th`, `td`)
**Chat**: `.msg`, `.avatar`, `.bubble`
**Flow**: `.flow-row`, `.flow-box`, `.flow-box.danger-box`, `.flow-arrow`
**Lists**: `.check-list` (auto ✅ prefix)
**Animation**: `.fade-in` + custom `@keyframes` in `css` field
**Footer**: `.slide-footer`, `.slide-num`

## Slide Types & Patterns

See `references/slide-types.md` for detailed HTML patterns for each slide type:
- Split layout (title + content)
- Comparison (bad vs good)
- Chat simulation
- Data tables
- Flow charts
- Summary card grids
- Code reveal (terminal/editor mockup)
- Animation patterns (fade-in, scroll, type-in)

## Requirements

- Python 3.9+
- `playwright` (`pip install playwright && playwright install chromium`)
- `ffmpeg` (for MP4 conversion)

## Tips

- `duration_ms` controls how long the video records — set it to cover all animations + 2s buffer
- For static screenshots, animations are captured at start by default; set `screenshot_at_end: true` to capture final state
- Use CSS `animation-delay` to sequence elements appearing over time
- Keep HTML self-contained (no external images); use emoji for icons
- Color palette: cyan (#22d3ee), green (#a6e3a1), red (#f38ba8), orange (#fab387)
