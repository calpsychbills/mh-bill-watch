"""Bounded weekly stakeholder discovery: public search leads, not verified positions."""
from __future__ import annotations
import datetime as dt
import hashlib
import re
import urllib.parse
import urllib.request
import xml.etree.ElementTree as ET
from email.utils import parsedate_to_datetime

MAX_BILLS=12
MAX_RESPONSE=1_500_000
SEARCH_GROUPS={
    "official":"(site:assembly.ca.gov OR site:senate.ca.gov OR site:ca.gov)",
    "stakeholder":"(sponsor OR sponsored OR supports OR opposition OR opposes OR coalition OR testimony)",
    "testimony":"site:calmatters.digitaldemocracy.org",
}

def days(value,today):
    try:
        return (dt.date.fromisoformat(today)-dt.date.fromisoformat(str(value)[:10])).days
    except (ValueError,TypeError):
        return 100000

def key(a):
    return hashlib.sha256((re.sub(r"\W+"," ",a["title"].casefold()).strip()+"|"+str(a.get("publisher","")).casefold()).encode()).hexdigest()

def safe(url):
    try:
        p=urllib.parse.urlsplit(url)
        return p.scheme=="https" and bool(p.hostname)
    except (TypeError,ValueError):
        return False

def queries(b):
    author=re.sub(r"^(?:Asm|Sen)\.\s*","",str(b.get("author",""))).replace('"',"")
    number=str(b["number"]).replace('"',"")
    start=re.match(r"\d{4}",str(b.get("session","")))
    if not start or not author or not re.fullmatch(r"[A-Z]+ \d+",number):
        return {}
    base=f'California "{number}" "{author}" after:{int(start.group())-1}-12-01'
    return {kind:base+" "+scope for kind,scope in SEARCH_GROUPS.items()}

def rss_search(query):
    url="https://news.google.com/rss/search?"+urllib.parse.urlencode({"q":query,"hl":"en-US","gl":"US","ceid":"US:en"})
    req=urllib.request.Request(url,headers={"User-Agent":"Bill Watch stakeholder evidence discovery (public RSS)"})
    with urllib.request.urlopen(req,timeout=12) as response:
        raw=response.read(MAX_RESPONSE+1)
    if len(raw)>MAX_RESPONSE:
        raise ValueError("RSS response exceeded bound")
    root=ET.fromstring(raw)
    if root.find("channel") is None:
        raise ValueError("Unexpected RSS format")
    rows=[]
    for item in root.findall("./channel/item")[:15]:
        title=(item.findtext("title") or "").strip()
        link=(item.findtext("link") or "").strip()
        publisher=(item.findtext("source") or "").strip()
        if not title or not safe(link):continue
        try: date=parsedate_to_datetime(item.findtext("pubDate")).date().isoformat()
        except (ValueError,TypeError,AttributeError):date=None
        rows.append({"title":title,"url":link,"publisher":publisher,"date":date})
    return rows

def discover(bills,versions,previous,today,search=rss_search,limit=MAX_BILLS,enabled=True):
    """Rotate through due bills, preserving prior leads on failure."""
    result={};due=[]
    def needs(scan,version):
        return scan.get("status")!="completed" or scan.get("version")!=version or not 0<=days(scan.get("completed_on"),today)<28
    for b in bills:
        lid=b["leginfoId"];version=versions.get(lid,{}).get("version")
        prior=previous.get(lid,{})
        scans=prior.get("scans",{})
        history=[x for x in prior.get("leads",[]) if 0<=days(x.get("first_seen"),today)<=90]
        result[lid]={"version":version,"scans":scans.copy(),"leads":history,"last_attempt":prior.get("last_attempt")}
        if version and queries(b) and any(needs(scans.get(k,{}),version) for k in SEARCH_GROUPS):
            due.append((b,prior))
    due.sort(key=lambda x:(x[1].get("last_attempt") or "",x[0]["leginfoId"]))
    if not enabled:return result
    for b,prior in due[:max(0,min(limit,MAX_BILLS))]:
        lid=b["leginfoId"];row=result[lid];version=row["version"];row["last_attempt"]=today
        candidates={key(a):a for a in row["leads"]}
        for group,query in queries(b).items():
            old=row["scans"].get(group,{})
            if not needs(old,version):continue
            try:
                found=search(query)
                for a in found:
                    if not a.get("title") or not safe(a.get("url")):continue
                    candidate={**a,"first_seen":today,"discovered_version":version,"query_group":group,"verification":"unreviewed_lead"}
                    candidates.setdefault(key(candidate),candidate)
                row["scans"][group]={"version":version,"completed_on":today,"attempted_on":today,"query":query,"count":len(found),"status":"completed"}
            except Exception as exc:
                row["scans"][group]={**old,"attempted_on":today,"query":query,"status":"failed","error":type(exc).__name__}
        row["leads"]=sorted(candidates.values(),key=lambda a:(a.get("first_seen") or "",a.get("title") or ""),reverse=True)[:100]
    return result

def stable_evidence(row):
    return sorted({key(a) for a in row.get("leads",[])})

def coverage(review,relation,current,today):
    row=review.get("role_reviews",{}).get(relation,{})
    positions=[p for p in review.get("positions",[]) if p.get("relation")==relation and p.get("actor") and safe(p.get("source_url"))]
    if not current:return "historical" if positions else "pending"
    if positions:return "documented"
    sources=row.get("sources",[])
    if row.get("outcome")=="none_identified" and 0<=days(row.get("reviewed_on"),today)<=30 and sources and all(safe(u) for u in sources):
        return "researched_none"
    return "pending"

def analysis_document(zf,ref):
    """Extract short candidate passages, never automatically assign positions."""
    import shutil,subprocess
    from html.parser import HTMLParser
    if not ref or ref not in zf.namelist():return {"document_status":"not_available_in_bulk"}
    try:
        if zf.getinfo(ref).file_size>5_000_000:return {"document_status":"too_large"}
        raw=zf.read(ref);sha=hashlib.sha256(raw).hexdigest()
        if raw.startswith(b"%PDF"):
            if not shutil.which("pdftotext"):return {"document_status":"pdf_extractor_unavailable","document_sha256":sha}
            p=subprocess.run(["pdftotext","-layout","-","-"],input=raw,capture_output=True,timeout=15,check=True)
            text=p.stdout.decode("utf-8",errors="replace")
        else:
            if b"\x00" in raw or raw.startswith((b"PK\x03\x04",b"{\\rtf",b"\xd0\xcf")):
                return {"document_status":"unsupported_format","document_sha256":sha}
            text=raw.decode("utf-8",errors="replace")
            if re.search(r"<(?:html|body|p|div|table)\b",text,re.I):
                class Parser(HTMLParser):
                    def __init__(self):super().__init__();self.parts=[];self.skip=0
                    def handle_starttag(self,tag,attrs):
                        if tag in ("script","style"):self.skip+=1
                        elif tag in ("p","div","br","tr","li","h1","h2","h3","h4"):self.parts.append("\n")
                    def handle_endtag(self,tag):
                        if tag in ("script","style"):self.skip=max(0,self.skip-1)
                        elif tag in ("p","div","tr","li"):self.parts.append("\n")
                    def handle_data(self,data):
                        if not self.skip:self.parts.append(data)
                parser=Parser();parser.feed(text);text="".join(parser.parts)
        lines=text.splitlines();excerpts=[]
        for i,line in enumerate(lines):
            if re.match(r"^\s*(?:registered\s+)?(?:support(?:ers)?|opposition|opponents|sponsors?|source)\s*[:\-]?\s*$",line,re.I):
                excerpt="\n".join(lines[i:i+7]).strip()[:450]
                if excerpt and excerpt not in excerpts:excerpts.append(excerpt)
            if len(excerpts)>=6:break
        return {"document_status":"text_read","document_sha256":sha,"candidate_excerpts":excerpts}
    except Exception as exc:
        return {"document_status":"read_failed","error":type(exc).__name__}
