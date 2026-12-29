#!/usr/bin/env python3
"""Builds index.html, support.html, privacy.html and terms.html from the Markdown in src/.
Needs pandoc. Run from this folder: python3 build.py"""
import re, subprocess, pathlib
here = pathlib.Path(__file__).parent
pages = {"index": "DiabetesCare", "support": "DiabetesCare support", "privacy": "DiabetesCare privacy policy", "terms": "DiabetesCare terms of use"}
for name, title in pages.items():
    md = (here / "src" / f"{name}.md").read_text()
    md = re.sub(r"^_Last updated: ([^.]+)\..*_$", r"_Last updated: \1._", md, flags=re.M)
    body = subprocess.run(["pandoc", "-f", "markdown-smart-auto_identifiers+autolink_bare_uris", "-t", "html"], input=md, capture_output=True, text=True, check=True).stdout
    body = body.replace("<p><em>Last updated", '<p class="meta"><em>Last updated')
    if name == "index":
        body = '<img class="hero-icon" src="icon.png" alt="DiabetesCare app icon">\n' + body
    nav = "".join(f'<a href="{href}"{" aria-current=\"page\"" if n == name else ""}>{label}</a>'
                  for n, href, label in [("support", "support.html", "Support"), ("privacy", "privacy.html", "Privacy"), ("terms", "terms.html", "Terms")])
    html = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<link rel="icon" href="icon.png">
<link rel="stylesheet" href="page.css">
</head>
<body>
<div class="wrap">
<header><a class="brand" href="./"><img src="icon.png" alt="">DiabetesCare</a><nav>{nav}</nav></header>
<main>
{body}</main>
<footer>Made by Angad Kumar. DiabetesCare isn't a medical device and doesn't give dosing advice.</footer>
</div>
</body>
</html>
"""
    (here / f"{name}.html").write_text(html)
    print("built", name)
