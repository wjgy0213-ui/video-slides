#!/usr/bin/env python3
"""
video-slides: Generate animated video slides & static infographics for video production.

Input: JSON slide definitions (from stdin or --file)
Output: MP4 videos + PNG images in --out directory

Usage:
    # From JSON file
    python3 video_slides.py --file slides.json --out ./output

    # From stdin (pipe from agent)
    echo '{"slides":[...]}' | python3 video_slides.py --out ./output

    # Generate only images (no video)
    python3 video_slides.py --file slides.json --out ./output --images-only

    # Custom resolution
    python3 video_slides.py --file slides.json --out ./output --width 1080 --height 1920
"""

import argparse, json, os, shutil, subprocess, sys, textwrap
from pathlib import Path

# ─── Slide Type Templates ───

COMMON_CSS = """
@import url('https://fonts.googleapis.com/css2?family=Noto+Sans+SC:wght@400;700;900&family=Fira+Code&display=swap');
* { margin: 0; padding: 0; box-sizing: border-box; }
body { background: {bg}; font-family: 'Noto Sans SC', sans-serif; overflow: hidden; width: {w}px; height: {h}px; }
.container { width: {w}px; height: {h}px; position: relative; display: flex; }

/* Grid bg */
.bg-grid {{
    position: absolute; top:0;left:0;right:0;bottom:0;
    background-image:
        linear-gradient(rgba(34,211,238,0.03) 1px, transparent 1px),
        linear-gradient(90deg, rgba(34,211,238,0.03) 1px, transparent 1px);
    background-size: 50px 50px;
}}
.bg-glow {{
    position: absolute; width:500px; height:500px; border-radius:50%;
    filter: blur(60px);
}}

/* Typography */
.s-number {{ font-size:80px; font-weight:900; color:rgba(34,211,238,0.15); line-height:1; }}
.s-icon {{ font-size:56px; margin-bottom:12px; }}
.s-title-en {{ font-size:18px; color:#22d3ee; font-weight:700; letter-spacing:2px; text-transform:uppercase; margin-bottom:4px; }}
.s-title-zh {{ font-size:52px; font-weight:900; color:#fff; line-height:1.2; margin-bottom:16px; text-shadow:0 0 30px rgba(34,211,238,0.2); }}
.s-subtitle {{ font-size:20px; color:rgba(255,255,255,0.5); line-height:1.6; max-width:500px; }}

/* Layout */
.left-panel {{ flex:0 0 45%; display:flex; flex-direction:column; justify-content:center; padding:80px; }}
.right-panel {{ flex:1; display:flex; flex-direction:column; justify-content:center; align-items:center; padding:60px; }}
.divider {{ position:absolute; left:45%; top:10%; bottom:10%; width:1px; background:linear-gradient(to bottom,transparent,rgba(34,211,238,0.15),transparent); z-index:3; }}

/* Cards */
.info-card {{
    background: rgba(15,23,42,0.8); border:1px solid rgba(34,211,238,0.15);
    border-radius:16px; padding:24px 32px; width:90%; max-width:750px; margin:8px 0;
    backdrop-filter:blur(8px);
}}
.info-card.bad {{ border-color:rgba(239,68,68,0.3); background:rgba(239,68,68,0.05); }}
.info-card.good {{ border-color:rgba(16,185,129,0.3); background:rgba(16,185,129,0.05); }}
.info-card.warn {{ border-color:rgba(249,115,22,0.3); background:rgba(249,115,22,0.05); }}

.card-badge {{
    display:inline-block; padding:4px 14px; border-radius:20px; font-size:14px; font-weight:700;
}}
.badge-red {{ background:rgba(239,68,68,0.2); color:#ef4444; }}
.badge-green {{ background:rgba(16,185,129,0.2); color:#10b981; }}
.badge-orange {{ background:rgba(249,115,22,0.2); color:#f97316; }}
.badge-cyan {{ background:rgba(34,211,238,0.2); color:#22d3ee; }}

/* Code */
.code-block {{
    background:rgba(0,0,0,0.5); border-radius:10px; padding:16px 20px;
    font-family:'Fira Code',monospace; font-size:16px; line-height:1.8; color:#e2e8f0;
}}
.comment {{ color:#6c7086; }} .danger {{ color:#f38ba8; font-weight:700; }}
.safe {{ color:#a6e3a1; }} .key {{ color:#89b4fa; }} .str {{ color:#fbbf24; }}

/* Animation */
.fade-in {{ opacity:0; animation: fadeIn 0.4s forwards; }}
@keyframes fadeIn {{ to {{ opacity:1; }} }}
@keyframes slideIn {{ to {{ opacity:1; transform:translateY(0); }} }}
@keyframes popIn {{ 0% {{ opacity:0; transform:scale(0.8); }} 100% {{ opacity:1; transform:scale(1); }} }}

/* Footer */
.slide-footer {{
    position:absolute; bottom:30px; right:60px; z-index:10;
    font-size:14px; color:rgba(255,255,255,0.25); letter-spacing:1px;
}}
.slide-num {{
    position:absolute; bottom:30px; left:60px; z-index:10;
    font-size:14px; color:rgba(255,255,255,0.2);
}}

/* Table */
.data-table {{ width:100%; border-collapse:collapse; font-size:17px; }}
.data-table th {{ text-align:left; padding:12px 16px; color:#89b4fa; font-weight:700; border-bottom:1px solid rgba(34,211,238,0.2); }}
.data-table td {{ padding:12px 16px; color:rgba(255,255,255,0.8); border-bottom:1px solid rgba(255,255,255,0.05); }}

/* Chat */
.msg {{ display:flex; gap:12px; margin:12px 0; }}
.avatar {{ width:40px; height:40px; border-radius:50%; display:flex; align-items:center; justify-content:center; font-size:20px; flex-shrink:0; }}
.bubble {{ background:#313244; padding:12px 18px; border-radius:12px; font-size:17px; line-height:1.6; color:#cdd6f4; max-width:700px; }}

/* Checklist */
.check-list {{ list-style:none; padding:0; }}
.check-list li {{ font-size:18px; color:rgba(255,255,255,0.8); line-height:2.2; padding-left:36px; position:relative; }}
.check-list li::before {{ content:'✅'; position:absolute; left:0; font-size:16px; }}

/* Flow */
.flow-row {{ display:flex; align-items:center; gap:16px; margin:6px 0; }}
.flow-box {{ background:rgba(15,23,42,0.8); border:1px solid rgba(34,211,238,0.2); border-radius:12px; padding:14px 24px; color:#fff; font-size:18px; font-weight:700; text-align:center; min-width:160px; }}
.flow-box.danger-box {{ border-color:rgba(239,68,68,0.4); background:rgba(239,68,68,0.08); color:#ef4444; }}
.flow-arrow {{ font-size:28px; color:rgba(34,211,238,0.5); }}
"""


def build_html(slide: dict, w: int, h: int) -> str:
    """Build full HTML page from a slide definition."""
    bg = slide.get("bg", "#0a0f1a")
    css = COMMON_CSS.replace("{bg}", bg).replace("{w}", str(w)).replace("{h}", str(h))

    # Custom CSS overrides
    extra_css = slide.get("css", "")

    # Custom animation delays for elements
    anim_css = ""
    for i, delay in enumerate(slide.get("animation_delays", [])):
        anim_css += f".anim-{i} {{ animation-delay: {delay}s !important; }}\n"

    body = slide.get("html", "<div>Empty slide</div>")

    return f"""<!DOCTYPE html>
<html lang="zh">
<head><meta charset="UTF-8"><style>{css}\n{extra_css}\n{anim_css}</style></head>
<body>{body}</body>
</html>"""


def generate_images(slides: list, out_dir: str, w: int, h: int) -> list:
    """Generate PNG screenshots for each slide."""
    from playwright.sync_api import sync_playwright
    paths = []
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        context = browser.new_context(viewport={"width": w, "height": h})
        page = context.new_page()
        for i, slide in enumerate(slides):
            name = slide.get("name", f"slide-{i+1:02d}")
            html = build_html(slide, w, h)
            page.set_content(html)
            # Wait for fonts + animations to settle
            page.wait_for_timeout(slide.get("screenshot_delay_ms", 500))
            # If slide has animation, wait for it to finish for the screenshot
            if slide.get("screenshot_at_end", False):
                page.wait_for_timeout(slide.get("duration_ms", 10000))
            path = os.path.join(out_dir, f"{name}.png")
            page.screenshot(path=path)
            paths.append(path)
            print(f"  📸 {name}.png")
        context.close()
        browser.close()
    return paths


def generate_videos(slides: list, out_dir: str, w: int, h: int) -> list:
    """Generate MP4 videos with animations for each slide."""
    from playwright.sync_api import sync_playwright
    paths = []
    raw_dir = os.path.join(out_dir, "_raw")
    os.makedirs(raw_dir, exist_ok=True)

    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        for i, slide in enumerate(slides):
            name = slide.get("name", f"slide-{i+1:02d}")
            duration = slide.get("duration_ms", 10000)
            rec_dir = os.path.join(raw_dir, f"rec_{i}")
            os.makedirs(rec_dir, exist_ok=True)

            context = browser.new_context(
                viewport={"width": w, "height": h},
                record_video_dir=rec_dir,
                record_video_size={"width": w, "height": h},
            )
            page = context.new_page()
            html = build_html(slide, w, h)
            page.set_content(html)
            page.wait_for_timeout(duration)
            context.close()

            # Convert webm → mp4
            for f in os.listdir(rec_dir):
                if f.endswith(".webm"):
                    src = os.path.join(rec_dir, f)
                    dst = os.path.join(out_dir, f"{name}.mp4")
                    subprocess.run([
                        "ffmpeg", "-y", "-i", src,
                        "-c:v", "libx264", "-preset", "fast",
                        "-crf", "18", "-pix_fmt", "yuv420p", dst
                    ], capture_output=True)
                    size_mb = os.path.getsize(dst) / 1024 / 1024
                    paths.append(dst)
                    print(f"  🎬 {name}.mp4 ({size_mb:.1f} MB)")
                    break

        browser.close()
    shutil.rmtree(raw_dir, ignore_errors=True)
    return paths


def main():
    parser = argparse.ArgumentParser(description="Generate animated video slides")
    parser.add_argument("--file", "-f", help="JSON slide definitions file")
    parser.add_argument("--out", "-o", default="./slides_output", help="Output directory")
    parser.add_argument("--width", type=int, default=1920, help="Width in pixels")
    parser.add_argument("--height", type=int, default=1080, help="Height in pixels")
    parser.add_argument("--images-only", action="store_true", help="Only generate PNG images")
    parser.add_argument("--videos-only", action="store_true", help="Only generate MP4 videos")
    args = parser.parse_args()

    # Read input
    if args.file:
        with open(args.file) as f:
            data = json.load(f)
    elif not sys.stdin.isatty():
        data = json.load(sys.stdin)
    else:
        print("Error: provide --file or pipe JSON to stdin")
        sys.exit(1)

    slides = data.get("slides", data if isinstance(data, list) else [data])
    os.makedirs(args.out, exist_ok=True)

    print(f"🎨 Generating {len(slides)} slides ({args.width}×{args.height})")

    if not args.videos_only:
        print("\n📸 Generating images...")
        generate_images(slides, args.out, args.width, args.height)

    if not args.images_only:
        print("\n🎬 Generating videos...")
        generate_videos(slides, args.out, args.width, args.height)

    print(f"\n✅ Done! Output in {args.out}")


if __name__ == "__main__":
    main()
