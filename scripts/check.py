#!/usr/bin/env python3
"""Pre-publish static verification script for TOUGHNK."""

import glob
import os
import re
import shutil
import subprocess
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(ROOT)

errors = []


def check(cond, msg):
    if cond:
        print(f"  [PASS] {msg}")
    else:
        print(f"  [FAIL] {msg}")
        errors.append(msg)


print("== TOUGHNK Pre-Publish Check ==")

# 1. Core files exist
required_files = [
    "index.html",
    "404.html",
    "archives/index.html",
    "about/index.html",
    "assets/site.css",
    "assets/site.js",
    ".nojekyll",
    "wrangler.jsonc",
    ".assetsignore",
]
missing = [f for f in required_files if not os.path.exists(f)]
check(not missing, f"Core deployment files present (missing: {missing})")

# 2. Local links & assets across all HTML files
html_files = sorted(glob.glob("**/*.html", recursive=True))
broken_links = []
bad_html = []
for f in html_files:
    txt = open(f, "r", encoding="utf-8").read()
    if "</html>" not in txt.lower():
        bad_html.append(f)
    for m in re.findall(r"""(?:src|href)=["']([^"']+)["']""", txt):
        if m.startswith(("http://", "https://", "#", "mailto:", "javascript:")):
            continue
        path_only = m.split("#", 1)[0].split("?", 1)[0]
        p = path_only.lstrip("/")
        if p == "":
            target = "index.html"
        elif os.path.isdir(p):
            target = os.path.join(p, "index.html")
        else:
            target = p
        if not os.path.exists(target):
            broken_links.append((f, m, target))

check(not bad_html, f"All {len(html_files)} HTML files properly closed (invalid: {bad_html})")
check(not broken_links, f"Zero broken local links across {len(html_files)} HTML files")
for b in broken_links[:10]:
    print(f"         broken: {b[0]} -> {b[1]} (expected {b[2]})")

# 3. No hardcoded site domain URLs
hardcoded = []
for ext in ("*.html", "*.css", "*.js"):
    for f in glob.glob(f"**/{ext}", recursive=True):
        txt = open(f, "r", encoding="utf-8").read()
        if re.search(r"kongdada\.github\.io|toughnk\.pages\.dev", txt):
            hardcoded.append(f)
check(not hardcoded, f"No hardcoded site domain URLs (found: {hardcoded})")

# 4. Article count consistency (home vs archives vs actual post files)
note_posts = [f for f in glob.glob("notes/*.html") if os.path.basename(f) != "index.html"]
legacy_posts = (
    glob.glob("2017/**/index.html", recursive=True)
    + glob.glob("2018/**/index.html", recursive=True)
    + glob.glob("2020/**/index.html", recursive=True)
)
actual_count = len(note_posts) + len(legacy_posts)
home_html = open("index.html", "r", encoding="utf-8").read()
archive_html = open("archives/index.html", "r", encoding="utf-8").read()
home_items = len(re.findall(r"data-search-item", home_html))
archive_items = len(re.findall(r"data-search-item", archive_html))
check(
    home_items == archive_items == actual_count,
    f"Article counts match (actual={actual_count}, home={home_items}, archives={archive_items})",
)
check(
    str(actual_count) in home_html and str(actual_count) in archive_html,
    f"Displayed total count ({actual_count}) synced in home & archives",
)

# 5. CSS & JS syntax
css_txt = open("assets/site.css", "r", encoding="utf-8").read()
check(
    css_txt.count("{") == css_txt.count("}"),
    f"assets/site.css braces balanced ({css_txt.count('{')}/{css_txt.count('}')})",
)
if shutil.which("node"):
    res = subprocess.run(["node", "--check", "assets/site.js"], capture_output=True, text=True)
    check(res.returncode == 0, f"assets/site.js syntax valid ({res.stderr.strip() or 'ok'})")
else:
    print("  [SKIP] node not installed; skipped JS syntax check")

# 6. .assetsignore excludes internal docs/scripts
ignore_lines = {line.strip() for line in open(".assetsignore", "r", encoding="utf-8")}
expected_ignores = {".nojekyll", "PUBLISH_CHECKLIST.md", "scripts"}
missing_ignores = sorted(expected_ignores - ignore_lines)
check(not missing_ignores, f".assetsignore excludes internal files (missing: {missing_ignores})")

print("-" * 36)
if errors:
    print(f"FAILED: {len(errors)} check(s) did not pass.")
    sys.exit(1)
print("ALL CHECKS PASSED. Ready to publish.")
