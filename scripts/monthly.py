"""Project of the month: one project a month, written up in depth.

Each pick is a folder under monthly/, named after its month:

    monthly/2026-12/pick.json   {"id": "faststair", "reviewed_by_author": true}
    monthly/2026-12/en.md       the write-up in English (required)
    monthly/2026-12/cn.md       ... and in Chinese, Japanese, Korean (optional)

"id" is the entry's anchor in the README, without "p-". Each .md file starts
with "# <headline>", then one paragraph that sums the project up (it goes on
the gallery card), then the story under "## " headings. Copy monthly/_template/
to start a new month. Folders whose name starts with "_" are skipped.

build_gallery.py calls this module: the newest pick goes on top of the gallery,
every pick gets docs/monthly/<month>.html, and docs/monthly/index.html lists
them all. Write in our own words and link to the sources; images and videos
follow the same rule as the cards (link out, no copies without permission).
"""
import html
import json
import os
import re

LANGS = ["en", "cn", "ja", "ko"]
MONTH = re.compile(r"^\d{4}-(0[1-9]|1[0-2])$")
MONTH_NAMES = ["January", "February", "March", "April", "May", "June", "July",
               "August", "September", "October", "November", "December"]

L = {
    "en": {"kicker": "Project of the month", "read": "Read the story", "past": "Past picks",
           "archive": "Project of the month",
           "archiveLead": "Each month we pick one project built on a LimX robot and write it up in depth: the problem, what the team did, what came out of it and how to try it yourself.",
           "reviewed": "The project's authors reviewed this article before it was published.",
           "links": "Links", "back": "Gallery", "none": "No single robot", "watch": "Watch the video"},
    "cn": {"kicker": "本月精选", "read": "阅读全文", "past": "往期精选",
           "archive": "每月精选",
           "archiveLead": "每个月我们挑选一个基于 LimX 机器人的项目做深度介绍：它要解决什么问题、团队做了什么、效果如何，以及怎样自己动手复现。",
           "reviewed": "本文发布前已请项目作者审阅。",
           "links": "相关链接", "back": "图库", "none": "不针对具体机型", "watch": "观看视频"},
    "ja": {"kicker": "今月のプロジェクト", "read": "記事を読む", "past": "過去のピック",
           "archive": "今月のプロジェクト",
           "archiveLead": "毎月、LimX のロボットを使ったプロジェクトを一つ選んで詳しく紹介します。解こうとした課題、チームの取り組み、得られた結果、そして自分で試す方法まで。",
           "reviewed": "この記事は公開前にプロジェクトの作者に確認していただきました。",
           "links": "リンク", "back": "ギャラリー", "none": "特定の機種なし", "watch": "動画を見る"},
    "ko": {"kicker": "이달의 프로젝트", "read": "기사 읽기", "past": "지난 선정작",
           "archive": "이달의 프로젝트",
           "archiveLead": "매달 LimX 로봇으로 만든 프로젝트 하나를 골라 깊이 있게 소개합니다. 풀려던 문제, 팀이 한 일, 결과, 그리고 직접 따라 해 보는 방법까지.",
           "reviewed": "이 글은 게시 전에 프로젝트 저자의 검토를 받았습니다.",
           "links": "링크", "back": "갤러리", "none": "특정 기종 없음", "watch": "영상 보기"},
}


def month_label(month, lang):
    y, m = month.split("-")
    if lang == "en":
        return "%s %s" % (MONTH_NAMES[int(m) - 1], y)
    return {"cn": "%s 年 %d 月", "ja": "%s年%d月", "ko": "%s년 %d월"}[lang] % (y, int(m))


def parse_md(text, inline):
    """# headline, a summary paragraph, then blocks. Returns (headline, summary_html, body_html)."""
    lines = text.replace("\r\n", "\n").strip().split("\n")
    if not lines or not lines[0].startswith("# "):
        raise ValueError('must start with "# <headline>"')
    headline = lines[0][2:].strip()
    blocks, cur = [], []
    for ln in lines[1:]:
        if not ln.strip():
            if cur:
                blocks.append(cur)
                cur = []
        elif ln.startswith("## "):
            if cur:
                blocks.append(cur)
            blocks.append([ln])
            cur = []
        else:
            cur.append(ln)
    if cur:
        blocks.append(cur)
    if not blocks or blocks[0][0].startswith(("## ", "- ", "> ")):
        raise ValueError("needs a summary paragraph right after the headline")
    summary = inline(" ".join(x.strip() for x in blocks[0]))
    out = []
    for b in blocks[1:]:
        first = b[0]
        if first.startswith("## "):
            out.append("<h2>%s</h2>" % inline(first[3:].strip()))
        elif all(x.lstrip().startswith("- ") for x in b):
            out.append("<ul>%s</ul>" % "".join("<li>%s</li>" % inline(x.lstrip()[2:]) for x in b))
        elif all(re.match(r"\s*\d+\.\s", x) for x in b):
            out.append("<ol>%s</ol>" % "".join("<li>%s</li>" % inline(re.sub(r"^\s*\d+\.\s", "", x)) for x in b))
        elif all(x.startswith(">") for x in b):
            out.append("<blockquote>%s</blockquote>" % inline(" ".join(x[1:].strip() for x in b)))
        else:
            out.append("<p>%s</p>" % inline(" ".join(x.strip() for x in b)))
    return headline, summary, "\n".join(out)


def load(root, ids, inline):
    """Read every monthly/<YYYY-MM>/ folder. Returns (picks newest first, problems)."""
    base = os.path.join(root, "monthly")
    picks, problems = [], []
    if not os.path.isdir(base):
        return picks, problems
    for name in sorted(os.listdir(base), reverse=True):
        folder = os.path.join(base, name)
        if name.startswith("_") or not os.path.isdir(folder):
            continue
        if not MONTH.match(name):
            problems.append("monthly/%s: folder name must be YYYY-MM" % name)
            continue
        try:
            meta = json.load(open(os.path.join(folder, "pick.json"), encoding="utf-8"))
        except (OSError, ValueError) as e:
            problems.append("monthly/%s/pick.json: %s" % (name, e))
            continue
        if meta.get("id") not in ids:
            problems.append("monthly/%s/pick.json: %r is not an entry in the README" % (name, meta.get("id")))
            continue
        t = {}
        for lang in LANGS:
            p = os.path.join(folder, lang + ".md")
            if not os.path.exists(p):
                continue
            try:
                h, s, body = parse_md(open(p, encoding="utf-8").read(), inline)
            except ValueError as e:
                problems.append("monthly/%s/%s.md: %s" % (name, lang, e))
                continue
            t[lang] = {"headline": h, "summary": s, "body": body}
        if "en" not in t:
            problems.append("monthly/%s: en.md is missing or invalid" % name)
            continue
        picks.append({"month": name, "id": meta["id"], "reviewed": bool(meta.get("reviewed_by_author")), "t": t})
    return picks, problems


def for_gallery(picks, root=None):
    """What the gallery page needs: the newest pick, without the article bodies.

    With no pick yet, monthly/upcoming.json ({"month": "YYYY-MM"}) puts a
    "coming soon" card on the gallery for that month instead.
    """
    if not picks:
        try:
            month = json.load(open(os.path.join(root, "monthly", "upcoming.json"), encoding="utf-8"))["month"]
        except (OSError, ValueError, KeyError, TypeError):
            return None
        if not MONTH.match(str(month)):
            return None
        return {"soon": True, "month": month, "label": {lang: month_label(month, lang) for lang in LANGS}}
    p = picks[0]
    return {"month": p["month"], "id": p["id"],
            "label": {lang: month_label(p["month"], lang) for lang in LANGS},
            "t": {lang: {"headline": x["headline"], "summary": x["summary"]} for lang, x in p["t"].items()}}


CSS = """*{box-sizing:border-box}
:root{--bg:#fff;--surface:#f5f7fa;--ink:#14181d;--muted:#59616c;--faint:#626b77;--line:#e6e9ee;--accent:#2f6feb;--red:#cc2b24;
--TRON1:#285fcc;--TRON2:#0a6f63;--Oli:#6248d3;--Luna:#b0286c;--none:#59616c}
@media(prefers-color-scheme:dark){:root{--bg:#0b0d10;--surface:#14181d;--ink:#e6e9ee;--muted:#a3abb6;--faint:#7d8794;--line:#262c34;--accent:#6a9bff;--red:#f05a50;
--TRON1:#6a9bff;--TRON2:#3cc3b0;--Oli:#a28fff;--Luna:#f06aa8;--none:#8a93a0}}
body{margin:0;background:var(--bg);color:var(--ink);font:400 16.5px/1.75 system-ui,-apple-system,"Segoe UI","PingFang SC","Hiragino Sans","Apple SD Gothic Neo","Microsoft YaHei",sans-serif}
.wrap{max-width:740px;margin:0 auto;padding:0 20px}
nav{display:flex;align-items:center;gap:14px;padding:18px 0;border-bottom:1px solid var(--line);font-size:14px}
nav a{color:var(--muted);text-decoration:none}nav a:hover{color:var(--accent)}
nav .sp{flex:1}
.langs{display:flex;border:1px solid var(--line);border-radius:8px;overflow:hidden}
.langs button{border:0;background:none;padding:4px 10px;font:inherit;font-size:13px;cursor:pointer;color:var(--muted)}
.langs button[aria-pressed=true]{background:var(--ink);color:var(--bg)}
.kicker{display:inline-flex;align-items:center;gap:8px;font-size:13px;font-weight:600;letter-spacing:.06em;text-transform:uppercase;color:var(--red);margin:44px 0 10px}
.kicker::before{content:"";width:18px;height:3px;background:var(--red)}
h1{font-size:clamp(28px,4.6vw,40px);line-height:1.18;margin:0 0 14px;font-weight:600;letter-spacing:-.01em;text-wrap:balance}
.proj{font-size:15px;color:var(--muted);margin:0 0 26px;display:flex;flex-wrap:wrap;gap:4px 14px;align-items:center}
.proj b{color:var(--ink);font-weight:600}
.proj a{color:inherit;text-decoration:none}.proj a:hover{text-decoration:underline}
.tag{display:inline-flex;align-items:center;gap:6px;font-weight:500;color:var(--ink)}
.tag::before{content:"";width:8px;height:8px;border-radius:50%;background:var(--rc)}
.summary{font-size:19px;line-height:1.65;margin:0 0 30px;color:var(--ink)}
.cover{display:block;position:relative;aspect-ratio:16/9;border-radius:12px;overflow:hidden;margin:0 0 36px;color:var(--rc);background:color-mix(in srgb,var(--rc) 11%,var(--surface))}
.cover svg{position:absolute;inset:0;width:100%;height:100%}
.cover .cap{position:absolute;right:12px;bottom:10px;font-size:12px}
.cover .play{position:absolute;left:50%;top:50%;width:64px;height:64px;margin:-32px 0 0 -32px;border-radius:50%;background:rgba(10,12,16,.72)}
.cover .play::after{content:"";position:absolute;left:25px;top:20px;border-left:20px solid #fff;border-top:12px solid transparent;border-bottom:12px solid transparent}
.body h2{font-size:21px;line-height:1.35;margin:40px 0 12px;font-weight:600}
.body p,.body ul,.body ol{margin:0 0 18px}
.body li{margin:0 0 6px}
.body a{color:var(--accent)}
.body code{font-size:14px;background:var(--surface);padding:1px 5px;border-radius:4px}
.body blockquote{margin:28px 0;padding:4px 0 4px 20px;border-left:3px solid var(--red);font-size:18px;color:var(--ink)}
.reviewed{font-size:14px;color:var(--muted);border-top:1px solid var(--line);padding-top:16px;margin:36px 0 0}
.links{list-style:none;padding:0;margin:14px 0 48px;display:flex;flex-wrap:wrap;gap:10px}
.links a{display:inline-block;padding:8px 16px;border:1px solid var(--line);border-radius:8px;color:var(--accent);text-decoration:none;font-size:14px}
.links a:hover{border-color:var(--accent)}
h3{font-size:14px;font-weight:600;color:var(--muted);margin:36px 0 0;text-transform:uppercase;letter-spacing:.06em}
.list{list-style:none;padding:0;margin:8px 0 56px}
.list li{border-bottom:1px solid var(--line)}
.list a{display:grid;grid-template-columns:150px 1fr;gap:4px 24px;padding:22px 0;text-decoration:none;color:inherit}
.list .m{color:var(--red);font-weight:600;font-size:14px;padding-top:3px}
.list .n{font-size:13.5px;color:var(--muted);margin-bottom:2px}
.list .h{font-size:19px;font-weight:600;line-height:1.35}
.list a:hover .h{color:var(--accent)}
.lead{font-size:17px;color:var(--muted);margin:0 0 12px}
[data-lang][hidden]{display:none}
footer{padding:24px 0 48px;border-top:1px solid var(--line);color:var(--muted);font-size:13px;line-height:1.6}
footer a{color:var(--muted)}
@media(max-width:600px){.list a{grid-template-columns:1fr}.summary{font-size:17.5px}}"""

MAIL = '<a href="mailto:opensource@limxdynamics.com">opensource@limxdynamics.com</a>'
FOOT = {
    "en": ("Part of <a href=\"../\">Awesome LimX</a>, a compilation of public information about work built on LimX robots. "
           "Articles are written by LimX from the project's own public material, each claim linked to its source; the project and "
           "its media belong to its authors and stay under their own licenses. A pick is not a certification by LimX Dynamics, nor a "
           "statement about any business relationship. To correct something, email %s. Visits are counted with Cloudflare Web "
           "Analytics, which uses no cookies." % MAIL),
    "cn": ("本页属于 <a href=\"../\">Awesome LimX</a>，汇编基于 LimX 机器人的公开信息。文章由逐际动力根据项目公开资料撰写，每个说法均附来源链接；"
           "项目及其素材归作者所有，并适用其各自的许可证。入选不代表逐际动力的认证，也不构成对任何商业合作关系的表述。如需更正，请联系 %s。"
           "本站用 Cloudflare Web Analytics 统计访问量，不使用 cookie。" % MAIL),
    "ja": ("このページは <a href=\"../\">Awesome LimX</a> の一部で、LimX のロボットを使った取り組みの公開情報をまとめています。記事はプロジェクトの公開資料をもとに "
           "LimX が執筆し、各記述に出典リンクを付けています。プロジェクトと素材の権利は作者に帰属し、各自のライセンスが適用されます。選出は LimX Dynamics による認定や"
           "商業上の関係の表明ではありません。訂正は %s まで。アクセス数は Cookie を使わない Cloudflare Web Analytics で集計しています。" % MAIL),
    "ko": ("이 페이지는 <a href=\"../\">Awesome LimX</a>의 일부로, LimX 로봇으로 만든 작업의 공개 정보를 정리합니다. 기사는 프로젝트의 공개 자료를 바탕으로 "
           "LimX가 작성하며 각 내용에 출처 링크를 답니다. 프로젝트와 자료의 권리는 저자에게 있고 각자의 라이선스가 적용됩니다. 선정은 LimX Dynamics의 인증이나 "
           "상업적 관계에 대한 표명이 아닙니다. 정정은 %s로 연락해 주세요. 방문 수는 쿠키를 사용하지 않는 Cloudflare Web Analytics로 집계합니다." % MAIL),
}


def _each(langs, fn):
    """The same slot in every edition; the language script shows one."""
    return "".join('<span data-lang="%s" hidden>%s</span>' % (l, fn(l)) for l in langs)


def _footer(langs):
    return '<footer class="wrap">%s</footer>\n' % _each(langs, lambda l: FOOT[l])


# Shows the edition the reader picked in the gallery (same site, same storage key), else the browser language.
LANG_JS = """<script>(function(){var b=document.querySelectorAll('.langs button'),a=[].map.call(b,function(x){return x.dataset.l});
function set(l){if(a.indexOf(l)<0)l='en';[].forEach.call(document.querySelectorAll('[data-lang]'),function(e){e.hidden=e.dataset.lang!==l});
[].forEach.call(b,function(x){x.setAttribute('aria-pressed',x.dataset.l===l)});document.documentElement.lang={en:'en',cn:'zh-CN',ja:'ja',ko:'ko'}[l];
var g=document.querySelector('.langs');if(g)g.setAttribute('aria-label',{en:'Language',cn:'语言',ja:'言語',ko:'언어'}[l])}
var s=null;try{s=localStorage.getItem('awesome-limx-lang')}catch(e){}var n=(navigator.language||'en').toLowerCase();
set(s||(n.indexOf('zh')===0?'cn':n.indexOf('ja')===0?'ja':n.indexOf('ko')===0?'ko':'en'));
[].forEach.call(b,function(x){x.onclick=function(){set(x.dataset.l);try{localStorage.setItem('awesome-limx-lang',x.dataset.l)}catch(e){}}})})();</script>"""
BEACON = """<!-- Cloudflare Web Analytics --><script type='module' src='https://static.cloudflareinsights.com/beacon.min.js' data-cf-beacon='{"token": "42d715de58ec44e484537ea575ae1fb6"}'></script><!-- End Cloudflare Web Analytics -->"""
NAMES = {"en": "EN", "cn": "中文", "ja": "日本語", "ko": "한국어"}


def _head(title, desc, url, site, image=None):
    return """<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<link rel="icon" href="../favicon.svg" type="image/svg+xml">
<title>%s</title>
<meta name="description" content="%s">
<link rel="canonical" href="%s">
<meta property="og:type" content="article">
<meta property="og:site_name" content="Awesome LimX">
<meta property="og:title" content="%s">
<meta property="og:description" content="%s">
<meta property="og:url" content="%s">
<meta property="og:image" content="%s/og.png">
<meta name="twitter:card" content="summary_large_image">
<style>%s</style>
</head>
<body>
""" % (html.escape(title), html.escape(desc), url, html.escape(title), html.escape(desc), url, site, CSS)


def _nav(langs, past=False):
    btns = "".join('<button type="button" data-l="%s">%s</button>' % (l, NAMES[l]) for l in langs)
    extra = ' <a href="./">%s</a>' % _each(langs, lambda l: L[l]["past"]) if past else ""
    return ('<nav class="wrap"><a href="../">← %s</a>%s<span class="sp"></span>'
            '<div class="langs" role="group" aria-label="Language">%s</div></nav>') % (_each(langs, lambda l: L[l]["back"]), extra, btns)


def _plain(s):
    return re.sub(r"\s+", " ", re.sub(r"<[^>]+>", "", html.unescape(s))).strip()


def article_html(pick, item, site, illus_js, sec6):
    """docs/monthly/<month>.html. The cover is the card illustration, drawn in the page."""
    langs = [l for l in LANGS if l in pick["t"]]
    en = pick["t"]["en"]
    url = "%s/monthly/%s.html" % (site, pick["month"])
    name = item["t"]["en"]["name"]
    title = "%s: %s · Awesome LimX" % (name, en["headline"])
    parts = [_head(title, _plain(en["summary"])[:200], url, site),
             _nav(langs, past=True)]
    rc = "var(--%s)" % item["robots"][0] if item["robots"] else "var(--none)"
    video = item.get("video")
    for lang in langs:
        x, lab, it = pick["t"][lang], L[lang], item["t"].get(lang, item["t"]["en"])
        tags = "".join('<span class="tag" style="--rc:var(--%s)">%s</span>' % (r, r) for r in item["robots"]) or \
            '<span class="tag" style="--rc:var(--none)">%s</span>' % lab["none"]
        cover_inner = '<span class="cap">%s</span>' % (lab["watch"] if video else {"en": "Illustration", "cn": "示意图", "ja": "イメージ図", "ko": "일러스트"}[lang])
        if video:
            cover = '<a class="cover" style="--rc:%s" href="%s" target="_blank" rel="noopener" data-cover>%s<span class="play"></span></a>' % (
                rc, html.escape(video["url"], True), cover_inner)
        else:
            cover = '<div class="cover" style="--rc:%s" data-cover>%s</div>' % (rc, cover_inner)
        links = "".join('<li><a href="%s" target="_blank" rel="noopener">%s</a></li>' % (html.escape(u, True), html.escape(lb))
                        for lb, u in zip(it["links"], item["urls"]))
        parts.append("""<main class="wrap" data-lang="%s" hidden>
<p class="kicker">%s · %s</p>
<h1>%s</h1>
<p class="proj"><b>%s</b>%s<span>%s</span><span>%s</span></p>
<p class="summary">%s</p>
%s
<div class="body">
%s
</div>
%s
<h3>%s</h3>
<ul class="links">%s</ul>
</main>
""" % (lang, lab["kicker"], month_label(pick["month"], lang), html.escape(x["headline"]), html.escape(it["name"]), tags,
            item["year"] or "", it["author"], x["summary"], cover, x["body"],
            ('<p class="reviewed">%s</p>' % lab["reviewed"]) if pick["reviewed"] else "", lab["links"], links))
    item_js = json.dumps({k: item[k] for k in ("id", "robots", "sim", "section", "t", "type", "year")}, ensure_ascii=False).replace("</", "<\\/")
    parts.append(_footer(langs))
    parts.append("<script>%s</script>\n" % illus_js.replace("</", "<\\/"))
    parts.append("<script>(function(){var it=%s,D={robots:%s,items:%s};var svg=window.illustrate(it,D);"
                 "[].forEach.call(document.querySelectorAll('[data-cover]'),function(c){c.insertAdjacentHTML('afterbegin',svg)})})();</script>\n"
                 % (item_js, json.dumps(["TRON1", "TRON2", "Oli", "Luna"]), json.dumps(sec6, ensure_ascii=False).replace("</", "<\\/")))
    parts.append(LANG_JS + "\n" + BEACON + "\n</body>\n</html>\n")
    return "".join(parts)


def archive_html(picks, items, site):
    url = "%s/monthly/" % site
    parts = [_head("Project of the month · Awesome LimX", L["en"]["archiveLead"], url, site), _nav(LANGS)]
    for lang in LANGS:
        lab = L[lang]
        rows = []
        for p in picks:
            x = p["t"].get(lang, p["t"]["en"])
            it = items[p["id"]]["t"].get(lang, items[p["id"]]["t"]["en"])
            rows.append('<li><a href="%s.html"><span class="m">%s</span><span><span class="n">%s · %s</span><br><span class="h">%s</span></span></a></li>'
                        % (p["month"], month_label(p["month"], lang), html.escape(it["name"]),
                           " · ".join(items[p["id"]]["robots"]) or lab["none"], html.escape(x["headline"])))
        parts.append('<main class="wrap" data-lang="%s" hidden><p class="kicker">Awesome LimX</p><h1>%s</h1><p class="lead">%s</p><ul class="list">%s</ul></main>\n'
                     % (lang, lab["archive"], lab["archiveLead"], "".join(rows)))
    parts.append(_footer(LANGS))
    parts.append(LANG_JS + "\n" + BEACON + "\n</body>\n</html>\n")
    return "".join(parts)


def write_pages(picks, data, docs, site, illus_js):
    """Write docs/monthly/. Returns the page URLs for the sitemap."""
    out = os.path.join(docs, "monthly")
    if not picks:
        if os.path.isdir(out):
            for fn in os.listdir(out):
                os.remove(os.path.join(out, fn))
            os.rmdir(out)
        return []
    os.makedirs(out, exist_ok=True)
    items = {it["id"]: it for it in data["items"]}
    # The industry illustrations are picked by sub-section, which needs the other industry entries.
    sec6 = [{"section": 6, "t": {"en": {"sub": x["t"]["en"]["sub"]}}} for x in data["items"] if x["section"] == 6]
    keep = {"index.html"}
    for p in picks:
        fn = p["month"] + ".html"
        keep.add(fn)
        with open(os.path.join(out, fn), "w", encoding="utf-8", newline="\n") as f:
            f.write(article_html(p, items[p["id"]], site, illus_js, sec6))
    with open(os.path.join(out, "index.html"), "w", encoding="utf-8", newline="\n") as f:
        f.write(archive_html(picks, items, site))
    for fn in os.listdir(out):
        if fn not in keep:
            os.remove(os.path.join(out, fn))
    return ["%s/monthly/" % site] + ["%s/monthly/%s.html" % (site, p["month"]) for p in picks]
