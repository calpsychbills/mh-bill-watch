"""Decide which California bills are candidates for Bill Watch, and why.

Built for recall: the matcher should catch everything a psychologist or other mental
health professional would care about; a later Claude triage step weeds out noise.
Tested against independent 2025-26 lists (see scripts/dev/recall_test.py).

Evidence used, per bill (every version, not just the latest, so gut-and-amends count):
  1. Code sections the bill touches (from the title clause), matched against ranges of
     law that are mental-health specific (psychology licensing, parity, LPS, etc.).
  2. Weighted phrases in the subject, title, Legislative Counsel's digest and body.
     A phrase counts most in the subject/title, less in the digest, least in the body.
  3. Committee referrals and analyses (e.g. a Select Committee on Mental Health).
"""
from __future__ import annotations

import re
from dataclasses import dataclass, field

# --- 1. Code sections ------------------------------------------------------------
# (code, low, high, weight, topic tag, label). Section numbers compare numerically.
SECTION_RANGES = [
    ("BPC", 2900, 2999.99, 10, "board of psychology", "Psychology Licensing Law"),
    ("BPC", 4980, 4999.999, 8, "licensing", "Behavioral Sciences practice acts (MFT, LCSW, LPCC, LEP)"),
    ("BPC", 865, 865.99, 8, "sogice", "Sexual orientation/gender identity change efforts"),
    ("BPC", 2290.5, 2290.5, 4, "telehealth", "Telehealth (Business & Professions)"),
    ("BPC", 4170, 4170.99, 2, "prescriptive authority", "Prescribing"),
    ("HSC", 1374.72, 1374.77, 10, "parity", "Mental health parity (Knox-Keene)"),
    ("INS", 10144.5, 10144.57, 10, "parity", "Mental health parity (Insurance Code)"),
    ("HSC", 1367.03, 1367.035, 3, "network adequacy", "Timely access to care"),
    ("HSC", 1367.01, 1367.01, 3, "prior authorization", "Utilization review"),
    ("INS", 10123.135, 10123.135, 3, "prior authorization", "Utilization review (Insurance)"),
    ("HSC", 1371, 1371.39, 3, "claims", "Claims payment (Knox-Keene)"),
    ("INS", 10123.13, 10123.147, 3, "claims", "Claims payment (Insurance)"),
    ("HSC", 1250.2, 1250.2, 6, "crisis", "Psychiatric health facilities"),
    ("HSC", 1250.3, 1250.3, 4, "crisis", "Acute psychiatric hospitals"),
    ("HSC", 11750, 11999.99, 5, "substance use", "Alcohol and drug programs"),
    ("HSC", 123100, 123149.99, 5, "records", "Patient access to health records"),
    ("HSC", 124260, 124260, 8, "minors", "Minor consent to mental health treatment"),
    ("HSC", 1373.6, 1373.6, 3, "parity", "Coverage"),
    ("HSC", 1374.73, 1374.73, 8, "autism", "Behavioral health treatment for autism"),
    ("INS", 10144.51, 10144.51, 8, "autism", "Behavioral health treatment for autism"),
    ("WIC", 4000, 4499.99, 5, "crisis", "State hospitals / Department of State Hospitals"),
    ("WIC", 5000, 5999.99, 8, "behavioral health services act", "Mental health services (LPS, BHSA, CARE Act, county MH)"),
    ("WIC", 6000, 6009.99, 6, "5150", "Voluntary admission to mental health facilities"),
    ("WIC", 6250, 6609.99, 4, "forensic", "Judicially committed persons (SVP, etc.)"),
    ("WIC", 14184, 14184.99, 4, "medi-cal", "CalAIM / BH-CONNECT"),
    ("WIC", 14021, 14021.99, 3, "medi-cal", "Medi-Cal substance use services"),
    ("WIC", 14124.24, 14124.24, 5, "medi-cal", "Drug Medi-Cal"),
    ("WIC", 14132, 14132.99, 2, "medi-cal", "Medi-Cal covered benefits"),
    ("WIC", 14197, 14197.99, 3, "network adequacy", "Medi-Cal network adequacy"),
    ("WIC", 14680, 14726.99, 8, "medi-cal", "Medi-Cal specialty mental health"),
    ("WIC", 15800, 15899.99, 2, "medi-cal", "Medi-Cal for incarcerated / justice-involved"),
    ("WIC", 709, 709.99, 6, "competency", "Juvenile competency"),
    ("WIC", 8100, 8108.99, 6, "duty to warn", "Firearms and mental health reports"),
    ("PEN", 1001.35, 1001.36, 10, "diversion", "Mental health diversion"),
    ("PEN", 1367, 1376.99, 10, "competency", "Competence to stand trial"),
    ("PEN", 1026, 1027.99, 6, "forensic", "Not guilty by reason of insanity"),
    ("PEN", 2600, 2604.99, 4, "criminal justice", "Inmate rights / involuntary medication"),
    ("PEN", 2960, 2981.99, 6, "forensic", "Offender mental health treatment"),
    ("PEN", 4011, 4011.99, 3, "criminal justice", "Jail medical / psychiatric care"),
    ("PEN", 11165, 11174.99, 3, "duty to warn", "Child abuse mandated reporting"),
    ("EVID", 1010, 1027.99, 10, "confidentiality", "Psychotherapist-patient privilege"),
    ("EVID", 1560, 1567.99, 3, "records", "Subpoena of records"),
    ("CIV", 43.92, 43.92, 10, "duty to warn", "Psychotherapist duty to warn"),
    ("CIV", 56, 56.379, 8, "cmia", "Confidentiality of Medical Information Act"),
    ("CIV", 1798.80, 1798.82, 2, "privacy", "Data breach"),
    ("CCP", 340.5, 340.5, 4, "statute of limitations", "Professional negligence limitations"),
    ("CCP", 1985.3, 1985.6, 3, "records", "Subpoena of personal records"),
    ("FAM", 6924, 6929.99, 6, "minors", "Minor consent to treatment"),
    ("FAM", 3011, 3011.99, 2, "minors", "Custody evaluation"),
    ("FAM", 3110, 3118.99, 6, "forensic", "Child custody evaluators"),
    ("EDC", 215, 215.99, 6, "schools", "Pupil suicide prevention"),
    ("EDC", 49428, 49428.99, 6, "schools", "School mental health"),
    ("EDC", 49600, 49604.99, 4, "schools", "School counseling"),
    ("EDC", 44266, 44268.99, 3, "schools", "Pupil personnel services credential"),
    ("EDC", 56320, 56329.99, 3, "schools", "Special education assessment (school psychologists)"),
    ("GOV", 53123, 53123.99, 6, "988", "988 system"),
    ("GOV", 8880, 8880.99, 0, None, None),
    ("RTC", 41001, 41176.99, 4, "988", "988 surcharge"),
    ("LAB", 6401.7, 6401.9, 5, "workplace violence", "Workplace violence prevention"),
    ("LAB", 3212, 3212.99, 2, "workforce", "Workers' comp presumptions (PTSD)"),
    ("PROB", 1800, 2033.99, 2, "conservatorship", "Probate conservatorships"),
    ("MVC", 1, 999.99, 0, None, None),
]

# --- 2. Phrases ------------------------------------------------------------------
# (regex, weight, topic tag). Weight 5 = unmistakably mental health; 3 = strongly
# associated; 2 = mental-health-adjacent; 1 = context that only counts in combination.
PHRASES = [
    (r"psycholog(?:ist|ists|y|ical)", 5, "board of psychology"),
    (r"psychotherap", 5, "consent"),
    (r"psychiatr(?:ist|y|ic)", 4, "crisis"),
    (r"mental health", 5, None),
    (r"behavioral health", 5, None),
    (r"mental (?:illness|disorder)s?", 5, None),
    (r"(?:serious|severe) mental", 5, None),
    (r"marriage and family therap", 5, "licensing"),
    (r"clinical social work", 5, "licensing"),
    (r"professional clinical counselor", 5, "licensing"),
    (r"educational psychologist", 5, "licensing"),
    (r"board of behavioral sciences", 5, "licensing"),
    (r"board of psychology", 6, "board of psychology"),
    (r"psychological (?:associate|testing|assessment|evaluation)", 6, "psychological associates"),
    (r"lanterman-petris-short|\blps\b", 6, "5150"),
    (r"\b5150\b|involuntar(?:y|ily) (?:detain|detention|commit|hold|treatment)", 5, "5150"),
    (r"danger to (?:self|others)|gravely disabled", 5, "5150"),
    (r"community assistance, recovery, and empowerment|\bCARE (?:Act|Court|court|program|process|agreement|plan)\b", 6, "care court", 0),
    (r"conservatorship", 2, "conservatorship"),
    (r"\b988\b", 5, "988"),
    (r"suicid", 5, "crisis"),
    (r"crisis (?:stabilization|intervention|line|response|team|services|care|continuum|residential)", 4, "crisis"),
    (r"mobile crisis", 5, "crisis"),
    (r"substance use disorder|alcohol (?:and|or) (?:other )?drug|addiction|opioid use disorder", 4, "substance use"),
    (r"recovery (?:residence|housing)|sober living", 4, "substance use"),
    (r"psilocybin|psychedelic|entheogen|\bmdma\b|ibogaine|ketamine", 4, "psychedelics"),
    (r"autism|applied behavior analysis|behavioral health treatment", 4, "autism"),
    (r"eating disorder", 5, "screening"),
    (r"postpartum|perinatal|maternal mental", 3, "maternal mental health"),
    (r"(?:sexual orientation|gender identity) change efforts|conversion therapy", 6, "sogice"),
    (r"gender-affirming", 3, "gender-affirming care"),
    (r"trauma-informed|adverse childhood experiences|post-?traumatic stress|\bptsd\b", 3, "screening"),
    (r"depression|anxiety disorder", 3, "screening"),
    (r"peer support specialist", 5, "workforce"),
    (r"competen(?:t|ce|cy) to stand trial|incompeten(?:t|ce) to stand trial", 6, "competency"),
    (r"(?:mental health|pretrial) diversion", 6, "diversion"),
    (r"not guilty by reason of insanity", 6, "forensic"),
    (r"state hospital", 3, "crisis"),
    (r"short-term residential therapeutic|residential (?:treatment|therapeutic)|seclusion|(?:behavioral|physical|mechanical) restraint", 4, "youth"),
    (r"psychiatric (?:health facility|hospital|bed|residential)", 5, "crisis"),
    (r"psychotherapist|therapist", 4, "confidentiality"),
    (r"duty to warn|tarasoff", 6, "duty to warn"),
    (r"confidentiality of medical information|\bcmia\b", 4, "cmia"),
    (r"parity|nonquantitative treatment limitation", 4, "parity"),
    (r"companion chatbot|chatbot", 3, "chatbots"),
    (r"artificial intelligence", 1, "ai"),
    (r"telehealth", 1, "telehealth"),
    (r"prior authorization|utilization review", 1, "prior authorization"),
    (r"network adequacy|provider director|timely access", 1, "network adequacy"),
    (r"healing arts|licensing board|department of consumer affairs|professions and vocations", 1, "licensing"),
    (r"health care service plan|disability insurance|health insurer", 1, "insurance"),
    (r"medi-cal", 1, "medi-cal"),
    (r"social media|covered platform|addictive feed", 2, "social media"),
    (r"pupil|school", 1, "schools"),
    (r"workplace violence", 3, "workplace violence"),
    (r"veteran", 1, "veterans"),
    (r"juvenile|foster youth|minors?\b", 1, "youth"),
    (r"loan repayment|workforce (?:development|shortage)|stipend", 1, "workforce"),
    (r"behavioral health (?:workforce|provider)", 3, "workforce"),
    (r"background check", 1, "licensing"),
    (r"legally protected health care activity", 4, "gender-affirming care"),
    (r"overdose|naloxone|fentanyl", 2, "substance use"),
    (r"homeless", 1, None),
    (r"wellness|well-being|wellbeing", 2, None),
    (r"counsel(?:ing|or)\b", 2, None),
]
_PHRASES = [(re.compile(x[0], x[3] if len(x) > 3 else re.I), x[1], x[2]) for x in PHRASES]

# Subjects that make a bill a licensing candidate even without mental-health words:
# Department of Consumer Affairs / healing-arts bills that apply to every board,
# including the Board of Psychology and Board of Behavioral Sciences.
LICENSING_SUBJECT = re.compile(
    r"consumer affairs|professions and vocations|healing arts|health (?:care )?professions?\b|"
    r"health practitioners|licens(?:e|ing|ure)\b.*(?:board|examination|renewal|retired)|\bboards?\b.*licens",
    re.I)
# ...unless the subject is about one specific other profession.
OTHER_PROFESSION = re.compile(
    r"pharmac|physician|podiatr|dent(?:al|ist)|nurs(?:e|ing)|veterinar|athletic|contractor|"
    r"cosmetolog|barber|accountan|architect|engineer|optometr|chiropract|acupunct|midwi|"
    r"physical therap|respiratory|funeral|cemetery|guide dog|automotive|vehicle|real estate|"
    r"pest control|landscape|geolog|court reporter|private investigator|security|alarm|"
    r"locksmith|structural|hearing aid|speech-language|dietitian|massage|naturopath|"
    r"osteopath|polysomnograph|anesthesi|radiolog|clinical laborator|perfusion|optician|"
    r"embalm|fiduciar|appraiser|tax preparer|household goods|home inspector",
    re.I)

# Health-system topics that matter to psychologists on their own when a bill is *about*
# them (named in its subject/title), even without mental-health words.
SUBJECT_TOPICS = [
    (re.compile(r"health care coverage|health coverage|health care service plans?|health insurance", re.I), 6, "insurance"),
    (re.compile(r"telehealth|telemedicine|virtual (?:care|services)", re.I), 6, "telehealth"),
    (re.compile(r"artificial intelligence|automated decision|algorithm", re.I), 4, "ai"),
    (re.compile(r"prior authorization|utilization (?:review|management)|step therapy", re.I), 6, "prior authorization"),
    (re.compile(r"claims? (?:reimbursement|payment|processing)|provider (?:payment|reimbursement)|payment rates?", re.I), 6, "claims"),
    (re.compile(r"network adequacy|provider director|timely access|specialty care network", re.I), 6, "network adequacy"),
    (re.compile(r"medical (?:information|records|privacy)|health (?:data|information|records)", re.I), 6, "privacy"),
    (re.compile(r"independent medical review|grievance", re.I), 4, "denials"),
]

COMMITTEE_HINTS = [
    (re.compile(r"mental health|behavioral health", re.I), 5),
    (re.compile(r"\bhealth\b", re.I), 1),
    (re.compile(r"business,? professions|b\. ?& ?p\.", re.I), 1),
]

LOC_WEIGHT = {"subject": 3.0, "old_subjects": 3.0, "digest": 1.5, "old_digests": 1.5, "body": 0.5}
THRESHOLD = 0.0            # every bill is passed to Claude for review (user decision, Dec. 8, 2026)
CORE_THRESHOLD = 14.0      # "likely relevant" band for the report / triage


@dataclass
class Match:
    score: float = 0.0
    reasons: list = field(default_factory=list)
    topics: set = field(default_factory=set)
    sections: list = field(default_factory=list)

    @property
    def candidate(self):
        return self.score >= THRESHOLD

    @property
    def band(self):
        return "high" if self.score >= CORE_THRESHOLD else ("medium" if self.candidate else "low")


def _sec_num(s: str) -> float | None:
    m = re.match(r"(\d+(?:\.\d+)?)", s)
    if not m:
        return None
    # "1374.72" must compare above "1374.7": treat decimals as decimal strings
    return float(m.group(1))


def section_hits(sections):
    hits = []
    for tag in sections:
        parts = tag.split(" ")
        if len(parts) != 2:
            continue
        code, num = parts
        n = _sec_num(num)
        if n is None:
            continue
        for c, lo, hi, w, topic, label in SECTION_RANGES:
            if c == code and lo <= n <= hi and w:
                hits.append((tag, w, topic, label))
                break
    return hits


def score_bill(b: dict) -> Match:
    """b is a corpus record (see build_corpus.py)."""
    m = Match()
    # sections from latest and every earlier version
    secs = list(b.get("sections") or [])
    for v in b.get("versions") or []:
        secs += v.get("sections") or []
    seen_labels = set()
    for tag, w, topic, label in section_hits(dict.fromkeys(secs)):
        if label in seen_labels:
            continue
        seen_labels.add(label)
        m.score += w
        m.reasons.append(f"amends {tag} ({label})")
        m.sections.append(tag)
        if topic:
            m.topics.add(topic)

    versions = b.get("versions") or []
    fields = {
        "subject": " ".join(filter(None, [b.get("subject"), b.get("title")])),
        "old_subjects": " ".join(filter(None, [v.get("subject") for v in versions])),
        "digest": b.get("digest") or "",
        "old_digests": " ".join(filter(None, [v.get("digest") for v in versions])),
        "body": b.get("body") or "",
    }
    strong = bool(m.sections)
    weak = []  # context terms only count when there is real mental-health evidence
    for rx, w, topic in _PHRASES:
        best = 0.0
        where = None
        for loc, text in fields.items():
            if not text:
                continue
            hits = len(rx.findall(text))
            if not hits:
                continue
            lw = LOC_WEIGHT[loc]
            if loc == "body":
                lw *= min(hits, 4) / 2  # a passing mention in a long bill counts little
            if lw > best:
                best, where = lw, loc
        if not best:
            continue
        if w <= 2:
            weak.append((w * best, rx, where, topic))
            continue
        m.score += w * best
        m.reasons.append(f"'{rx.pattern[:40]}' in {where}")
        if topic:
            m.topics.add(topic)
        if where != "body" or w * best >= 5:
            strong = True

    subj_all = fields["subject"][:600] + " | " + fields["old_subjects"]
    for rx, w, topic in SUBJECT_TOPICS:
        if rx.search(subj_all):
            m.score += w
            m.reasons.append(f"subject: {rx.pattern[:40]}")
            m.topics.add(topic)
            strong = True
    lic = [x for x in [b.get("subject") or ""] + [v.get("subject") or "" for v in versions]
           if LICENSING_SUBJECT.search(x) and not OTHER_PROFESSION.search(x)]
    if lic:
        m.score += 6
        m.reasons.append("licensing / Consumer Affairs bill (applies to psychology and BBS boards)")
        m.topics.add("licensing")
        strong = True

    if strong:
        for pts, rx, where, topic in weak:
            m.score += pts
            m.reasons.append(f"'{rx.pattern[:40]}' in {where}")
            if topic:
                m.topics.add(topic)

    for name in b.get("analysis_committees") or []:
        for rx, w in COMMITTEE_HINTS:
            if rx.search(name):
                m.score += w
                if w >= 5:
                    m.reasons.append(f"analyzed by {name}")
                break
    m.score = round(m.score, 1)
    return m
