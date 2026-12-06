"""Build slb_newsletter_mailchimp.zip: the newsletter HTML plus every image it uses.

Usage (from the repo root, after the preview HTML is up to date):
    python tools/make_mailchimp_zip.py

In Mailchimp choose: Create > Email > Code your own > Import zip. Mailchimp uploads the
images to its own hosting and rewrites the links, so the pictures load no matter who
sends the campaign and do not depend on GitHub. The zip is generated, so it is not
committed (see .gitignore).
"""

import re
import sys
import zipfile
from pathlib import Path

SRC = Path("slb_newsletter_preview.html")
OUT = Path("slb_newsletter_mailchimp.zip")
LOGO = Path("assets/slb_logo_email.png")


def main():
    html = SRC.read_text(encoding="utf-8")
    html = re.sub(r'src="data:image/[^"]+"', 'src="assets/slb_logo_email.png"', html, count=1)
    html = html.replace("Bi-Weekly Newsletter PREVIEW", "Bi-Weekly Newsletter")

    files = {}
    def flatten(match):
        path = Path(match.group(1))
        if not path.exists():
            sys.exit(f"Missing image: {path}")
        name = path.name
        if name in files and files[name] != path:
            sys.exit(f"Two different images share the name {name}")
        files[name] = path
        return f'src="images/{name}"'

    html = re.sub(r'src="(assets/[^"]+)"', flatten, html)
    leftovers = re.findall(r'src="(?!images/|https?://)[^"]+"', html)
    if leftovers:
        sys.exit(f"Unexpected image sources: {leftovers}")

    with zipfile.ZipFile(OUT, "w", zipfile.ZIP_DEFLATED) as z:
        z.writestr("index.html", html)
        for name, path in sorted(files.items()):
            z.write(path, f"images/{name}")
    size = OUT.stat().st_size / 1024
    print(f"Wrote {OUT}: index.html + {len(files)} images, {size:.0f} KB")


if __name__ == "__main__":
    main()
