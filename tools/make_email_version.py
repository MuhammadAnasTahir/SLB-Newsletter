"""Turn slb_newsletter_preview.html into slb_newsletter_email.html, ready to send.

Usage (from the repo root, after committing and pushing any new images):
    python tools/make_email_version.py

Email apps and Mailchimp cannot load images from your computer, so every local
image path (assets/...) is rewritten to its public copy in the GitHub repo, and
the embedded base64 logo is replaced with a hosted, email-sized logo.
The script then checks that every image URL actually loads.
"""

import re
import sys
import urllib.request

BASE = "https://raw.githubusercontent.com/MuhammadAnasTahir/SLB-Newsletter/main/"
SRC = "slb_newsletter_preview.html"
OUT = "slb_newsletter_email.html"


def main():
    html = open(SRC, encoding="utf-8").read()
    html = re.sub(r'src="data:image/[^"]+"', f'src="{BASE}assets/slb_logo_email.png"', html, count=1)
    html = re.sub(r'src="(assets/[^"]+)"', lambda m: f'src="{BASE}{m.group(1)}"', html)

    urls = sorted(set(re.findall(r'src="(https?://[^"]+)"', html)))
    broken = []
    for url in urls:
        try:
            with urllib.request.urlopen(url, timeout=30) as r:
                if r.status != 200:
                    broken.append(url)
        except Exception:
            broken.append(url)
    if broken:
        sys.exit("These images do not load (did you push them to GitHub?):\n  " + "\n  ".join(broken))

    html = html.replace("Bi-Weekly Newsletter PREVIEW", "Bi-Weekly Newsletter EMAIL VERSION (generated - do not edit)")
    open(OUT, "w", encoding="utf-8", newline="").write(html)
    print(f"Wrote {OUT}: {len(urls)} images, all loading.")


if __name__ == "__main__":
    main()
