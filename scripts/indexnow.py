"""Tell IndexNow search engines (Bing, Yandex, Seznam, Naver ...) which gallery pages changed.

    python scripts/indexnow.py BASE HEAD    # pages under docs/ changed between two commits
    python scripts/indexnow.py --all        # every page in docs/sitemap.xml

The key file docs/<key>.txt proves we own the site; IndexNow only accepts URLs
under the folder that holds it, which is the whole gallery. Removed pages are
submitted too, so engines drop them sooner. Google does not use IndexNow: it
reads sitemap.xml instead.

Run by .github/workflows/indexnow.yml (pushes to main that touch docs/) and by
the nightly rebuild in robot-pages.yml (its own pushes trigger no workflow).
Prints what it would send and exits 0 with --dry-run, or when nothing changed.
"""
import glob
import json
import os
import re
import subprocess
import sys
import time
import urllib.error
import urllib.request

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DOCS = os.path.join(ROOT, "docs")
SITE = "https://limxdynamics.github.io/awesome-limx"
ENDPOINT = "https://api.indexnow.org/indexnow"


def key():
    found = [p for p in glob.glob(os.path.join(DOCS, "*.txt"))
             if re.fullmatch(r"[0-9a-f]{32}", os.path.basename(p)[:-4])]
    if len(found) != 1:
        sys.exit("expected exactly one IndexNow key file docs/<32 hex>.txt, found %d" % len(found))
    k = os.path.basename(found[0])[:-4]
    if open(found[0], encoding="utf-8").read().strip() != k:
        sys.exit("the key file must contain its own name")
    return k


def to_url(path):
    """docs/p/x.html -> SITE/p/x.html, docs/index.html -> SITE/. None for non-pages."""
    if not path.startswith("docs/") or not path.endswith(".html"):
        return None
    rel = path[len("docs/"):]
    if rel == "index.html":
        return SITE + "/"
    if rel.endswith("/index.html"):
        return SITE + "/" + rel[:-len("index.html")]
    return SITE + "/" + rel


def changed(base, head):
    out = subprocess.run(["git", "diff", "--name-only", "--no-renames", base, head, "--", "docs"],
                         cwd=ROOT, check=True, capture_output=True, text=True).stdout
    return sorted({u for u in map(to_url, out.split()) if u})


def from_sitemap():
    return re.findall(r"<loc>([^<]+)</loc>", open(os.path.join(DOCS, "sitemap.xml"), encoding="utf-8").read())


def submit(urls, k):
    host = SITE.split("/")[2]
    body = json.dumps({"host": host, "key": k, "keyLocation": "%s/%s.txt" % (SITE, k),
                       "urlList": urls}).encode()
    for attempt in range(3):
        req = urllib.request.Request(ENDPOINT, data=body, method="POST",
                                     headers={"Content-Type": "application/json; charset=utf-8"})
        try:
            with urllib.request.urlopen(req, timeout=30) as r:
                print("IndexNow: HTTP %d for %d URL(s)" % (r.status, len(urls)))
                return 0
        except urllib.error.HTTPError as e:
            # 422 = URLs do not match the key's host, 403 = key not found (often: Pages not deployed yet)
            print("IndexNow: HTTP %d %s" % (e.code, e.read()[:200].decode("utf-8", "replace")))
            if e.code not in (403, 429) and e.code < 500:
                return 1
        except urllib.error.URLError as e:
            print("IndexNow: %s" % e.reason)
        time.sleep(60 * (attempt + 1))
    return 1


def main(argv):
    dry = "--dry-run" in argv
    argv = [a for a in argv if a != "--dry-run"]
    if argv == ["--all"]:
        urls = from_sitemap()
    elif len(argv) == 2:
        if set(argv[0]) == {"0"}:          # first push of a branch: no base to compare with
            print("no base commit, nothing to compare")
            return 0
        urls = changed(argv[0], argv[1])
    else:
        sys.exit(__doc__)
    k = key()
    if not urls:
        print("no gallery pages changed")
        return 0
    print("\n".join(urls))
    if dry:
        return 0
    rc = 0
    for i in range(0, len(urls), 10000):     # IndexNow takes up to 10,000 URLs a request
        rc |= submit(urls[i:i + 10000], k)
    return rc


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
