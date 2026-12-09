"""Collect recent news articles for each tracked bill.

Runs on GitHub Actions every morning. Reads data.json, searches Google News
(RSS) for each bill, keeps articles that actually mention that bill, and
writes news.json for the app's News tab. Standard library only.
"""
import json, re, time, urllib.parse, urllib.request
import xml.etree.ElementTree as ET
from datetime import datetime, timezone, timedelta
from email.utils import parsedate_to_datetime
from zoneinfo import ZoneInfo

MAX_PER_BILL = 10
UA = "Mozilla/5.0 (compatible; CA-MH-Bill-Watch/1.0; +https://calpsychbills.github.io/mh-bill-watch/)"

def variants(number):
    """'SB 903' -> regex matching 'SB 903', 'SB903', 'S.B. 903', 'Senate Bill 903'."""
    m = re.match(r"\s*(AB|SB)\s*(\d+)", number or "", re.I)
    if not m:
        return None
    kind, num = m.group(1).upper(), m.group(2)
    word = "Assembly" if kind == "AB" else "Senate"
    k1, k2 = kind[0], kind[1]
    return re.compile(rf"\b({k1}\.?\s?{k2}\.?\s?-?{num}|{word}\s+Bill\s+(No\.?\s*)?{num})\b", re.I)

GENERIC = [r"mental", r"health", r"psych", r"therap", r"behavioral", r"counsel", r"insur", r"coverage",
           r"parity", r"\bAI\b", r"artificial intelligence", r"chatbot", r"CARE Court", r"conservator",
           r"autism", r"\bABA\b", r"perinatal", r"maternal", r"postpartum", r"LGBTQ", r"gender", r"conversion",
           r"diversion", r"peer support", r"psychedel", r"veteran", r"social media", r"suicide", r"crisis",
           r"patient", r"clinician", r"medi-cal", r"licens", r"prison", r"incarcerat", r"teen", r"\bkids\b", r"youth",
           r"online", r"platform", r"transgender", r"detransition", r"nondiscrimination", r"Adam's Law", r"\bDA\b",
           r"district attorney", r"defendant", r"health plan", r"\bclaims?\b", r"machine", r"tech"]
STOP = {"health", "care", "services", "california", "state", "bill", "with", "from", "their", "about", "children",
        "safety", "coverage", "board", "program"}

def relevance(bill):
    words = [w for w in re.findall(r"[A-Za-z][A-Za-z'-]{4,}", bill.get("title", "")) if w.lower() not in STOP]
    extra = re.findall(r"[A-Za-z][A-Za-z'-]{3,}", (bill.get("newsKeywords") or "") + " " + (bill.get("aka") or ""))
    pats = GENERIC + [re.escape(w) for w in words + extra] + [re.escape(t) for t in bill.get("topics", []) if len(t) > 3]
    return re.compile("|".join(pats), re.I)

CA_SOURCES = re.compile(r"CalMatters|Los Angeles Times|LA Times|San Francisco Chronicle|SF Chronicle|Sacramento Bee|Contra Costa News|"
    r"KQED|LAist|CapRadio|San Diego Union|Mercury News|Orange County Register|Fresno Bee|Press Democrat|"
    r"Politico.*California|California|Calif|Sacramento|Bay Area|Los Angeles|San Diego|San Jose|Oakland|Fresno|"
    r"EdSource|KCRA|KPBS|NBC Bay Area", re.I)
CA_TEXT = re.compile(r"California|\bCalif\b|Sacramento|Newsom|Becerra|Golden State|Assemblymember|"
    r"California Legislature", re.I)

def in_california(bill, a):
    """Low bill numbers (AB 1, SB 5) are reused by other states every year, so a new article must
    show it is about California: the text, the outlet, or the author's name."""
    if CA_TEXT.search(a["text"]) or CA_SOURCES.search(a.get("source") or ""):
        return True
    m = re.search(r"(?:Asm\.|Sen\.)\s+(?:\w+\s+)?([A-Z][\w'-]+)(?:\s*\(|$)", bill.get("author") or "")
    return bool(m and re.search(r"\b" + re.escape(m.group(1)) + r"\b", a["text"]))

def keywords(bill):
    words = [w for w in re.findall(r"[A-Za-z][A-Za-z'-]{3,}", bill.get("title", "")) if w.lower() not in STOP]
    return " ".join(words[:2])

def session_start(session):
    m = re.match(r"(\d{4})", session or "")
    year = int(m.group(1)) if m else datetime.now().year - 1
    return datetime(year - 1, 12, 1, tzinfo=timezone.utc)  # session bills are introduced from December on

def search(query):
    """Search Google News with retries; Google throttles bursts of requests."""
    last = None
    for wait in (0, 8, 25, 60):
        if wait:
            time.sleep(wait)
        try:
            return _search(query)
        except Exception as e:
            last = e
            print("  retry after error:", query, e)
    raise last

def _search(query):
    url = "https://news.google.com/rss/search?" + urllib.parse.urlencode(
        {"q": query, "hl": "en-US", "gl": "US", "ceid": "US:en"})
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    with urllib.request.urlopen(req, timeout=30) as r:
        root = ET.fromstring(r.read())
    out = []
    for it in root.iter("item"):
        title = (it.findtext("title") or "").strip()
        link = (it.findtext("link") or "").strip()
        desc = re.sub(r"<[^>]+>", " ", it.findtext("description") or "")
        src_el = it.find("source")
        source = (src_el.text or "").strip() if src_el is not None else ""
        try:
            date = parsedate_to_datetime(it.findtext("pubDate"))
        except Exception:
            date = None
        if source and title.endswith(" - " + source):
            title = title[: -len(" - " + source)]
        out.append({"title": title, "url": link, "source": source, "date": date, "text": title + " " + desc})
    return out


# Topic searches complement exact bill-number searches. These are headlines,
# not editorially verified articles or evidence of a particular bill's status.
CONTEXT_QUERIES = [
    ("care", "California mental health behavioral health policy", r"mental health|behavioral health|psychiatr|psycholog|psychotherap"),
    ("access", "California Medi-Cal mental health coverage reimbursement", r"Medi-Cal|coverage|reimburse|parity|prior authorization"),
    ("regulation", "California psychology licensing behavioral health regulations", r"licens|regulat|board of psychology|board of behavioral sciences"),
    ("technology", "California AI chatbot mental health safety privacy legislation", r"\bAI\b|artificial intelligence|chatbot|privacy|surveillance"),
    ("crisis", "California CARE Court 988 mental health crisis policy", r"CARE Court|\b988\b|crisis|conservator|LPS Act"),
    ("social", "California housing homelessness youth safety mental health policy", r"housing|homeless|child welfare|youth|civil rights|domestic violence"),
    ("forensic", "California mental health diversion competency juvenile justice", r"diversion|competenc|juvenile justice|detention|forensic"),
]

def article_key(a):
    return re.sub(r"\W+", " ", (a.get("title") or "").casefold()).strip()

def explicit_california(a):
    return bool(re.search(r"\bCalifornia\b|\bCalif\.", a.get("text") or "", re.I)
                or CA_SOURCES.search(a.get("source") or ""))

def context_news(old, now):
    cutoff = now - timedelta(days=30)
    found = {}
    for a in old:
        try:
            date = datetime.strptime(a["date"], "%Y-%m-%d").replace(tzinfo=timezone.utc)
            if date >= cutoff and a.get("url", "").startswith("https://") and article_key(a):
                found[article_key(a)] = a
        except (KeyError, TypeError, ValueError):
            continue
    failures = []
    for category, query, pattern in CONTEXT_QUERIES:
        try:
            items = search(query + " when:30d")
        except Exception as e:
            print("context search failed:", category, e)
            failures.append(category)
            continue
        for a in items:
            date = a.get("date")
            if not date or date < cutoff or date > now + timedelta(days=1):
                continue
            if not a.get("url", "").startswith("https://") or not explicit_california(a):
                continue
            if not re.search(pattern, a.get("text") or "", re.I) or not article_key(a):
                continue
            key = article_key(a)
            if key not in found:
                found[key] = {"title": a["title"], "url": a["url"], "source": a["source"],
                              "date": date.strftime("%Y-%m-%d"), "category": category,
                              "kind": "context", "verification": "headline"}
        time.sleep(4)
    # Bound the feed and preserve search coverage across categories.
    output = []
    for category, _, _ in CONTEXT_QUERIES:
        rows = sorted((a for a in found.values() if a.get("category") == category),
                      key=lambda a: a["date"], reverse=True)
        output.extend(rows[:8])
    output.sort(key=lambda a: a["date"], reverse=True)
    return output, {"searches": len(CONTEXT_QUERIES), "failed": failures, "articles": len(output)}


def main():
    data = json.load(open("data.json", encoding="utf-8"))
    try:
        previous = json.load(open("news.json", encoding="utf-8"))
        old = previous.get("bills", {})
    except FileNotFoundError:
        previous = {}
        old = {}
    result = {}
    log = {}
    for b in data.get("bills", []):
        rx = variants(b.get("number"))
        if not rx:
            continue
        start = session_start(b.get("session"))
        rel = relevance(b)
        queries = [f'"{b["number"]}" California']
        kw = b.get("newsKeywords") or keywords(b)
        if kw:
            queries.append(f'"{b["number"]}" {kw}')
        if b.get("aka"):
            queries.append(f'"{b["aka"]}" California')
        found = {}
        failed = 0
        for qi, q in enumerate(queries):
            try:
                items = search(q)
            except Exception as e:
                print("search failed:", q, e)
                items = []
                failed += 1
            for a in items:
                if not a["url"].startswith("https://") or (a["date"] and a["date"] < start):
                    continue
                named = bool(b.get("aka")) and b["aka"].lower() in a["text"].lower()
                if not (rx.search(a["text"]) or named):
                    continue
                # The plain bill-number search can match an unrelated bill with the same number from
                # another year. The keyword search already ties the result to this bill's subject.
                if not (rel.search(a["text"]) or named):
                    continue
                if not (named or in_california(b, a)):
                    continue
                key = a["title"].lower()[:90]
                if key not in found:
                    found[key] = a
            time.sleep(4)
        # Keep earlier articles (Google only returns recent items, and searches sometimes fail),
        # dropping any from before this bill's session. They already passed the subject check when found.
        for o in old.get(b["id"], []):
            try:
                od = datetime.strptime(o.get("date", ""), "%Y-%m-%d").replace(tzinfo=timezone.utc)
            except Exception:
                od = None
            if od and od < start:
                continue
            t = o.get("title", "")
            key = t.lower()[:90]
            if key not in found:
                found[key] = {"title": t, "url": o.get("url", ""), "source": o.get("source", ""), "date": od}
        arts = sorted(found.values(), key=lambda a: a["date"] or datetime.min.replace(tzinfo=timezone.utc), reverse=True)[:MAX_PER_BILL]
        result[b["id"]] = [{"title": a["title"], "url": a["url"], "source": a["source"],
                            "date": a["date"].strftime("%Y-%m-%d") if a["date"] else ""} for a in arts]
        log[b["id"]] = {"articles": len(arts), "searches": len(queries), "failed": failed}
        print(f'{b["number"]}: {len(result[b["id"]])} articles ({failed} failed searches)')
    now = datetime.now(timezone.utc)
    context, context_log = context_news(previous.get("context", []), now)
    out = {"updated": now.astimezone(ZoneInfo("America/Los_Angeles")).strftime("%Y-%m-%d %H:%M PT"),
           "bills": result, "log": log, "context": context, "context_log": context_log}
    json.dump(out, open("news.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)

if __name__ == "__main__":
    main()
