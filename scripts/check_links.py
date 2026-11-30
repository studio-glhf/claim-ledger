#!/usr/bin/env python3
"""Check evidence links. Writes link_report.md (full report) and, only when links are
confirmed dead, dead_links.md (used by the workflow to file an issue). Never edits data.

Classification:
- dead: HTTP 404 or 410 on every attempt (3 tries, 3s apart)
- transient: 408/425/429/5xx, timeouts or connection errors persisting across all tries
- other: any other HTTP error (often bot filtering, e.g. 403)
Only confirmed dead links are filed as issues; transient and other errors are reported
in the workflow summary so a flaky week does not open a false issue.
"""
import json, os, time, urllib.request, urllib.error

ATTEMPTS = 3
DELAY = 3
DEAD = {404, 410}
TRANSIENT = {408, 425, 429, 500, 502, 503, 504}


def check(url):
    last = "no result"
    for attempt in range(ATTEMPTS):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": "claim-ledger-linkcheck"})
            urllib.request.urlopen(req, timeout=20)
            return "ok", None
        except urllib.error.HTTPError as ex:
            last = f"HTTP {ex.code}"
            if ex.code in DEAD:
                kind = "dead"
            elif ex.code in TRANSIENT:
                kind = "transient"
            else:
                kind = "other"
        except Exception as ex:
            last = f"{type(ex).__name__}: {ex}"
            kind = "transient"
        if attempt < ATTEMPTS - 1:
            time.sleep(DELAY)
    return kind, last


d = json.load(open("docs/data.json"))
dead, transient, other = [], [], []
for c in d["claims"]:
    for e in c["evidence"] + [c["source"]]:
        kind, detail = check(e["url"])
        line = f"- {c['id']}: {e['url']} ({detail})"
        if kind == "dead":
            dead.append(line)
        elif kind == "transient":
            transient.append(line)
        elif kind == "other":
            other.append(line)

parts = ["# Link check", ""]
parts.append("## Confirmed dead links")
parts.append("\n".join(dead) if dead else "None.")
parts.append("")
parts.append("## Transient errors (not filed)")
parts.append("\n".join(transient) if transient else "None.")
parts.append("")
parts.append("## Other errors (not filed)")
parts.append("\n".join(other) if other else "None.")
report = "\n".join(parts) + "\n"
open("link_report.md", "w").write(report)
if dead:
    open("dead_links.md", "w").write("# Confirmed dead evidence links\n\n" + "\n".join(dead) + "\n")
summary = os.environ.get("GITHUB_STEP_SUMMARY")
if summary:
    open(summary, "a").write(report)
print(report)
