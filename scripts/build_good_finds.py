"""Build good-finds.html from data/good-finds.csv.

Only rows with approved=TRUE appear. Each link is an Amazon detail-page URL
with the Associates tracking ID, the form described in Amazon's Associates
policies. Confirm one link against Amazon's Link Builder before the first build.
"""
import csv, html, pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
TAG = "nicandmagstud-20"
DISCLOSURE = ('<p>As an Amazon Associate I earn from qualifying purchases.</p>'
              '<p>CERTAIN CONTENT THAT APPEARS ON THIS SITE COMES FROM AMAZON. '
              'THIS CONTENT IS PROVIDED "AS IS" AND IS SUBJECT TO CHANGE OR REMOVAL AT ANY TIME.</p>')

LINKS = {'B0DRJ1K44N': 'https://www.amazon.com/dp/B0DRJ1K44N/ref=cm_sw_r_as_gl_api_gl_i_PW7617231EASPXPG8PZE?linkCode=ml1&tag=nicandmagstud-20&linkId=d69fca771d500c44421b8014e31f0e2c&gaOptInStatus=true', 'B01M9I779L': 'https://www.amazon.com/dp/B01M9I779L/ref=cm_sw_r_as_gl_api_gl_i_9GH1B23D9S4384XKM3MH?linkCode=ml1&tag=nicandmagstud-20&linkId=be84479599c773c9a38cfaa6776dc004&gaOptInStatus=true', 'B08L7LGRC4': 'https://www.amazon.com/dp/B08L7LGRC4/ref=cm_sw_r_as_gl_api_gl_i_XB38XDJA4VDWVKA8NC53?linkCode=ml1&tag=nicandmagstud-20&linkId=a324e7cf56baa7e68cbd3f6c7bf9f525&gaOptInStatus=true'}
def photo(r):
    src = (r.get("image_file") or "").strip()
    if src:
        return f'<img class="card-photo" src="{html.escape(src)}" alt="{html.escape(r["name"])}" width="800" height="1000" loading="lazy" />'
    return '<div class="card-photo card-photo-empty" aria-hidden="true"></div>'

rows = []
with open(ROOT / "data" / "good-finds.csv", newline="", encoding="utf-8") as f:
    for r in csv.DictReader(f):
        if r.get("approved", "").strip().upper() == "TRUE" and r.get("asin", "").strip():
            rows.append(r)

if rows:
    cards = "\n".join(
        f'    <li class="card">{photo(r)}<h3>{html.escape(r["name"])}</h3>'
        f'<p>{html.escape(r["one_line"])}</p>'
        f'<span class="paid-link">Paid link</span>'
        f'<a class="btn btn-primary buy" rel="sponsored noopener" '
        f'href="{html.escape(LINKS[r["asin"].strip()])}">View on Amazon</a></li>'
        for r in rows)
    grid = f'<ul class="grid">\n{cards}\n  </ul>'
else:
    grid = '<p class="lead">New finds are on the way.</p>'

page = f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8" />
<meta name="viewport" content="width=device-width, initial-scale=1" />
<title>Good Finds | Nic &amp; Mag Studios</title>
<meta name="description" content="Curated finds from Nic &amp; Mag Studios. As an Amazon Associate we earn from qualifying purchases." />
<link rel="icon" href="logo-stacked.png" />
<link rel="stylesheet" href="styles.css" />
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
<header class="site-header">
  <div class="wrap">
    <a href="index.html" aria-label="Nic and Mag Studios home"><img class="brand-logo" src="logo-stacked.png" alt="Nic &amp; Mag Studios" width="984" height="752" /></a>
    <nav class="site-nav" aria-label="Primary">
      <a href="shop.html">Shop</a>
      <a href="good-finds.html" aria-current="page">Good Finds</a>
      <a href="collections.html">Collections</a>
      <a href="launch.html#about">About</a>
      <a href="launch.html#contact">Contact</a>
    </nav>
  </div>
</header>
<main id="main">
<section class="hero"><div class="wrap">
  <p class="eyebrow">Curated discoveries</p>
  <h1>Good Finds</h1>
  <p class="lead">Things we love from Amazon.</p>
</div></section>
<section class="section section-pink"><div class="wrap">
  {grid}
</div></section>
<section class="section"><div class="wrap disclosure disclosure-foot">{DISCLOSURE}</div></section>
</main>
<footer class="site-footer">
  <div class="wrap">
    <p>&copy; 2026 Nic &amp; Mag Studios LLC &middot; Oklahoma</p>
    <p><a href="mailto:hello@nicandmagstudios.com">hello@nicandmagstudios.com</a></p>
  </div>
</footer>
</body>
</html>
'''
(ROOT / "good-finds.html").write_text(page, encoding="utf-8")
print(f"Built good-finds.html with {len(rows)} approved product(s).")
