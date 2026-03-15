# Slide Types & Patterns

## Available Slide Types

Build slides by combining these patterns in the `html` field:

### 1. Split Layout (Left Title + Right Content)
Best for: Feature explanations, comparisons, tutorials

```html
<div class="bg-grid"></div>
<div class="divider"></div>
<div class="container">
  <div class="left-panel">
    <div class="s-number">01</div>
    <div class="s-icon">🔐</div>
    <div class="s-title-en">ENGLISH LABEL</div>
    <div class="s-title-zh">中文标题</div>
    <div class="s-subtitle">副标题说明文字</div>
  </div>
  <div class="right-panel">
    <!-- Content cards here -->
  </div>
</div>
```

### 2. Comparison (Bad vs Good)
Best for: Before/after, wrong vs right

Right panel content:
```html
<div class="info-card bad">
  <span class="card-badge badge-red">❌ 错误做法</span>
  <div class="code-block"><!-- code --></div>
</div>
<div style="text-align:center;font-size:36px;color:#22d3ee;">↓</div>
<div class="info-card good">
  <span class="card-badge badge-green">✅ 正确做法</span>
  <div class="code-block"><!-- code --></div>
</div>
```

### 3. Chat Simulation
Best for: Social engineering demos, conversation flows

```html
<div class="msg">
  <div class="avatar" style="background:#313244;">👤</div>
  <div class="bubble">
    <div style="font-size:13px;color:#6c7086;">Name</div>
    Message text
  </div>
</div>
```

### 4. Data Table
Best for: Cost breakdowns, feature matrices

```html
<table class="data-table">
  <tr><th>Column</th><th>Column</th></tr>
  <tr><td>Data</td><td class="danger">$100</td></tr>
</table>
```

### 5. Flow Chart
Best for: Attack chains, process flows

```html
<div class="flow-row">
  <div class="flow-box">Step 1</div>
  <div class="flow-arrow">→</div>
  <div class="flow-box danger-box">Step 2</div>
</div>
```

### 6. Summary Cards Grid
Best for: Recap slides, overview

```html
<div style="display:grid; grid-template-columns:repeat(N,1fr); gap:24px;">
  <div class="info-card" style="text-align:center;padding:28px 20px;">
    <div style="font-size:48px;">🔐</div>
    <div style="font-size:20px;color:#fff;font-weight:900;">Title</div>
    <div style="font-size:14px;color:rgba(255,255,255,0.5);">Desc</div>
  </div>
</div>
```

### 7. Code Reveal (Terminal/Editor)
Best for: Code walkthroughs, config demos

```html
<div style="background:#1e1e2e;border:1px solid #313244;border-radius:16px;padding:28px;">
  <!-- Titlebar -->
  <div style="display:flex;gap:8px;margin-bottom:16px;">
    <div style="width:12px;height:12px;border-radius:50%;background:#f38ba8;"></div>
    <div style="width:12px;height:12px;border-radius:50%;background:#f9e2af;"></div>
    <div style="width:12px;height:12px;border-radius:50%;background:#a6e3a1;"></div>
  </div>
  <div class="code-block">
    <span class="key">key:</span> <span class="str">value</span>
  </div>
</div>
```

## Animation Patterns

Add animation via CSS in the slide's `css` field:

### Fade-in sequence (items appear one by one)
```css
.item { opacity: 0; animation: fadeIn 0.4s forwards; }
.item:nth-child(1) { animation-delay: 0.5s; }
.item:nth-child(2) { animation-delay: 1.0s; }
```

### Scroll animation
```css
.content { animation: scrollUp 8s ease-in-out 1s forwards; }
@keyframes scrollUp { 0%{transform:translateY(0)} 100%{transform:translateY(-1200px)} }
```

### Type-in effect
```css
.line { opacity:0; animation: fadeIn 0.3s forwards; }
.line:nth-child(1) { animation-delay: 0.5s; }
.line:nth-child(2) { animation-delay: 1.0s; }
```

## Color Palette

| Token | Hex | Use |
|-------|-----|-----|
| cyan | #22d3ee | Accent, labels |
| green | #a6e3a1 / #10b981 | Safe, positive |
| red | #f38ba8 / #ef4444 | Danger, negative |
| orange | #fab387 / #f97316 | Warning |
| purple | #cba6f7 | Code functions |
| yellow | #f9e2af / #fbbf24 | Strings, highlights |
| text | #cdd6f4 | Body text |
| muted | #6c7086 | Comments |
| bg-dark | #0a0f1a | Slide background |
| bg-editor | #1e1e2e | Code editor bg |

## JSON Input Format

```json
{
  "slides": [
    {
      "name": "01-feature-name",
      "duration_ms": 12000,
      "bg": "#0a0f1a",
      "html": "<div>...</div>",
      "css": ".custom { color: red; }",
      "screenshot_delay_ms": 500,
      "screenshot_at_end": false
    }
  ]
}
```

| Field | Required | Default | Description |
|-------|----------|---------|-------------|
| name | yes | - | Output filename (no extension) |
| html | yes | - | Slide HTML content |
| duration_ms | no | 10000 | Video recording duration |
| bg | no | #0a0f1a | Background color |
| css | no | "" | Additional CSS |
| screenshot_delay_ms | no | 500 | Wait before screenshot |
| screenshot_at_end | no | false | Screenshot after animation |
