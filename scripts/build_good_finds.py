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

rows = []
with open(ROOT / "data" / "good-finds.csv", newline="", encoding="utf-8") as f:
    for r in csv.DictReader(f):
        if r.get("approved", "").strip().upper() == "TRUE" and r.get("asin", "").strip():
            rows.append(r)

if rows:
    cards = "\n".join(
        f'    <li class="card"><h3>{html.escape(r["name"])}</h3>'
        f'<p>{html.escape(r["one_line"])}</p>'
        f'<a class="btn btn-primary" style="margin-top:14px" rel="sponsored noopener" '
        f'href="https://www.amazon.com/dp/{html.escape(r["asin"].strip())}?tag={TAG}">View on Amazon</a></li>'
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
  <p class="lead">Things we love and would use ourselves, linked to Amazon.</p>
  <div class="disclosure" style="margin-top:24px">{DISCLOSURE}</div>
</div></section>
<section class="section section-pink"><div class="wrap">
  {grid}
</div></section>
<section class="section"><div class="wrap disclosure">{DISCLOSURE}</div></section>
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
