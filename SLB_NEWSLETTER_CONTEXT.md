# SLB Monthly Newsletter — Project Context for Claude Code

## What this project is

The Student Leaders Board (SLB) at Duke Kunshan University (DKU) has a visibility problem. The student body does not know what the board is working on, who the members are, or when to find them. This project is a bi-weekly HTML email newsletter that goes to all ~3,000 people on campus. It is designed once. Every issue, a short data collection and fill script produces the finished email. The send is handled by the Officer of Student Experience, who holds the campus-wide email list.

---

## People involved

- **Muhammad Anas Tahir** — SLB member, project owner, the person you are helping
- **Ivana Nikolova** — SLB Co-Chair
- **Sean Wan** — SLB Co-Chair
- **Avena Daley** — Content Planner, named in the SLB media strategy document
- **Ghulam** — Designer and Account Manager for SLB social media
- **Officer of Student Experience** — holds the campus email list and handles the actual send
- **Chief Communication Officer (CCO)** — suggested Mailchimp as the send platform

---

## The five-stage monthly pipeline

### Stage 1 — Design (one-time, already done)
The HTML template is built. It uses Outlook-safe table-based layout with inline styles. Two versions exist:
- `slb_newsletter_template.html` — production file with `{{TOKENS}}` in place of content
- `slb_newsletter_preview.html` — browser preview with sample content and images embedded as data URIs

Both files are kept in sync by hand: any structural/design change is made to both.

A third, editable design source also exists for making visual changes more easily:
- `editable-source/index.html` + `editable-source/style.css` — real HTML with a real, separate CSS file (normal classes, no inline styles). This is NOT sent as email — email clients (Outlook especially) require inline styles. Changes made here must be manually re-applied to the two inline-style files above before the next send. See `README.md` for the full explanation and workflow.
- `assets/slb_logo.png` — the SLB logo as a real PNG file (extracted from the base64 data URI that was embedded in the preview HTML).

### Stage 2 — Collect (every issue)
SLB members fill the project details form before a set deadline each issue. Each response gives the project title, committee, leads, project period, status (Completed / On-going / Paused), a description, and a photo link (the Qualtrics export, e.g. `SLB - 2026 Impact Report Data Collection_<date>.xlsx`, kept locally and not in git because it contains submitters' email addresses). Tile descriptions are short summaries of columns H–K (What was the project about / Key activities & results / Challenges & next steps / Impact). The form covers variable content only. Stable data (office hours, roles) is stored in a separate semester file and only updated when something actually changes.

### Stage 3 — Assemble (every issue)
A Python fill script reads the form export (Excel/CSV) and the semester file, replaces the tokens in the template, and outputs a finished HTML file.

### Stage 4 — Review (every issue)
One person opens the generated HTML in a browser, checks wording, and clicks every link. This step takes about five minutes.

### Stage 5 — Send
The finished HTML file is uploaded to the send platform (see Distribution below) and sent to the campus list.

---

## Distribution platform

Outlook copy-paste does not work. DKU has ~3,000 people on campus, which eliminates Mailchimp's free tier (500 contact cap) and MailerLite's free tier (1,000 contact cap).

**Current best path:** Campus Engagement already sends its weekly email through Mailchimp. The Officer of Student Experience can create a campaign in that account and use Mailchimp's "Code your own" → "Paste in code" option with our finished HTML, so SLB needs no paid account of its own. Project photos must first be uploaded to Mailchimp's Content Studio (or another public host) and their URLs used in the HTML, since local `assets/` paths only work in the browser preview.

**Fallback paid options if a separate SLB account is needed:**
- Mailchimp Essentials — ~$13/month for up to 5,000 contacts, accepts raw HTML upload
- Brevo (formerly Sendinblue) — free tier allows 9,000 sends/month with no contact limit, 300/day cap (workable for one monthly send)

Both Mailchimp and Brevo accept raw HTML upload, which is the correct workflow. You upload the finished HTML file and the platform renders it exactly as designed, including hosting images.

**Power Automate** availability on the DKU Microsoft 365 license is unconfirmed. It would enable a more automated workflow but is not required.

---

## Brand assets

| Asset | Detail |
|---|---|
| Logo file | `assets/slb_logo.png` — horizontal lockup with icon and Chinese/English text |
| Tower photo | `Tower-008.jpg` — the DKU landmark tower, 1920x2880px |
| Brand blue | `#003399` |
| Brand green | `#15AA43` (pulled from logo file; the strategy doc lists #003366 which is navy, not green) |
| Brand navy | `#003366` (used for footer text) |
| Dark green text | `#00274D` (used for text on green backgrounds) |
| Skin highlight | `#F5DEB3` (wheat, used for the board meeting tile heading highlight) |
| Gold accent | `#FFD700` (used as 4-sided border on the board meeting tile) |
| Email font | Arial (brand fonts Overpass/Interstate cannot render reliably in email clients) |
| SLB email | dku-slb@dukekunshan.edu.cn |
| SLB website | https://campus-life.dukekunshan.edu.cn/student-leader-board/home/ |

---

## Template structure (top to bottom)

1. **Logo bar** — SLB logo centered, white background
2. **Brand rule** — thin two-tone line, 50% blue / 50% green
3. **Title block** — "Student Leaders Board Bi-Weekly Newsletter" and an intro paragraph (no date line — the newsletter is bi-weekly, not monthly)
4. **Board meeting highlight tile** — green background with white text, 4-sided gold border, skin-highlighted heading, white clock icon + date/time row, white pin icon + location row
5. **Completed Projects → Ongoing Projects → Current SLB Surveys** — three sections, stacked full-width, alternating blue/green cards with white text on both colors (the alternation runs continuously down the whole stack, not restarting per section). No status/month label box. Every card has a "Project Leader: Name" line. Project cards (completed and ongoing) also have a "Timeline:" line and a large 270×230 photo on the right; survey cards have a QR code on the right instead.
6. **Co-Chair Office Hours** — table with blue header row (Name / Hours / Where — no Role column, since the section heading already says "Co-Chair"), two rows for Ivana and Sean, location is "SLB Office (CCTE 3023)"
7. **Two QR panels, side by side** — left: "SLB Feedback Platform" (green top border), right: "Office Hours Schedule" (blue top border). Each has a 140px branded QR code (SLB blue, SLB logo in the centre — made with `tools/make_branded_qr.py`) and the line "Scan the QR code or **click here** to access …", where "click here" links to the same page. These replaced the two big CTA buttons (removed 2026-11-29 because they looked heavy).
8. **Committee Abbreviations** — a left-aligned "Committees" key (16px heading, 14px lines), one committee per line, directly under the board meeting box (moved from the bottom 2026-12-02) (a full table was too big) spelling out UEA, SAW and IDI, so readers understand the tags on "Project Leader:" lines (added 2026-11-30 from feedback). Keep it in step with any committee used on a card
9. **Footer** — light grey background, SLB name and email address, plus a "Visit the SLB Website" link to https://campus-life.dukekunshan.edu.cn/student-leader-board/home/

---

## Tokens in the production template

| Token | What it receives |
|---|---|
| `{{LOGO_URL}}` | Hosted URL of the SLB logo PNG |
| `{{INTRO}}` | Short opening paragraph, plain text |
| `{{COMPLETED_CARDS}}` | Generated HTML — one full-width photo card per completed project |
| `{{PROJECT_CARDS}}` | Generated HTML — one full-width photo card per ongoing project |
| `{{SURVEY_CARDS}}` | Generated HTML — one full-width card per current SLB survey. If an issue has no surveys, delete the whole "Current SLB Surveys" heading row and this token from the generated file (the first bi-weekly issue had none) |
| `{{MEETING_DATE}}` | Next board meeting date, e.g. "Monday, April 6, 2026" |
| `{{MEETING_TIME}}` | Next board meeting time, e.g. "7:30 – 8:30 PM" |
| `{{MEETING_LOCATION}}` | Next board meeting location, e.g. "LIB 2001, Duke Kunshan University" |
| `{{IVANA_HOURS}}` | Ivana's office hours string, e.g. "Monday 12:00–1:00 PM" |
| `{{SEAN_HOURS}}` | Sean's office hours string, e.g. "Thursday 2:00–3:00 PM". Write day names in full, not "Mon"/"Wed" |
| `{{OFFICE_HOURS_URL}}` | Office hours schedule page — currently `https://campus-life.dukekunshan.edu.cn/student-leader-board/home/#meet` |
| `{{FEEDBACK_URL}}` | SLB Feedback Platform (Qualtrics) — currently `https://duke.qualtrics.com/jfe/form/SV_5BWorkYw7z1VheC` |
| `{{FEEDBACK_QR_URL}}` | Hosted URL of `assets/qr/feedback-qr.png`. Upload it to Mailchimp and paste the URL here |
| `{{OFFICE_HOURS_QR_URL}}` | Hosted URL of `assets/qr/office-hours-qr.png`. Upload it to Mailchimp and paste the URL here |
| `{{BRAND_RULE_URL}}` | Hosted URL of `assets/brand-rule.png` (the blue/green line under the logo) |
| `{{CLOCK_ICON_URL}}` / `{{PIN_ICON_URL}}` | Hosted URLs of `assets/icons/clock.png` and `assets/icons/pin.png` (white icons for the meeting tile; emojis were dropped because they render inconsistently across email apps) |
| `{{MEETING_NOTE}}` | Optional line under the meeting details (plain, not italic), e.g. `<b>Note:</b> Last Public Board Meeting of the Current Cohort and of 2026.` Leave empty if not needed |

---

## Card HTML models (for the fill script)

### Project card (completed + ongoing; alternating by index, photo on the right)
Cards are full-width and stack vertically. No status/month label box.
All cards are white; put `border-bottom:1px solid #E3E7EE;` on the outer `<td>` (omit for the last card of a group) and use `padding:16px 0` instead of a boxed layout.

Photos: crop and export at 540×460 (2× the display size, so they stay sharp on phones), JPEG ~80% quality. Keep them under ~50 KB each. Name them `assets/photos/<project-slug>.jpg`. For the actual send, upload them to Mailchimp and use the hosted URL as `src`.

```html
<tr>
  <td style="padding:0;border-bottom:1px solid #E3E7EE;">
    <table role="presentation" width="100%" cellpadding="0" cellspacing="0"
      style="border-collapse:collapse;background-color:#333333;border:1px solid #DDE2EA;">
      <tr>
        <td width="306" valign="middle" style="width:306px;padding:16px 16px 16px 0;">
          <table role="presentation" cellpadding="0" cellspacing="0" bgcolor="#003399" style="border-collapse:collapse;background-color:#333333;border:1px solid #DDE2EA;"><tr><td bgcolor="#003399" style="background-color:#333333;border:1px solid #DDE2EA;font-family:Arial,Helvetica,sans-serif;font-size:17px;font-weight:bold;color:#003399;line-height:1.3;">Project Title</td></tr></table>
          <div style="font-family:Arial,Helvetica,sans-serif;font-size:15px;color:#333333;line-height:1.55;padding-top:6px;">One- or two-sentence description.</div>
          <div style="font-family:Arial,Helvetica,sans-serif;font-size:14px;color:#333333;padding-top:16px;"><b>Timeline:</b> April 2026</div>
          <div style="font-family:Arial,Helvetica,sans-serif;font-size:14px;color:#333333;padding-top:4px;"><b>Project Leader:</b> Name (COMMITTEE)</div>
        </td>
        <td width="270" valign="middle" style="width:270px;padding:16px 0;">
          <img src="{{PHOTO_URL}}" width="270" height="230" alt="Short description of the photo"
            style="display:block;border:0;width:270px;height:230px;" />
        </td>
      </tr>
    </table>
  </td>
</tr>
```


### Project card without a photo
Photos are optional. When a project has none, use a single full-width text cell with even 18px padding. Text-only cards are not limited to ~140 characters, but keep descriptions to one or two sentences so the newsletter stays scannable. Use "Project Leaders:" (plural) and comma-separate names when there is more than one leader. If a project has no named leader or timeline yet, drop both lines and show a single `<b>Committee:</b> UEA` line in their place (same style and 22px gap).

```html
<tr>
  <td style="padding:0;border-bottom:1px solid #E3E7EE;">
    <table role="presentation" width="100%" cellpadding="0" cellspacing="0"
      style="border-collapse:collapse;background-color:#333333;border:1px solid #DDE2EA;">
      <tr>
        <td valign="middle" style="padding:18px;">
          <!-- same four lines as the photo card: title, description, Timeline, Project Leader(s) -->
        </td>
      </tr>
    </table>
  </td>
</tr>
```

### Survey card (same as project card, plus a QR code on the right)
Cards under "Current SLB Surveys" use the same left-hand content block (title, description, "Project Leader: Name"), but add a second `<td>` on the right holding a QR code in a white box, linking to that survey's form. Build the QR image URL as `https://api.qrserver.com/v1/create-qr-code/?size=76x76&color=<hex-without-#>&data=<URL-encoded survey form link>` — use `00274D` as the QR color on green cards and `003399` on blue cards so it reads clearly against the white box.

```html
<tr>
  <td style="padding:0 0 8px 0;">
    <table role="presentation" width="100%" cellpadding="0" cellspacing="0"
      style="border-collapse:collapse;background-color:#333333;border:1px solid #DDE2EA;">
      <tr>
        <td valign="middle" style="padding:18px;">
          <div style="font-family:Arial,Helvetica,sans-serif;font-size:17px;
                      font-weight:bold;color:#003399;text-decoration:underline;">Survey Title</div>
          <div style="font-family:Arial,Helvetica,sans-serif;font-size:15px;
                      color:#333333;line-height:1.55;padding-top:6px;">One-line description.</div>
          <div style="font-family:Arial,Helvetica,sans-serif;font-size:12px;
                      color:#333333;padding-top:16px;"><b>Project Leader:</b> Name (COMMITTEE)</div>
        </td>
        <td width="96" valign="middle" align="center" style="width:96px;padding:12px 14px 12px 0;">
          <table role="presentation" cellpadding="0" cellspacing="0" style="border-collapse:collapse;background-color:#333333;">
            <tr><td style="padding:5px;">
              <img src="{{SURVEY_QR_URL}}" width="76" height="76" alt="QR code to the survey form"
                style="display:block;border:0;width:76px;height:76px;" />
            </td></tr>
          </table>
        </td>
      </tr>
    </table>
  </td>
</tr>
```

### Office hours table row
No Role column — the section heading already says "Co-Chair Office Hours". Columns are Name / Hours / Where.
```html
<tr>
  <td align="center" style="text-align:center;padding:9px 10px;border-bottom:1px solid #EEE;
             font-family:Arial,Helvetica,sans-serif;font-size:13px;
             color:#000000;font-weight:bold;">Ivana Nikolova</td>
  <td align="center" style="text-align:center;padding:9px 10px;border-bottom:1px solid #EEE;
             font-family:Arial,Helvetica,sans-serif;font-size:13px;color:#333333;">Monday 12:00–1:00 PM</td>
  <td align="center" style="text-align:center;padding:9px 10px;border-bottom:1px solid #EEE;
             font-family:Arial,Helvetica,sans-serif;font-size:13px;color:#333333;">SLB Office (CCTE 3023)</td>
</tr>
```

---

## Critical technical constraints

- **No flexbox, no CSS grid, no external stylesheets.** Everything must be table-based HTML with inline styles. This is not optional — Outlook desktop renders HTML using Word's engine and will silently break any modern CSS.
- **No external image sources** unless images are hosted at a public URL. Data URIs work in browsers but some email clients strip them. For production sends, images must be hosted.
- **Every link opens in a new tab:** give each `<a>` `target="_blank" rel="noopener"`.
- **Spacing inside tiles uses paragraphs, not tables.** Each tile's text is a set of `<p>` elements with `margin` (e.g. `<p style="margin:22px 0 0 0;…">`). Classic Outlook (Word) honours paragraph margins, but ignores padding on `<div>`s. Nested tables inside tiles also produced thin white lines, so tiles contain no nested tables at all (changed 2026-11-30). Outside tiles, spaced lines may still use single table cells.
- **Tile titles are underlined** with `text-decoration:underline` (restored 2026-11-30). This renders correctly when sent through Mailchimp, the send method. Classic desktop Outlook draws the underline in black.
- **Thin coloured lines must be images.** Outlook makes a table row at least one text line tall, so the 3px blue/green brand rule is `assets/brand-rule.png` (1104×6, shown at 552×3).
- **White page, no frame:** the page behind the newsletter is white and the 600px card has no border, so it blends into the email window.
- **No `display:inline` highlights.** Outlook stretches them across the full width. The meeting heading's cream highlight is a small table cell that only spans the text.
- **Every coloured table/cell also carries a `bgcolor="#hex"` attribute** next to its inline `background-color`, because some email apps keep the attribute but strip the CSS.
- **Don't copy-paste the newsletter into the new Outlook / Outlook on the web.** Its paste filter drops tile colours and text styling. Use Mailchimp, or classic Outlook's "Insert as Text".
- **No `<form>` tags inside the HTML.** Buttons are `<a>` tags styled as buttons, not form elements.
- **No custom fonts.** Arial only. Overpass and Interstate cannot be loaded in email clients.
- **VML markup** is used for background images in Outlook (the `<!--[if gte mso 9]>` blocks). Do not remove these.
- **All widths in px**, not percentages, inside the content column. The content column is 640px wide.
- **No `border-radius`** on table cells. It is used only on `<td>` elements acting as button containers, where Outlook ignores it gracefully.

---

## What has been decided and should not change

- Newsletter is bi-weekly; no month/date line under the title (changed 2026-11-29)
- No "All students are welcome" line on the meeting tile (removed 2026-11-29)
- White text on all green backgrounds, matching the blue cards (changed 2026-11-29). Note: white on `#15AA43` is lower contrast than white on blue, so text on green cards is kept at 13px+ body / 15px titles
- Section headings (Completed / Ongoing / Surveys) are 19px with a green accent bar and 24px space above, so they don't get lost between the large tiles (changed 2026-11-29)
- The two bottom QR codes are SLB-branded and generated by `tools/make_branded_qr.py`, which uses the highest error correction and checks that the result still scans. If a link changes, re-run the script rather than editing the image by hand
- Tile titles are bold white and underlined; "Timeline:" and "Project Leader:" share one format (13px, bold label, plain value, not italic) with a blank-line gap (22px) after the description (changed 2026-11-29)
- Project photos are 270×230 with an identical 12px gap above, right of and below every photo; the photo sets the tile height. To keep that gap consistent, each description must be about 140 characters or less (one or two short sentences) so the text never grows taller than the photo (changed 2026-11-29)
- Coco Zhang is credited as "(Former Chief Sustainability Officer)" instead of "(EXEC)", so no EXEC tag or key entry is used (changed 2026-12-02)
- Every "Project Leader:" line ends with the leader's committee abbreviation in brackets, e.g. "Khadija Masood (UEA)". Committees: UEA (University and External Affairs), SAW (Student Advocacy and Welfare), IDI (Intercultural Engagement, Diversity and Inclusion), plus EXEC (Executive Committee). Join it to the name with `&nbsp;` so it never wraps onto its own line. Take it from the "Committee/Portfolio" column of the project form
- Office hours table: co-chairs listed by full name; column headers and cells are centre-aligned (changed 2026-11-30)
- Larger tile text for readability: titles 17px, descriptions 15px, Timeline/Project Leader 14px; email widened to 640px to make room (changed 2026-12-02)
- Every tile (projects and surveys) has the same very light grey background #F4F6F9 (with matching `bgcolor`), no border, and a 10px white gap below it. Earlier blue/green tiles and plain white tiles with dividers were both rejected (changed 2026-12-03). Photo tiles: text cell 276px wide with padding 12px 16px 12px 18px, photo cell padding 12px 12px 12px 0; text-only tiles padding 16px 18px
- Projects are grouped under committee headings in this order: UEA, SAW, IDI, then "Cabinet Officers" (Coco Zhang's two solo projects, Climate Education and Earth Week). Within a group, order by start date, then end date (ongoing ends last); projects with no dates go last and show "Status: Ongoing" (a project with a timeline never shows a Status line). There are no separate Completed/Ongoing sections. Within each group, projects with photos come first (in date order), then text-only projects (in date order) (changed 2026-12-06). A co-led project goes under its first-listed lead's committee (Storage Rooms is under SAW)
- "Current SLB Surveys" sits above the committee sections. Each survey is a text-only tile: title, a factual 2–4 sentence description (who it is for, what it asks, why it matters, how long it takes; no clickbait), "Project:", "Committee:", then a bold blue "Click here to fill out the survey" link. Drop the section when there are no surveys (added 2026-12-03)
- Every project tile shows exactly two detail lines: "Timeline:" and "Project Leader:". Undated ongoing work uses "Timeline: Ongoing"; an unknown leader is left blank ("Project Leader:" with nothing after it) until confirmed. No Status or Committee lines on project tiles (changed 2026-12-06; this replaces the older Status/Committee format). Leaders still to confirm: Nerds & Opportunities, Resource Consolidation, D'KUmpass
- Leader names do not repeat the committee of the section they sit in (e.g. "Minnie Hu", not "Minnie Hu (IDI)" under the IDI heading). A tag is kept only when it differs from the section, e.g. "Jessie Tavinjil (IDI)" on a UEA project, or a title like "(Former Chief Sustainability Officer)" (changed 2026-12-06). The source data keeps the full tags; the build strips matching ones
- The SAW section is in a hand-set order: LCC–SLB Liaison, Shuttle Bus, Free Professional Rental Clothing, Vending Machine, SLB Newsletter, DKU Hub Course Registration, On-Campus Storage Rooms (set 2026-12-06). It overrides the photo-first/date rule; to change it edit `MANUAL_ORDER` in the build script
- Leaders without a committee tag who are fellows are written as "UEA Fellow Name" (Resource Consolidation: Mereyli Baisariyeva; D'KUmpass: Clíona Eve Marshall). Nerds & Opportunities and DKU–Duke Relations are led by Carly Ann Nabinger (changed 2026-12-06)
- Clean white background, including the page behind the newsletter (no grey frame, no card border; changed 2026-11-30) — the tower watermark was tried and removed because it hurt readability
- Logo centered at the top
- Projects and surveys stack as full-width alternating blue/green cards, not side-by-side columns (changed 2026-09-25 — two narrow columns felt cramped)
- Cards carry no status/month label box ("Active" / "Planning" / "April" tags were removed 2026-09-26 as unnecessary clutter)
- Every project/survey card has a "Project Leader: Name" line so students know who to contact
- Survey cards (only, under "Current SLB Surveys") carry a QR code on the right side of the tile linking to that survey's form, in a white box for scan contrast
- Placeholder/sample project leader names are limited to Ivana and Sean only (changed 2026-09-26)
- Office hours table shows only the two co-chairs (Ivana and Sean) for the current demo period, with no Role column (the "Co-Chair Office Hours" heading already states the role)
- SLB Office is written as "SLB Office (CCTE 3023)" so the room number is explicit
- Brand rule below the logo is 50% blue / 50% green (changed 2026-09-25 from a 60/40 split)
- The board meeting tile uses the 4-sided gold border approach (outer table cell as border, inner green table as content)
- No big CTA buttons. Instead, two QR panels side by side at the bottom (feedback platform, then office hours), each with a "click here" link for people reading on the device they'd scan with

---

## What is still open / next steps

1. Get hosted URLs (e.g. Mailchimp Content Studio) for the logo, project photos, QR codes and meeting icons so the `{{..._URL}}` tokens can be filled
2. Draft the Microsoft Form field list (locks the data columns before writing the fill script)
3. Write the Python fill script that reads the form export and produces the finished HTML
4. Confirm whether DKU Microsoft 365 includes Power Automate (optional, for later automation)
