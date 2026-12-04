"""Dev-only: download independent 2025-26 bill lists and save their text for a recall test."""
import io
import os
import re
import sys
import urllib.request
from urllib.parse import urljoin

from pypdf import PdfReader

OUT = sys.argv[1]
os.makedirs(OUT, exist_ok=True)
UA = {"User-Agent": "Mozilla/5.0 (mh-bill-watch recall test)"}

URLS = {
    "bbs_2025_archive": "https://www.bbs.ca.gov/pdf/legarchive_25.pdf",
    "bbs_2026_bills": "https://www.bbs.ca.gov/pdf/publications/bills_through_legislature_2026.pdf",
    "cbhpc_2025_06": "https://www.dhcs.ca.gov/services/MH/Documents/Legislation-Committee/Legislative-Positions-List-June-2025.pdf",
    "cbhpc_2026_04": "https://www.dhcs.ca.gov/ja/services/MH/Documents/Legislation-Committee/CBHPC-April-2026-Legislative-Positions-List.pdf",
    "cbhpc_2026_05": "https://www.dhcs.ca.gov/hi/file/cbhpc-may-2026-legislative-positions-list/",
    "cbhpc_2026_06": "https://www.dhcs.ca.gov/hm/file/cbhpc-june-2026-legislative-positions-list/",
    "cbhpc_2026_07": "https://www.dhcs.ca.gov/pa/file/cbhpc-july-2026-legislative-positions-list-pdf/",
    "cpa_digitaldemocracy": "https://calmatters.digitaldemocracy.org/organizations/-2772",
    "bop_meetings_index": "https://www.psychology.ca.gov/about_us/meetings/index.shtml",
    "bbs_meetings_index": "https://www.bbs.ca.gov/about_us/meetings.html",
}


def get(url):
    req = urllib.request.Request(url, headers=UA)
    with urllib.request.urlopen(req, timeout=90) as r:
        return r.read(), r.headers.get("Content-Type", "")


def to_text(data, ctype):
    if data[:4] == b"%PDF" or "pdf" in ctype:
        try:
            return "\n".join((p.extract_text() or "") for p in PdfReader(io.BytesIO(data)).pages)
        except Exception as e:  # noqa
            return f"PDF-ERROR {e}"
    return data.decode("utf-8", errors="replace")


def save(name, url):
    try:
        data, ctype = get(url)
        txt = to_text(data, ctype)
        open(os.path.join(OUT, name + ".txt"), "w").write(f"URL: {url}\n" + txt)
        print("ok", name, len(txt))
        return data.decode("utf-8", "replace") if "html" in ctype else ""
    except Exception as e:  # noqa
        print("FAIL", name, url, e)
        return ""


html = {}
for k, u in URLS.items():
    html[k] = save(k, u)

# Follow Board of Psychology and BBS meeting pages to every 2025/2026 agenda + legislative item.
for key, base in (("bop", URLS["bop_meetings_index"]), ("bbs", URLS["bbs_meetings_index"])):
    page = html.get(f"{key}_meetings_index", "")
    links = set(re.findall(r'href="([^"]+)"', page))
    for href in sorted(links):
        if not re.search(r"202[56]", href):
            continue
        u = urljoin(base, href)
        if key == "bop" and re.search(r"agenda|legis", u, re.I) and u.endswith(".pdf"):
            save("bop_" + re.sub(r"\W+", "_", u.split("/")[-1]), u)
        if key == "bbs" and (u.endswith(".pdf") and re.search(r"agenda|legis|item", u, re.I) or u.endswith(".html")):
            if u.endswith(".html"):
                sub = save("bbs_" + re.sub(r"\W+", "_", u.split("/")[-1]), u)
                for h2 in set(re.findall(r'href="([^"]+\.pdf)"', sub)):
                    u2 = urljoin(u, h2)
                    if re.search(r"pa_item|legislat|leg_update|item_?\d+", u2, re.I) and re.search(r"202[56]", u2):
                        save("bbs_" + re.sub(r"\W+", "_", u2.split("/")[-1]), u2)
            else:
                save("bbs_" + re.sub(r"\W+", "_", u.split("/")[-1]), u)
