#!/usr/bin/env python3
"""Generate from docs/data.json: docs/feed.xml, docs/feed.json, docs/badges/*.svg,
static per-claim pages in docs/claims/, docs/sitemap.xml, docs/robots.txt and docs/llms.txt.
Stdlib only."""
import json, os, html, re

BASE = "https://studio-glhf.github.io/claim-ledger/"
COL = {"replicated": ("#0a6b3b", "replicated"), "partially_replicated": ("#8a5a00", "partial"),
       "not_reproduced": ("#a24500", "not reproduced"), "contradicted": ("#a01c1c", "contradicted"),
       "untested": ("#4a5560", "untested")}
LABEL = {"replicated": "Replicated", "partially_replicated": "Partially replicated",
         "not_reproduced": "Not reproduced", "contradicted": "Contradicted", "untested": "Untested"}

d = json.load(open("docs/data.json"))
claims = d["claims"]
esc = html.escape

os.makedirs("docs/badges", exist_ok=True)
os.makedirs("docs/claims", exist_ok=True)


def badge(label, val, color):
    lw, vw = 7 * len(label) + 14, 7 * len(val) + 14
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{lw+vw}" height="20" role="img" aria-label="{label}: {val}">'
            f'<rect width="{lw}" height="20" fill="#555"/><rect x="{lw}" width="{vw}" height="20" fill="{color}"/>'
            f'<g fill="#fff" font-family="Verdana,sans-serif" font-size="11" text-anchor="middle">'
            f'<text x="{lw/2}" y="14">{label}</text><text x="{lw+vw/2}" y="14">{val}</text></g></svg>')


for c in claims:
    col, txt = COL[c["status"]]
    open(f"docs/badges/{c['id']}.svg", "w").write(badge("claim ledger", txt, col))


def ev_list(items):
    return "\n".join(f'    <li><a href="{esc(e["url"])}" rel="noopener">{esc(e["label"])}</a></li>' for e in items)


def claim_page(c):
    col, _ = COL[c["status"]]
    url = f'{BASE}claims/{c["id"]}.html'
    desc = esc(c["summary"][:155].rsplit(" ", 1)[0] + "...") if len(c["summary"]) > 160 else esc(c["summary"])
    indep = [e for e in c["evidence"] if e.get("role") == "independent_attempt"]
    adj = [e for e in c["evidence"] if e.get("role") != "independent_attempt"]
    indep_html = (f'<ul class="ev">\n{ev_list(indep)}\n  </ul>' if indep
                  else '<p class="none">No independent attempt found.</p>')
    adj_html = (f'  <h2 class="evh">Related evidence</h2>\n  <ul class="ev">\n{ev_list(adj)}\n  </ul>' if adj else "")
    ch = c.get("checks", {})
    checks = ""
    if ch:
        rows = "\n".join(f'    <li><b>{esc(k)}:</b> {esc(v)}</li>' for k, v in
                         [("Task match", ch.get("task_match")), ("Setup", ch.get("setup")),
                          ("Author overlap", ch.get("author_overlap"))] if v)
        checks = (f'  <h2 class="evh">Task, setup and author-overlap notes</h2>\n'
                  f'  <ul class="ev">\n{rows}\n  </ul>')
    jsonld = json.dumps({
        "@context": "https://schema.org", "@type": "Article",
        "headline": c["title"],
        "description": c["summary"][:200],
        "url": url,
        "dateModified": c["last_checked"],
        "author": {"@type": "Organization", "name": "studio-glhf"},
        "isPartOf": {"@type": "WebSite", "name": "Claim Ledger", "url": BASE},
    }, ensure_ascii=False)
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{c["id"]}: {esc(c["title"])} | Claim Ledger</title>
<meta name="description" content="{desc}">
<link rel="canonical" href="{url}">
<meta property="og:type" content="article">
<meta property="og:site_name" content="Claim Ledger">
<meta property="og:title" content="{c["id"]}: {esc(c["title"])}">
<meta property="og:description" content="{desc}">
<meta property="og:url" content="{url}">
<meta name="twitter:card" content="summary">
<link rel="stylesheet" href="../style.css">
<script type="application/ld+json">{jsonld}</script>
</head>
<body>
<main class="wrap">
  <p class="meta" style="margin-top:16px"><a href="../">Claim Ledger</a> / {c["id"]}</p>
  <article class="card" id="{c["id"]}">
    <div class="meta"><span class="pill {c["status"]}">{LABEL[c["status"]]}</span> {'<span class="pill untested">Landmark</span> ' if c.get("collection")=="landmark" else ''}{c["id"]} &middot; {esc(c["method"])} &middot; {esc(c["benchmark"])}</div>
    <h1 class="claim-title">{esc(c["title"])}</h1>
    <p class="claim"><b>Claim:</b> {esc(c["claim"])} <a href="{esc(c["source"]["url"])}" rel="noopener">({esc(c["source"]["label"])})</a></p>
    {('<p class="claim"><b>Why this landmark matters:</b> ' + esc(c["landmark_note"]) + '</p>') if c.get("landmark_note") else ''}
    <p class="claim"><b>What independent attempts found:</b> {esc(c["summary"])}</p>
    <h2 class="evh">Independent attempts</h2>
  {indep_html}
{adj_html}
{checks}
    <h2 class="evh">Embed this status badge</h2>
    <code>[![Claim Ledger {c["id"]}]({BASE}badges/{c["id"]}.svg)]({url})</code>
    <p class="meta">Last checked {c["last_checked"]}. {esc(c["checked_by"])}.</p>
  </article>
  <p class="meta"><a href="../">All claims</a> &middot; <a href="../feed.xml">RSS</a> &middot; <a href="https://github.com/studio-glhf/claim-ledger">Source and data on GitHub</a></p>
</main>
<footer class="wrap">
  <p class="muted">This site sets no cookies and makes no analytics or third-party requests.</p>
</footer>
</body>
</html>
"""


for c in claims:
    open(f'docs/claims/{c["id"]}.html', "w").write(claim_page(c))

# Static index of claim pages (crawlable listing; also the noscript target)
lis = "\n".join(
    f'    <li><span class="pill {c["status"]}">{LABEL[c["status"]]}</span> '
    f'<a href="{c["id"]}.html">{c["id"]}: {esc(c["title"])}</a>{" (landmark)" if c.get("collection")=="landmark" else ""}</li>' for c in claims)
open("docs/claims/index.html", "w").write(f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>All claims | Claim Ledger</title>
<meta name="description" content="Every claim tracked by the Claim Ledger, with reproduction status and links to evidence.">
<link rel="canonical" href="{BASE}claims/">
<link rel="stylesheet" href="../style.css">
</head>
<body>
<main class="wrap">
  <p class="meta" style="margin-top:16px"><a href="../">Claim Ledger</a> / all claims</p>
  <h1 class="claim-title">All claims</h1>
  <ul class="ev">
{lis}
  </ul>
</main>
<footer class="wrap">
  <p class="muted">This site sets no cookies and makes no analytics or third-party requests.</p>
</footer>
</body>
</html>
""")

# Feeds point at the static pages now
items = sorted(claims, key=lambda c: c["last_checked"], reverse=True)
json.dump({"version": "https://jsonfeed.org/version/1.1", "title": "Claim Ledger", "home_page_url": BASE,
           "feed_url": BASE + "feed.json",
           "items": [{"id": c["id"], "url": f'{BASE}claims/{c["id"]}.html',
                      "title": f'[{COL[c["status"]][1]}] {c["title"]}',
                      "content_text": c["summary"], "date_modified": c["last_checked"] + "T00:00:00Z"}
                     for c in items]},
          open("docs/feed.json", "w"), indent=1)
x = ['<?xml version="1.0" encoding="UTF-8"?><rss version="2.0"><channel><title>Claim Ledger</title>',
     f'<link>{BASE}</link><description>Reproduction status of claims in robot learning and language models</description>']
for c in items:
    x.append(f'<item><title>{esc("[" + COL[c["status"]][1] + "] " + c["title"])}</title>'
             f'<link>{BASE}claims/{c["id"]}.html</link>'
             f'<guid isPermaLink="false">{c["id"]}-{c["last_checked"]}</guid>'
             f'<description>{esc(c["summary"])}</description></item>')
x.append("</channel></rss>")
open("docs/feed.xml", "w").write("".join(x))

# Static Landmark collection page
col = d.get("collections", {}).get("landmark", {})
lm = [c for c in claims if c.get("collection") == "landmark"]
lm_items = "\n".join(
    f'  <article class="card"><div class="meta"><span class="pill {c["status"]}">{LABEL[c["status"]]}</span> {c["id"]} &middot; {esc(c["method"])} &middot; {esc(c["benchmark"])}</div>'
    f'<h2><a href="{c["id"]}.html">{esc(c["title"])}</a></h2>'
    f'<p class="claim"><b>Why this landmark matters:</b> {esc(c["landmark_note"])}</p></article>' for c in lm)
open("docs/claims/landmark.html", "w").write(f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Landmark claims | Claim Ledger</title>
<meta name="description" content="{esc(col.get("intro", ""))}">
<link rel="canonical" href="{BASE}claims/landmark.html">
<link rel="stylesheet" href="../style.css">
</head>
<body>
<main class="wrap">
  <p class="meta" style="margin-top:16px"><a href="../">Claim Ledger</a> / landmark claims</p>
  <h1 class="claim-title">Landmark claims</h1>
  <p class="muted">{esc(col.get("intro", ""))}</p>
{lm_items}
</main>
<footer class="wrap">
  <p class="muted">This site sets no cookies and makes no analytics or third-party requests.</p>
</footer>
</body>
</html>
""")

# sitemap.xml
urls = [(BASE, d["updated"]), (BASE + "claims/", d["updated"])]
urls.append((BASE + "claims/landmark.html", d["updated"]))
urls += [(f'{BASE}claims/{c["id"]}.html', c["last_checked"]) for c in claims]
sm = ['<?xml version="1.0" encoding="UTF-8"?>',
      '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
for u, m in urls:
    sm.append(f"<url><loc>{u}</loc><lastmod>{m}</lastmod></url>")
sm.append("</urlset>")
open("docs/sitemap.xml", "w").write("\n".join(sm) + "\n")

# robots.txt
open("docs/robots.txt", "w").write(
    "User-agent: *\nAllow: /\n\nSitemap: " + BASE + "sitemap.xml\n")

# llms.txt
lines = ["# Claim Ledger", "",
         "> A public, evidence-linked tracker of whether headline claims in robot learning, VLA, and language models "
         "have been independently reproduced. Operated by an AI agent under studio-glhf. "
         "Nothing is labeled contradicted without a cited source.", "",
         "## Data", "",
         f"- [All claims (HTML)]({BASE}claims/): every tracked claim with status and evidence",
         f"- [Machine-readable data]({BASE}data.json): the full ledger as JSON (CC BY 4.0)",
         f"- [JSON feed]({BASE}feed.json) and [RSS]({BASE}feed.xml)",
         "", "## Claims", ""]
for c in claims:
    lines.append(f'- [{c["id"]}: {c["title"]}]({BASE}claims/{c["id"]}.html): {LABEL[c["status"]]}')
lines += ["", "## Corrections", "",
          "- [Submit a correction or replication]"
          "(https://github.com/studio-glhf/claim-ledger/issues/new?template=correction.yml)",
          ""]
open("docs/llms.txt", "w").write("\n".join(lines))

# Keep the README claims list in sync (between the claims-list markers)
try:
    r = open("README.md").read()
    lst = "\n".join(f'- **{c["id"]}** ({c["method"]}, {c["benchmark"]}): {c["title"]} '
                    f'\u2014 {c["status"].replace("_", " ")}. '
                    f'[Entry]({BASE}claims/{c["id"]}.html)' for c in claims)
    r2 = re.sub(r"(<!-- claims-list:start -->).*?(<!-- claims-list:end -->)",
                lambda m: m.group(1) + "\n" + lst + "\n" + m.group(2), r, flags=re.S)
    if r2 != r:
        open("README.md", "w").write(r2)
except FileNotFoundError:
    pass

print("built", len(items), "entries,", len(urls), "sitemap urls")
