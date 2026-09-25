# SLB Monthly Newsletter — Project Context for Claude Code

## What this project is

The Student Leaders Board (SLB) at Duke Kunshan University (DKU) has a visibility problem. The student body does not know what the board is working on, who the members are, or when to find them. This project is a monthly HTML email newsletter that goes to all ~3,000 people on campus. It is designed once. Every month, a short data collection and fill script produces the finished email. The send is handled by the Officer of Student Experience, who holds the campus-wide email list.

---

## People involved

- **Muhammad Anas Tahir** — SLB member, project owner, the person you are helping
- **Ivana** — SLB Co-Chair
- **Sean** — SLB Co-Chair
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

### Stage 2 — Collect (monthly)
SLB members fill a Microsoft Form before a set deadline each month. The form covers variable content only. Stable data (office hours, roles) is stored in a separate semester file and only updated when something actually changes.

### Stage 3 — Assemble (monthly)
A Python fill script reads the form export (Excel/CSV) and the semester file, replaces the tokens in the template, and outputs a finished HTML file.

### Stage 4 — Review (monthly)
One person opens the generated HTML in a browser, checks wording, and clicks every link. This step takes about five minutes.

### Stage 5 — Send
The finished HTML file is uploaded to the send platform (see Distribution below) and sent to the campus list.

---

## Distribution platform

Outlook copy-paste does not work. DKU has ~3,000 people on campus, which eliminates Mailchimp's free tier (500 contact cap) and MailerLite's free tier (1,000 contact cap).

**Current best path:** Ask the Officer of Student Experience what tool Campus Engagement uses for their weekly email. They already send to all 3,000 people every week. Plugging the finished HTML into their existing system avoids new accounts, costs, and IT policy questions.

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
3. **Title block** — "Student Leaders Board Monthly Updates", month, intro paragraph
4. **Board meeting highlight tile** — green background, 4-sided gold border, skin-highlighted heading, clock emoji + date/time row, pin emoji + location row, italic CTA nudge
5. **Ongoing Projects + Current SLB Surveys** — stacked full-width, single column, alternating blue/green cards (the alternation runs continuously down the whole stack, not restarting per section). No status/month label box. Every card has a "Project Leader: Name" line.
6. **Co-Chair Office Hours** — table with blue header row (Member / Hours / Where — no Role column, since the section heading already says "Co-Chair"), two rows for Ivana and Sean, location is "SLB Office (CCTE 3023)"
7. **Two CTA buttons** — "Office Hours Schedule" (blue) and "SLB Feedback Platform" (green), side by side
8. **Feedback QR code** — bordered box below the buttons with a QR code (generated via the qrserver.com API, encoding `{{FEEDBACK_URL}}`) and the caption "Scan to open the SLB Feedback Platform"
9. **Footer** — light grey background, SLB name and email address

---

## Tokens in the production template

| Token | What it receives |
|---|---|
| `{{LOGO_URL}}` | Hosted URL of the SLB logo PNG |
| `{{MONTH}}` | e.g. "March 2026" |
| `{{INTRO}}` | Short opening paragraph, plain text |
| `{{PROJECT_CARDS}}` | Generated HTML — one full-width card per ongoing project |
| `{{SURVEY_CARDS}}` | Generated HTML — one full-width card per current SLB survey (formerly `{{INITIATIVE_CARDS}}` / "Future Initiatives") |
| `{{MEETING_DATE}}` | Next board meeting date, e.g. "Monday, April 6, 2026" |
| `{{MEETING_TIME}}` | Next board meeting time, e.g. "7:30 – 8:30 PM" |
| `{{MEETING_LOCATION}}` | Next board meeting location, e.g. "LIB 2001, Duke Kunshan University" |
| `{{IVANA_HOURS}}` | Ivana's office hours string, e.g. "Mon 2:00–4:00 PM" |
| `{{SEAN_HOURS}}` | Sean's office hours string |
| `{{OFFICE_HOURS_URL}}` | Live link to the full office hours schedule page |
| `{{FEEDBACK_URL}}` | Live link to the SLB recommendations/feedback form |
| `{{FEEDBACK_QR_URL}}` | QR code image URL for the feedback form — build as `https://api.qrserver.com/v1/create-qr-code/?size=140x140&color=003399&data=` + URL-encoded `{{FEEDBACK_URL}}` |

---

## Card HTML models (for the fill script)

### Project card (alternating by index, no survey QR)
Cards are full-width (no longer in a two-column side-by-side layout) and stack vertically. No status/month label box (the old "Active" / "Planning" / "April" tag on the left has been removed). Each card has a "Project Leader: Name" line so students know who to contact. The blue/green alternation runs continuously across the combined Ongoing Projects + Current SLB Surveys list — index continues into the surveys section rather than resetting.
Even index (0, 2, 4…) = blue background (`#003399`), white text (`#FFFFFF` heading, `#EAF0FF` body).
Odd index (1, 3, 5…) = green background (`#15AA43`), dark text (`#00274D` heading and body).

```html
<tr>
  <td style="padding:0 0 8px 0;">
    <table role="presentation" width="100%" cellpadding="0" cellspacing="0"
      style="border-collapse:collapse;background-color:#003399;">
      <tr>
        <td valign="middle" style="padding:14px 16px;">
          <div style="font-family:Arial,Helvetica,sans-serif;font-size:13px;
                      font-weight:bold;color:#FFFFFF;">Project Title</div>
          <div style="font-family:Arial,Helvetica,sans-serif;font-size:12px;
                      color:#EAF0FF;line-height:1.5;padding-top:4px;">One-line description.</div>
          <div style="font-family:Arial,Helvetica,sans-serif;font-size:12px;
                      color:#EAF0FF;font-style:italic;padding-top:6px;">Project Leader: Name</div>
        </td>
      </tr>
    </table>
  </td>
</tr>
```

For odd-index cards, swap: `background-color:#15AA43`, text/body color `#00274D`.

### Survey card (same as project card, plus a QR code on the right)
Cards under "Current SLB Surveys" use the same left-hand content block (title, description, "Project Leader: Name"), but add a second `<td>` on the right holding a QR code in a white box, linking to that survey's form. Build the QR image URL as `https://api.qrserver.com/v1/create-qr-code/?size=66x66&color=<hex-without-#>&data=<URL-encoded survey form link>` — use `00274D` as the QR color on green cards and `003399` on blue cards so it reads clearly against the white box.

```html
<tr>
  <td style="padding:0 0 8px 0;">
    <table role="presentation" width="100%" cellpadding="0" cellspacing="0"
      style="border-collapse:collapse;background-color:#15AA43;">
      <tr>
        <td valign="middle" style="padding:14px 16px;">
          <div style="font-family:Arial,Helvetica,sans-serif;font-size:13px;
                      font-weight:bold;color:#00274D;">Survey Title</div>
          <div style="font-family:Arial,Helvetica,sans-serif;font-size:12px;
                      color:#00274D;line-height:1.5;padding-top:4px;">One-line description.</div>
          <div style="font-family:Arial,Helvetica,sans-serif;font-size:12px;
                      color:#00274D;font-style:italic;padding-top:6px;">Project Leader: Name</div>
        </td>
        <td width="86" valign="middle" align="center" style="padding:10px 14px 10px 0;">
          <table role="presentation" cellpadding="0" cellspacing="0" style="border-collapse:collapse;background-color:#FFFFFF;">
            <tr><td style="padding:5px;">
              <img src="{{SURVEY_QR_URL}}" width="66" height="66" alt="QR code to the survey form"
                style="display:block;border:0;width:66px;height:66px;" />
            </td></tr>
          </table>
        </td>
      </tr>
    </table>
  </td>
</tr>
```

### Office hours table row
No Role column — the section heading already says "Co-Chair Office Hours". Columns are Member / Hours / Where.
```html
<tr>
  <td style="padding:9px 10px;border-bottom:1px solid #EEE;
             font-family:Arial,Helvetica,sans-serif;font-size:13px;
             color:#000000;font-weight:bold;">Ivana</td>
  <td style="padding:9px 10px;border-bottom:1px solid #EEE;
             font-family:Arial,Helvetica,sans-serif;font-size:13px;color:#333333;">Mon 2:00–4:00 PM</td>
  <td style="padding:9px 10px;border-bottom:1px solid #EEE;
             font-family:Arial,Helvetica,sans-serif;font-size:13px;color:#333333;">SLB Office (CCTE 3023)</td>
</tr>
```

---

## Critical technical constraints

- **No flexbox, no CSS grid, no external stylesheets.** Everything must be table-based HTML with inline styles. This is not optional — Outlook desktop renders HTML using Word's engine and will silently break any modern CSS.
- **No external image sources** unless images are hosted at a public URL. Data URIs work in browsers but some email clients strip them. For production sends, images must be hosted.
- **No `<form>` tags inside the HTML.** Buttons are `<a>` tags styled as buttons, not form elements.
- **No custom fonts.** Arial only. Overpass and Interstate cannot be loaded in email clients.
- **VML markup** is used for background images in Outlook (the `<!--[if gte mso 9]>` blocks). Do not remove these.
- **All widths in px**, not percentages, inside the content column. The content column is 580px wide.
- **No `border-radius`** on table cells. It is used only on `<td>` elements acting as button containers, where Outlook ignores it gracefully.

---

## What has been decided and should not change

- Clean white background — the tower watermark was tried and removed because it hurt readability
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
- Two buttons at the bottom, not one
- A QR code (linking to the SLB Feedback Platform) sits in its own bordered box directly below the two buttons, for people who'd rather scan than click

---

## What is still open / next steps

1. Confirm which send platform the Officer of Student Experience uses for Campus Engagement weekly emails
2. Get hosted URLs for the SLB logo so `{{LOGO_URL}}` can be filled permanently
3. Confirm Ivana's and Sean's actual office hour times to replace `{{IVANA_HOURS}}` and `{{SEAN_HOURS}}`
4. Draft the Microsoft Form field list (locks the data columns before writing the fill script)
5. Write the Python fill script that reads the form export and produces the finished HTML
6. Confirm whether DKU Microsoft 365 includes Power Automate (optional, for later automation)
