#!/usr/bin/env python3
"""Regression checks for the gallery's page-level accessibility and payload."""
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parent.parent
template = (ROOT / "scripts/gallery_template.html").read_text(encoding="utf-8")
page = (ROOT / "docs/index.html").read_text(encoding="utf-8")
detail = (ROOT / "docs/p/faststair.html").read_text(encoding="utf-8")
monthly = (ROOT / "scripts/monthly.py").read_text(encoding="utf-8")
failures = []


def check(ok, message):
    if not ok:
        failures.append(message)


def rgb(value):
    value = value.lstrip("#")
    return tuple(int(value[i:i + 2], 16) / 255 for i in (0, 2, 4))


def luminance(value):
    channels = [c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4 for c in rgb(value)]
    return 0.2126 * channels[0] + 0.7152 * channels[1] + 0.0722 * channels[2]


def contrast(foreground, background):
    high, low = sorted((luminance(foreground), luminance(background)), reverse=True)
    return (high + 0.05) / (low + 0.05)


def mix(foreground, background, amount):
    return "#" + "".join("%02x" % round((f * amount + b * (1 - amount)) * 255)
                         for f, b in zip(rgb(foreground), rgb(background)))


# No blocking third-party font and no hidden 156 KB image fetched by every visitor.
check("fonts.googleapis.com" not in template, "gallery_template still imports Google Fonts")
check("fonts.gstatic.com" not in template, "gallery_template still preconnects to Google Fonts")
check("fonts.googleapis.com" not in monthly, "monthly.py still imports Google Fonts")
check('<div hidden><img src="og.png"' not in template, "hidden og.png image still present")
check('<link rel="icon" href="favicon.svg" type="image/svg+xml">' in template, "main favicon link missing")
check((ROOT / "docs" / "favicon.svg").is_file(), "docs/favicon.svg missing")
check('<link rel="icon" href="../favicon.svg"' in detail, "entry detail pages should get a favicon")

# Shared metadata and control labels must cover every UI language.
for lang in ("en", "cn", "ja", "ko"):
    check("    %s: {" % lang in template, "missing META/CHROME_LABELS language %s" % lang)
for text in ["Awesome LimX 图库", "Awesome LimX ギャラリー", "Awesome LimX 갤러리",
             "语言", "机器人", "分类", "类型", "视频", "言語", "カテゴリ", "動画"]:
    check(text in template, "missing localized label: %s" % text)
for hook in ["meta[property=\\\"og:title\\\"]", "meta[property=\\\"og:description\\\"]",
             "meta[name=\\\"description\\\"]", "meta[name=\\\"twitter:title\\\"]"]:
    check(hook in template, "metadata update hook missing: %s" % hook)

# Fixes for the clear debounce race and focus loss must remain in the source.
check(re.search(r'else if \(t\.id === "clear".*?clearTimeout\(timer\);', template, re.S) is not None,
      "clear handler must clear pending search timer")
check('focusChoice("data-robot", st.robot)' in template, "robot filter must restore focus")
check('focusChoice("data-lang", st.lang)' in template, "language switch must restore focus")

# WCAG AA contrast for normal/meaningful small text (light and dark).
palette = {
    "--bg": "#f5f7fa", "--surface": "#ffffff", "--faint": "#626b77", "--red": "#cc2b24",
    "--TRON1": "#285fcc", "--TRON2": "#0a6f63", "--Oli": "#6248d3", "--Luna": "#b0286c",
}
for token in ("--faint", "--red"):
    check(contrast(palette[token], palette["--bg"]) >= 4.5, "%s contrast on bg is low" % token)
for token in ("--TRON1", "--TRON2", "--Oli", "--Luna"):
    tint = mix(palette[token], "#ffffff", 0.11)
    check(contrast(palette[token], tint) >= 4.5, "%s text contrast on its tinted card is low" % token)
check(contrast("#7d8794", "#14181d") >= 4.5, "dark faint text contrast is low")
check(contrast("#f05a50", "#14181d") >= 4.5, "dark red accent contrast is low")
for value in ("--faint: #626b77", "--faint: #7d8794", "--red: #cc2b24", "--red: #f05a50"):
    check(value in template, "palette token not found: %s" % value)

if failures:
    print("FAIL site checks:")
    for failure in failures:
        print("  -", failure)
    sys.exit(1)
print("site checks passed")
