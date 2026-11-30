# SLB Bi-Weekly Newsletter

Bi-weekly HTML email newsletter for the Duke Kunshan University Student Leaders Board (SLB). Full project background, pipeline, and design decisions are in [`SLB_NEWSLETTER_CONTEXT.md`](SLB_NEWSLETTER_CONTEXT.md) — read that first.

## Files in this repo

| Path | What it is | Edit it in |
|---|---|---|
| `editable-source/index.html` + `editable-source/style.css` | The design source — real HTML + a real, separate CSS file with normal classes. This is where you make visual changes. | VS Code, with a Live Server extension for instant preview |
| `slb_newsletter_preview.html` | The production design with sample content, all CSS **inlined** into `style="..."` on every element. This is what a browser or email client actually renders. | Generated from `editable-source/` (see below) |
| `slb_newsletter_template.html` | Same as the preview, but with `{{TOKENS}}` in place of monthly content, for the fill script to populate | Generated from `editable-source/` (see below) |
| `assets/slb_logo.png` | The SLB logo, extracted as a real PNG (previously only existed embedded as base64 inside the preview HTML) | — |
| `assets/qr/` | Branded QR codes for the feedback platform and office hours page | Regenerate with `tools/make_branded_qr.py` |
| `tools/make_branded_qr.py` | Makes an SLB-branded QR (SLB blue, logo in the middle) for any link and checks that it scans | `python tools/make_branded_qr.py "<link>" assets/qr/<name>.png` |
| `assets/photos/` | Project photos, cropped to 540×460 and compressed (~25–50 KB each) | Any image editor |

## Why two versions exist

Email clients — Outlook especially — do not support `<link rel="stylesheet">`, CSS classes, flexbox, or grid. Outlook renders HTML using Microsoft Word's rendering engine, which only reliably understands table-based layout with **inline** `style="..."` attributes on each element. So:

- **Design and edit** in `editable-source/` — normal HTML/CSS, opens correctly in any code editor, easy to reason about.
- **Send** using `slb_newsletter_preview.html` / `slb_newsletter_template.html` — same design, translated into Outlook-safe inline styles and table layout.

If you change the design in `editable-source/`, the change must be manually re-applied to the two inline-style files before the next send (or ask Claude Code to do the translation — that's what happened to produce the current files).

## Quick start

1. **To tweak colors, spacing, or text and see it live:** open `editable-source/index.html` in VS Code, install the "Live Server" extension, right-click → "Open with Live Server".
2. **To check what the actual email looks like:** double-click `slb_newsletter_preview.html` to open it in your browser.
3. **To send each issue:** follow the 5-stage pipeline in `SLB_NEWSLETTER_CONTEXT.md` (collect form responses → fill `slb_newsletter_template.html` → review → send).
4. **Sending through Mailchimp:** Campus Engagement's Mailchimp account can send it; no SLB subscription is needed. Upload the project photos to Mailchimp's Content Studio, replace each `assets/photos/...` path with the hosted URL, then create a campaign using **Code your own → Paste in code**.

## Brand reference

| Color | Hex | Used for |
|---|---|---|
| Brand blue | `#003399` | Primary brand color, alternating tile background |
| Brand green | `#15AA43` | Secondary brand color, alternating tile background |
| Brand navy | `#003366` | Footer text |
| Dark green text | `#00274D` | Text on green backgrounds |
| Skin highlight | `#F5DEB3` | Board meeting tile heading highlight |
| Gold accent | `#FFD700` | Border around the board meeting tile |

Font is Arial only — email clients cannot reliably load custom fonts.
