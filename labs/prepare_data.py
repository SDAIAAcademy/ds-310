# /// script
# requires-python = ">=3.11"
# dependencies = []
# ///
"""Write every synthetic file of Problem Framing and Analytical Review (DS-310).

The case: a fictional water utility with six districts (the case organisation). Standard library only,
seed 310: the same bytes on every run. Run from labs/:  uv run prepare_data.py

Planted problems (the key of Lab 3.2's practice variants is solutions/flaw_variants.json):
  P1  Estimated reads: accounts without meter access are billed on an average; District D4 worst  -> Lab 2.1
  P2  Billing cycles of 27 to 35 days make monthly billed volume swing                              -> Lab 2.1
  P3  Smart meters in District D3 from month 13 register what old meters missed: billed use rises -> Lab 2.1
  P4  Repair-time target from month 13: jobs closed at the first visit, reopenings rise; job creation
      delayed after the report: the proxy stops tracking the customer's wait                      -> Lab 2.2
  P5  First-contact target from month 13: more contacts marked resolved, more repeat contacts within
      30 days: the proxy loses its link to the outcome                                            -> Lab 2.2
  P6  District D2 bulk meter drift in months 10 to 12 (input over-read), corrected in month 13, the
      same month active leak detection starts there: before-after mixes three effects              -> Labs 2.4, 3.2
  P7  The repairs export spells District D2 two ways                                                  -> Lab 3.2
  P8  Road-works data are held by another entity: the sharing timeframe exceeds the deadline        -> Lab 1.4
  P9  The mains register lists only mains still in service: mains replaced after two bursts are in a
      separate log, so the register alone makes cast iron look sound (survivorship)               -> Lab 3.3
"""

from __future__ import annotations

import csv
import hashlib
import json
import math
import random
from pathlib import Path

ROOT = Path(__file__).resolve().parent
DATA = ROOT / "data"
CAP = ROOT / "capstone" / "data"
SEED = 310
MONTHS = 24
TARGET_MONTH = 13  # repair-time and first-contact targets, smart meters in D3, active detection in D2

DISTRICTS = [
    ("D1", "District D1", 0.27), ("D2", "District D2", 0.21), ("D3", "District D3", 0.17),
    ("D4", "District D4", 0.19), ("D5", "District D5", 0.14), ("D6", "District D6", 0.16),
]  # id, name, real-loss share of input before any change
NAME = {d: n for d, n, _ in DISTRICTS}


def season(month: int) -> float:
    m = (month - 1) % 12 + 1
    return 1.25 if 6 <= m <= 9 else (1.1 if m in (5, 10) else 1.0)


def write_csv(path: Path, rows: list[dict]):
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0].keys()), lineterminator="\n")
        w.writeheader()
        w.writerows(rows)


def write_json(path: Path, obj):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(obj, ensure_ascii=False, indent=1) + "\n", encoding="utf-8", newline="\n")


def write_text(path: Path, text: str):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text.strip() + "\n", encoding="utf-8", newline="\n")


def digest(*parts) -> str:
    return hashlib.sha256("|".join(str(p) for p in parts).encode()).hexdigest()[:16]


# ---------------------------------------------------------------------------------------------- accounts and reads
def make_accounts(rng: random.Random) -> list[dict]:
    rows = []
    for d, _, _ in DISTRICTS:
        for i in range(400):
            commercial = rng.random() < 0.12
            access_issue = rng.random() < (0.30 if d == "D4" else 0.05)
            rows.append({
                "account_id": f"{d}-{i + 1:04d}", "district": d,
                "customer_type": "commercial" if commercial else "residential",
                "meter_age_years": rng.randint(1, 12),
                "smart_meter_from_month": TARGET_MONTH if d == "D3" else 0,
                "access_issue": int(access_issue),
                "_daily": round(rng.lognormvariate(math.log(2.4 if commercial else 0.62), 0.35), 4),
            })
    return rows


def cycle_days(rng: random.Random) -> dict:
    return {(d, m): rng.choice([27, 28, 29, 30, 30, 31, 31, 32, 33, 35]) for d, _, _ in DISTRICTS for m in range(1, MONTHS + 1)}


def make_reads(rng: random.Random, accounts: list[dict], cyc: dict) -> tuple[list[dict], dict]:
    rows, true_use = [], {}
    for a in accounts:
        history = []
        for m in range(1, MONTHS + 1):
            days = cyc[(a["district"], m)]
            true = a["_daily"] * season(m) * days
            smart = a["smart_meter_from_month"] and m >= a["smart_meter_from_month"]
            reg = 1.0 if smart else 1 - 0.015 * (a["meter_age_years"] + (m - 1) / 12)
            actual = true * reg
            estimated = a["access_issue"] and rng.random() < 0.6 and len(history) >= 3
            if estimated:
                billed = sum(history[-3:]) / 3  # average of the last three actual reads
                read_type = "estimated"
            else:
                billed = actual
                read_type = "actual"
                history.append(actual)
            rows.append({"account_id": a["account_id"], "district": a["district"], "month": m, "read_type": read_type,
                         "cycle_days": days, "billed_m3": round(billed, 2)})
            true_use[(a["district"], m)] = true_use.get((a["district"], m), 0.0) + a["_daily"] * season(m) * 30
    return rows, true_use


def make_supply(rng: random.Random, true_use: dict) -> list[dict]:
    rows = []
    for d, _, loss in DISTRICTS:
        for m in range(1, MONTHS + 1):
            use = true_use[(d, m)]
            real = loss
            if d == "D2" and m >= TARGET_MONTH + 2:
                real = loss * 0.885  # active leak detection removes about a ninth of real losses, with a lag
            if d == "D1":
                real = loss * (1 + 0.004 * m)  # ageing mains
            unauthorised = 0.02
            input_true = use / (1 - real - unauthorised)
            input_true *= rng.uniform(0.985, 1.015)
            drift = 1.07 if (d == "D2" and 10 <= m <= 12) else 1.0  # P6: bulk meter over-reads, corrected in month 13
            rows.append({"district": d, "district_name": NAME[d], "month": m, "system_input_m3": round(input_true * drift, 1)})
    return rows


# ---------------------------------------------------------------------------------------------- repairs and contacts
def make_repairs(rng: random.Random) -> list[dict]:
    rows, n = [], 0
    for d, _, loss in DISTRICTS:
        for m in range(1, MONTHS + 1):
            k = rng.randint(2, 4) + (2 if d == "D1" else 0)
            sources = ["customer_report"] * k
            if d == "D2" and m >= TARGET_MONTH:
                sources += ["active_detection"] * rng.randint(6, 9)
            for src in sources:
                n += 1
                reported = (m - 1) * 30 + rng.randint(0, 29)
                after = m >= TARGET_MONTH
                lag_create = rng.choice([0, 0, 0, 1]) + (rng.choice([0, 1, 2, 2, 3]) if after else 0)
                created = reported + lag_create
                first_visit = created + rng.choice([1, 1, 2, 2, 3])
                if after:
                    closed = first_visit  # P4: closed at the first visit to meet the target
                    reopened = rng.random() < 0.24
                else:
                    closed = first_visit + rng.choice([1, 2, 2, 3, 4])
                    reopened = rng.random() < 0.06
                final_fix = closed + (rng.randint(3, 8) if reopened else 0)
                spelled = NAME[d]
                if d == "D2" and rng.random() < 0.35:
                    spelled = "District-D2"  # P7
                rows.append({"work_order": f"WO-{n:05d}", "district_name": spelled, "month": m, "source": src,
                             "reported_day": reported, "job_created_day": created, "first_visit_day": first_visit,
                             "closed_day": closed, "reopened": int(reopened), "final_fix_day": final_fix})
    return rows


def make_contacts(rng: random.Random, accounts: list[dict]) -> list[dict]:
    rows, n = [], 0
    reasons = ["billing", "billing", "leak", "pressure", "quality", "meter_access", "other"]
    pool = [a for a in accounts if a["customer_type"] == "residential"]
    for m in range(1, MONTHS + 1):
        after = m >= TARGET_MONTH
        for _ in range(260):
            a = rng.choice(pool)
            reason = rng.choice(reasons + (["billing"] if a["access_issue"] else []))
            day = (m - 1) * 30 + rng.randint(0, 27)
            # the shorter call script of month 13 resolves fewer calls for real
            truly_resolved = rng.random() < (0.70 if reason != "billing" else 0.60) - (0.08 if after else 0.0)
            marked = truly_resolved or (after and rng.random() < 0.55)  # P5
            n += 1
            rows.append({"contact_id": f"C-{n:05d}", "account_id": a["account_id"], "district": a["district"], "month": m,
                         "day": day, "reason": reason, "handle_min": round(max(2.0, rng.gauss(7.5 if not after else 5.9, 2.2)), 1),
                         "marked_resolved": int(marked)})
            if not truly_resolved and rng.random() < 0.75:
                n += 1
                rows.append({"contact_id": f"C-{n:05d}", "account_id": a["account_id"], "district": a["district"],
                             "month": m if day + 3 < m * 30 else min(m + 1, MONTHS), "day": day + rng.randint(1, 6),
                             "reason": reason, "handle_min": round(max(2.0, rng.gauss(8.5, 2.5)), 1), "marked_resolved": 1})
    rows.sort(key=lambda r: (r["day"], r["contact_id"]))
    return rows


# ---------------------------------------------------------------------------------------------- documents
REQUESTS = {
    "framing": [
        {"id": "R1", "from": "Director of non-revenue water and customer operations",
         "text": "Water loss in District D1 is out of control. I need to know why before the board meets in two weeks."},
        {"id": "R2", "from": "Billing manager",
         "text": "Customers in District D4 say their bills are wrong. Can you look into the estimated bills?"},
        {"id": "R3", "from": "Customer service operations manager",
         "text": "Repeat complaints are too high. Find out what is going on."},
        {"id": "R4", "from": "Metering and leak-repair engineer",
         "text": "The acoustic-logger pilot in District D2 found lots of leaks. Should we buy loggers for more districts?"},
        {"id": "R5", "from": "Director of non-revenue water and customer operations",
         "text": "Do the smart meters work? District D3's consumption went up after we installed them."},
    ],
    "classify": [
        {"id": "C1", "text": "How many leak repairs did each district have last quarter?"},
        {"id": "C2", "text": "Which accounts are likely to get an estimated bill next month because the reader cannot reach the meter?"},
        {"id": "C3", "text": "Did the first-contact target, introduced in every team at once, improve service?"},
        {"id": "C4", "text": "Would a text message the day before the reader's visit raise the share of meters read?"},
        {"id": "C5", "text": "Which mains are most likely to burst next summer?"},
        {"id": "C6", "text": "Why do customers distrust us?"},
        {"id": "C7", "text": "What share of bills in District D4 were estimated this year?"},
        {"id": "C8", "text": "Did the move to smart meters in District D3 reduce water loss there, compared with similar districts?"},
    ],
    "constraint_change": {
        "from": "Director of non-revenue water and customer operations",
        "text": "Change of plan: the text-message budget is frozen until next year, and the board wants a decision on meter "
                "reading in ten business days. No new trial can run before then.",
        "affects": "C4",
    },
}
CLASSIFY_KEY = {
    "C1": ["descriptive", "description"], "C2": ["predictive", "predictive model"],
    "C3": ["causal", "causal analysis"], "C4": ["causal", "experiment"], "C5": ["predictive", "predictive model"],
    "C6": ["unanswerable", "no analysis"], "C7": ["descriptive", "description"], "C8": ["causal", "causal analysis"],
}
CLASSIFY_AFTER = {"C4": "no analysis"}

ROLES = {
    "service_manager": {
        "name": "Customer service operations manager", "role": "customer service operations manager",
        "opening": "Repeat complaints are too high and the board keeps asking me about them.",
        "topics": [
            {"id": "target", "keys": ["target", "kpi", "bonus", "measure", "measured", "first-contact", "first contact", "incentive"],
             "answer": "Since month 13 the agents have a first-contact resolution target, and it counts towards their bonus.",
             "constraint": True},
            {"id": "privacy", "keys": ["recording", "recordings", "personal", "privacy", "data protection", "listen"],
             "answer": "We record calls, but I was told nobody may use the recordings for analysis without the data protection officer.",
             "constraint": True},
            {"id": "matching", "keys": ["same customer", "count", "counted", "identify", "match", "mobile", "how do you know", "link"],
             "answer": "The system links contacts by mobile number. When a customer calls from another phone, it is a new customer to us.",
             "constraint": True},
            {"id": "deadline", "keys": ["when", "deadline", "decide", "decision", "timeline", "contract", "by when"],
             "answer": "The outsourced call-centre contract is renewed in four weeks. I need to know before then whether to change its terms.",
             "constraint": True},
            {"id": "evidence", "keys": ["evidence", "convince", "trust", "believe", "proof", "would show", "survey"],
             "answer": "I trust repeat contacts within seven days. I do not trust the satisfaction survey: few people answer it.",
             "constraint": True},
            {"id": "affected", "keys": ["affected", "elderly", "groups", "who calls", "who is"],
             "answer": "Billing callers are most of the repeats. Older customers in District D4 call the most about estimated bills."},
            {"id": "tried", "keys": ["tried", "before", "already", "done", "changed"],
             "answer": "We shortened the call script in month 13 to save time. Handling time fell a lot."},
        ],
    },
    "metering_engineer": {
        "name": "Metering and leak-repair engineer", "role": "metering and leak-repair engineer",
        "opening": "Ask me anything about meters and repairs. The data are only as good as the process.",
        "topics": [
            {"id": "estimate", "keys": ["estimate", "estimated", "access", "cannot read", "reach", "locked", "no read"],
             "answer": "If the reader cannot reach the meter, the bill is an estimate: the average of the last three actual reads. "
                       "The next actual read corrects it, but the files you received leave that correction out.", "constraint": True},
            {"id": "cycle", "keys": ["cycle", "days", "route", "monthly", "period", "when read"],
             "answer": "Readers follow routes. A billing period runs from 27 to 35 days, so a 'monthly' bill is not a month of use.",
             "constraint": True},
            {"id": "meters", "keys": ["smart", "old", "age", "accuracy", "accurate", "under", "register", "replace"],
             "answer": "Old mechanical meters slow down: they miss roughly one and a half per cent more each year. "
                       "The smart meters in District D3 register what the old ones missed.", "constraint": True},
            {"id": "repairs", "keys": ["repair", "close", "closed", "job", "work order", "fix"],
             "answer": "Since the three-day target, crews close the job when they leave the site. If the leak comes back, "
                       "the job is reopened.", "constraint": True},
            {"id": "bulk", "keys": ["bulk", "input", "supply", "district meter", "flow meter"],
             "answer": "The District D2 bulk meter was over-reading for a few months. It was recalibrated in month 13.", "constraint": True},
        ],
    },
    "data_protection": {
        "name": "Data protection officer", "role": "data protection officer",
        "opening": "Tell me what you want to use and why.",
        "topics": [
            {"id": "purpose", "keys": ["purpose", "why", "need", "necessary", "minimum"],
             "answer": "Use only the personal data the question needs. Counts of repeat contacts need no names.", "constraint": True},
            {"id": "recordings", "keys": ["recording", "recordings", "listen", "audio"],
             "answer": "Recordings are personal data collected to handle the call. A new use needs my review first.", "constraint": True},
            {"id": "class", "keys": ["classification", "classified", "restricted", "share", "sharing"],
             "answer": "The contact-centre extract is Restricted. It stays inside the utility's environment.", "constraint": True},
        ],
    },
}

INVENTORY = {
    "deadline_business_days": 10,
    "analysis_days_needed": 4,
    "datasets": [
        {"id": "billing_reads", "name": "Billing reads", "holder": "The utility", "owner": "Billing manager",
         "classification": "Restricted", "history_months": 24, "access_business_days": 2,
         "personal_data": ["customer name", "mobile number", "national ID", "address"], "file": "reads.csv"},
        {"id": "bulk_supply", "name": "District bulk-meter input", "holder": "The utility", "owner": "Metering and leak-repair engineer",
         "classification": "Restricted", "history_months": 24, "access_business_days": 1, "personal_data": [], "file": "supply.csv"},
        {"id": "repair_orders", "name": "Leak-repair work orders", "holder": "The utility", "owner": "Metering and leak-repair engineer",
         "classification": "Restricted", "history_months": 24, "access_business_days": 1, "personal_data": [], "file": "repairs.csv"},
        {"id": "contacts", "name": "Contact-centre log", "holder": "The utility", "owner": "Customer service operations manager",
         "classification": "Restricted", "history_months": 24, "access_business_days": 3,
         "personal_data": ["mobile number", "call recording"], "file": "contacts.csv"},
        {"id": "pipe_network", "name": "Pipe network (age, material, location)", "holder": "The utility", "owner": "Network asset team",
         "classification": "Secret", "history_months": 0, "access_business_days": 8, "personal_data": [], "file": None},
        {"id": "smart_interval", "name": "Smart-meter hourly reads, District D3", "holder": "The utility", "owner": "Metering and leak-repair engineer",
         "classification": "Restricted", "history_months": 12, "access_business_days": 4,
         "personal_data": ["household consumption pattern"], "file": None},
        {"id": "roadworks", "name": "Road-works permits", "holder": "Regional roads office (another government entity)",
         "owner": "Regional roads office", "classification": "Restricted", "history_months": 36, "external": True,
         "sharing_assess_business_days": 10, "sharing_deliver_business_days": 5, "personal_data": [], "file": None},
        {"id": "weather", "name": "Daily temperature, open data", "holder": "Open data portal", "owner": "Open data publisher",
         "classification": "Public", "history_months": 60, "access_business_days": 0, "personal_data": [], "file": None},
    ],
}

CARD_14 = {
    "question": "Do road works near the mains explain the bursts in District D1, and should next year's renewal budget go to "
                "the oldest mains there?",
    "decision_maker": "Director of non-revenue water and customer operations", "deadline_business_days": 10,
    "datasets_wanted": ["repair_orders", "pipe_network", "roadworks", "billing_reads", "weather"],
}

CARD_23 = {
    "decision": "Should the utility extend active leak detection to District D1 and District D4 next year?",
    "decision_maker": "Director of non-revenue water and customer operations, with the capital committee",
    "options": ["Extend to both districts", "Extend to District D1 only", "Do not extend; repair on customer reports as now"],
    "estimand": {
        "population": "District-months in the six districts, months 1 to 24",
        "variable": "Real losses as a share of system input (non-revenue water minus estimated apparent losses)",
        "contrast": "With active detection against without it",
        "intercurrent": "The District D2 bulk-meter recalibration in month 13; read the months after it",
        "summary": "Difference in percentage points, District D2 against the other districts, after against before",
    },
    "decision_rule": "Extend if real losses fall by at least 3 percentage points in District D2 relative to the other districts",
    "affected": ["customers in districts with more interruptions during repairs", "repair crews", "the capital budget"],
    "personal_data_needed": False,
}

THREATS = [
    {"id": "selection", "name": "Selection", "question": "Were the units compared chosen in a way linked to the outcome?"},
    {"id": "regression_to_mean", "name": "Regression to the mean", "question": "Was the unit picked because it was extreme just before?"},
    {"id": "history", "name": "History", "question": "Did something else change at the same time?"},
    {"id": "measurement_change", "name": "Measurement change", "question": "Did the way the outcome is measured change?"},
    {"id": "seasonality", "name": "Seasonality", "question": "Do the periods compared differ by season?"},
    {"id": "construct_proxy", "name": "Construct: the proxy is gamed", "question": "Does the metric still mean what it meant?"},
    {"id": "missing_data", "name": "Missing or merged records", "question": "Are some events lost or merged in the data?"},
    {"id": "spillover", "name": "Spillover", "question": "Can the change in one unit affect the units compared with it?"},
    {"id": "forking_paths", "name": "Forking paths", "question": "Were analysis choices made after seeing the data?"},
    {"id": "small_sample", "name": "Small sample", "question": "Are there too few units or periods to tell signal from noise?"},
]

PLAN_A = """# Plan A (from a peer): did active leak detection work in District D2?

**Question.** Did active leak detection reduce non-revenue water in District D2?

**Data.** District bulk-meter input and billed volume, District D2 only, months 10 to 15.

**Method.** Non-revenue water in months 10 to 12 (before detection started) against months 13 to 15 (after). District D2 was
chosen for the pilot because it had the highest non-revenue water of the six districts in month 12.

**Result that would change the decision.** If non-revenue water falls by less than 3 points, do not extend.

**Threats.** The pilot ran in one district only.
"""

PLAN_B = """# Plan B (from a peer): did the first-contact target improve service?

**Question.** Did the first-contact resolution target improve service?

**Data.** Contact-centre log, months 7 to 18; the 'marked resolved' flag that agents set at the end of a call.

**Method.** First-contact resolution rate in months 7 to 12 against months 13 to 18. Repeat contacts are found by
linking contacts with the same mobile number.

**Result that would change the decision.** If the rate rises by 10 points or more, keep the target in the new contract.

**Threats.** Agents may differ in experience.
"""
PLAN_KEYS = {"A": ["regression_to_mean", "measurement_change", "history"], "B": ["construct_proxy", "history", "missing_data"]}

CARD_22 = {  # Lab 2.2: a draft card that names a proxy as the outcome
    "decision": "Should the utility keep the first-contact target in the outsourced call-centre contract it renews in four weeks?",
    "decision_maker": "Customer service operations manager, with the director for the call-centre contract",
    "options": ["Keep the target as it is", "Keep it with a guardrail on repeat contacts", "Drop the target from the contract"],
    "estimand": {
        "population": "Contacts in the six districts, months 1 to 24",
        "variable": "First-contact resolution: the share of contacts the agent marks resolved",
        "contrast": "Months 13 to 24, with the target, against months 1 to 12",
        "intercurrent": "The shorter call script of month 13",
        "summary": "Difference in percentage points",
    },
    "decision_rule": "Keep the target if first-contact resolution stays at 85% or more",
    "affected": ["customers who must call again", "agents whose bonus depends on the target", "the call-centre supplier"],
    "personal_data_needed": False,
}
REPEAT_WINDOW_DAYS = 30  # the outcome: no further contact from the same account within 30 days

BRIEFING = {
    "metering.md": """# Briefing: metering at the water utility

- Every account has a customer meter. Until month 12 all were mechanical. From month 13 the meters in District D3 were
  replaced by smart meters, which register low flows that mechanical meters miss.
- A mechanical meter slows with age. The utility's own tests found that an old meter misses about 1.5% more of the water each
  year of service.
- Each district has a bulk meter at its inlet. Its reading is the district's system input. Bulk meters are recalibrated
  when a check shows drift.
- Non-revenue water is system input minus billed authorised consumption. It mixes real losses (leaks) and apparent
  losses (meter inaccuracy, billing data errors, unauthorised use).
""",
    "billing_cycles.md": """# Briefing: billing cycles

- Readers follow routes. The period between two reads runs from 27 to 35 days, depending on the route and staffing.
- The bill of a month is the consumption of the period that ended in that month, not of the calendar month.
- When the reader cannot reach a meter twice, the bill is an estimate: the average of the account's last three actual
  reads. Estimates do not follow the summer rise in use. The next actual read corrects the difference; the case data
  leave that correction out, so the read after an estimate bills its own period only.
- Bills are issued to the account holder. The billing system holds the name, mobile number, national ID and address.
""",
    "leak_repair.md": """# Briefing: leak repair

- A leak is reported by a customer or found by a crew. The dispatcher creates a job; a crew visits; the job is closed.
- From month 13 the repair target is: job closed within three days of creation.
- If the leak is still running after closure, the job is reopened and a second visit fixes it.
- From month 13 District D2 has active leak detection: crews with acoustic loggers search for leaks nobody reported. Those
  leaks are recorded with the source 'active_detection'.
""",
}

SHORT_NOTEBOOK = '''# Short analysis by the junior analyst: "Where is customer service worst?"
# cell 1
contacts = U.csv("contacts")
year2 = contacts[contacts.month >= 13]
# cell 2
by_district = year2.groupby("district").size().sort_values(ascending=False)
print(by_district)
# cell 3
print("District D4 has the most contacts, so it is where service is worst.")
print("Recommendation: move two agents to the District D4 queue.")
'''
SHORT_REFERENCE = {"question_fit": 1, "data_handling": 1, "method": 0, "inference": 0, "communication": 0,
                   "notes": {"question_fit": "Answers 'most contacts', not 'worst service'.",
                             "data_handling": "Counts contacts, but districts differ in how many accounts have meter-access problems.",
                             "method": "No rate per account and no measure of service such as repeat contacts.",
                             "inference": "Volume of contacts read as quality of service.",
                             "communication": "The text names District D4 as highest; the rerun shows District D5 (707) above District D4 (705)."}}

WEAK_NOTES = [
    {"id": "N1", "text": "The join looks off."},
    {"id": "N2", "text": "Chart is ugly, please fix."},
    {"id": "N3", "text": "Is this difference real?"},
    {"id": "N4", "text": "Use a better method."},
    {"id": "N5", "text": "Typo in the title: 'District D2' is spelt two ways."},
    {"id": "N6", "text": "Where is the norm of 15 from?"},
    {"id": "N7", "text": "What about the mains that were replaced?"},
    {"id": "N8", "text": "Wrong question?"},
]
NOTE_SEVERITY = {"N8": "critical", "N4": "critical", "N7": "critical", "N1": "major", "N6": "major", "N3": "major",
                 "N2": "minor", "N5": "minor"}

# ---------------------------------------------------------------------------------------------- the seeded-flaw review (Lab 3.2)
FLAWS = {
    "F1": {"area": "question_fit", "severity": "critical", "cell": "c4",
           "what": "Success is measured as leaks found, not as water lost"},
    "F2": {"area": "data_handling", "severity": "major", "cell": "c2",
           "what": "Repairs are joined on the district name, and 'District-D2' rows are dropped"},
    "F3": {"area": "method", "severity": "critical", "cell": "c3",
           "what": "Before-after in District D2 only, months 10 to 12 against 13 to 15, no comparison districts"},
    "F4": {"area": "inference", "severity": "major", "cell": "c5",
           "what": "A fall over three months each side is called significant with no interval"},
    "F5": {"area": "data_handling", "severity": "minor", "cell": "c1",
           "what": "Billed volume is not adjusted for billing-cycle length"},
    "F6": {"area": "communication", "severity": "minor", "cell": "c6",
           "what": "The chart's axis starts at 20%, which magnifies the fall"},
    "F7": {"area": "data_handling", "severity": "critical", "cell": "c1",
           "what": "Estimated reads are dropped from billed volume, which inflates non-revenue water"},
}


def variant_flaws(variant: int) -> list[str]:
    if variant == 0:
        return ["F1", "F2", "F3", "F6"]
    r = random.Random(SEED * 1000 + variant)
    crit = r.choice(["F1", "F3"])
    rest = r.sample([f for f in FLAWS if f != crit], 3)
    return sorted([crit] + rest)


# ---------------------------------------------------------------------------------------------- received analysis: mains (Lab 3.3)
WINDOW = (2022, 2026)  # five full years of burst records
MAINS_MATERIALS = [  # material, bursts per km-year before any replacement, spread between mains, count, years laid
    ("cast_iron", 0.42, 0.6, 200, (1968, 1989)),
    ("ductile_iron", 0.14, 2.0, 160, (1990, 2004)),
    ("pvc", 0.22, 4.0, 240, (2005, 2016)),
]
REPLACE_AFTER = 2  # the renewal rule: a main is replaced at the end of the year of its second burst in the window


def _poisson(rng: random.Random, lam: float) -> int:
    limit, k, prod = math.exp(-lam), 0, 1.0
    while True:
        prod *= rng.random()
        if prod <= limit:
            return k
        k += 1


def make_mains(rng: random.Random) -> tuple[list[dict], list[dict]]:
    """P9: the register keeps only the mains still in service; replaced mains move to a log with their bursts."""
    register, replaced, n = [], [], 0
    for material, rate, spread, count, laid in MAINS_MATERIALS:
        for _ in range(count):
            n += 1
            length = round(rng.uniform(0.4, 1.6), 2)
            frailty = rng.gammavariate(spread, 1 / spread)
            district = rng.choice([d for d, _, _ in DISTRICTS])
            laid_year = rng.randint(*laid)
            bursts, out_year = 0, None
            for year in range(WINDOW[0], WINDOW[1] + 1):
                bursts += _poisson(rng, rate * frailty * length)
                if bursts >= REPLACE_AFTER:
                    out_year = year
                    break
            row = {"main_id": f"M-{n:04d}", "district": district, "material": material, "laid_year": laid_year,
                   "length_km": length, "bursts_2022_2026": bursts}
            if out_year is None:
                register.append(row)
            else:
                replaced.append({**row, "replaced_year": out_year})
    return register, replaced


MAINS_ANALYSIS = """# Mains analysis by the network planning section (as handed over)

**Question.** Which material should the renewal budget for next year go to first?

```python
# cell m1
mains = pd.read_csv("mains_register.csv")          # the asset register: mains laid before 2022, in service today
# cell m2
mains["km_years"] = mains.length_km * 5            # five years, 2022 to 2026
rate = mains.groupby("material").bursts_2022_2026.sum() / mains.groupby("material").km_years.sum() * 100
print(rate.round(1))                               # bursts per 100 km a year
```

**Finding.** Cast-iron mains burst least: {ci} bursts per 100 km a year, against {pvc} for PVC and {di} for ductile
iron. All three are well below the usual norm of 15. Old cast iron has proved itself.

**Recommendation.** Renew PVC mains first; leave cast iron for later years.
"""
SELECTION_CLAIMS = [
    {"id": "S1", "claim": "Customers surveyed after their complaint was closed rate the service 4.6 out of 5, so service is good."},
    {"id": "S2", "claim": "Households that joined the voluntary water-saving programme used 14% less water than the others, so the programme saves 14%."},
    {"id": "S3", "claim": "Of the accounts still on the instalment plan after a year, 96% pay on time, so the plan makes customers reliable payers."},
    {"id": "S4", "claim": "All 2,400 accounts, closed ones included, were compared on billed volume before and after the tariff change."},
]
SELECTION_KEY = {"S1": "selection on the outcome", "S2": "self-selection", "S3": "survivorship", "S4": "no selection problem"}


def mains_reference(register: list[dict], replaced: list[dict]) -> dict:
    years = WINDOW[1] - WINDOW[0] + 1
    out = {"register_rows": len(register), "replaced_rows": len(replaced), "survivor_rate": {}, "cohort_rate": {},
           "replaced_share_pct": {}, "cohort_bursts": {}, "cohort_km_years": {}}
    for material, *_ in MAINS_MATERIALS:
        reg = [r for r in register if r["material"] == material]
        rep = [r for r in replaced if r["material"] == material]
        out["survivor_rate"][material] = round(100 * sum(r["bursts_2022_2026"] for r in reg) / sum(r["length_km"] * years for r in reg), 1)
        bursts = sum(r["bursts_2022_2026"] for r in reg + rep)
        km_years = sum(r["length_km"] * years for r in reg) + sum(r["length_km"] * (r["replaced_year"] - WINDOW[0] + 1) for r in rep)
        out["cohort_rate"][material] = round(100 * bursts / km_years, 1)
        out["cohort_bursts"][material] = bursts
        out["cohort_km_years"][material] = round(km_years, 1)
        out["replaced_share_pct"][material] = round(100 * len(rep) / (len(reg) + len(rep)), 1)
    out["claims_key"] = SELECTION_KEY
    return out


def proxy_reference(contacts: list[dict], repairs: list[dict]) -> dict:
    """Lab 2.2: does 'marked resolved' track the 30-day outcome, before and after the target?"""
    by_account: dict[str, list[dict]] = {}
    for c in sorted(contacts, key=lambda r: (r["account_id"], r["day"], r["contact_id"])):
        by_account.setdefault(c["account_id"], []).append(c)
    last_day = MONTHS * 30 - REPEAT_WINDOW_DAYS  # later contacts cannot show their 30-day outcome yet
    cells: dict[tuple, list[int]] = {}
    for rows in by_account.values():
        for a, b in zip(rows, rows[1:] + [None]):
            if a["day"] > last_day:
                continue
            repeat = b is not None and b["day"] - a["day"] <= REPEAT_WINDOW_DAYS
            key = ("after" if a["month"] >= TARGET_MONTH else "before", a["marked_resolved"])
            cells.setdefault(key, []).append(int(repeat))
    ref = {"repeat30_pct": {}, "marked_pct": {}, "settled_pct": {}, "scored_contacts": {}}
    for period in ("before", "after"):
        r0, r1 = cells[(period, 0)], cells[(period, 1)]
        ref["repeat30_pct"][period] = {"marked": round(100 * sum(r1) / len(r1), 1), "not_marked": round(100 * sum(r0) / len(r0), 1)}
        ref["marked_pct"][period] = round(100 * len(r1) / (len(r0) + len(r1)), 1)
        ref["settled_pct"][period] = round(100 * (1 - (sum(r0) + sum(r1)) / (len(r0) + len(r1))), 1)
        ref["scored_contacts"][period] = len(r0) + len(r1)

    def corr(xs, ys):
        mx, my = sum(xs) / len(xs), sum(ys) / len(ys)
        sxy = sum((x - mx) * (y - my) for x, y in zip(xs, ys))
        return sxy / math.sqrt(sum((x - mx) ** 2 for x in xs) * sum((y - my) ** 2 for y in ys))

    ref["repair_corr"] = {}
    for period, cond in (("before", lambda m: m < TARGET_MONTH), ("after", lambda m: m >= TARGET_MONTH)):
        rr = [r for r in repairs if cond(r["month"])]
        ref["repair_corr"][period] = round(corr([r["closed_day"] - r["job_created_day"] for r in rr],
                                                [r["final_fix_day"] - r["reported_day"] for r in rr]), 2)
    return ref


# ---------------------------------------------------------------------------------------------- capstone: a municipality's permits backlog
def make_permits(rng: random.Random) -> list[dict]:
    rows = []
    kinds = [("new_building", 0.45), ("extension", 0.30), ("fit_out", 0.25)]
    for i in range(3600):
        week = rng.randint(1, 52)
        kind = rng.choices([k for k, _ in kinds], [w for _, w in kinds])[0]
        complete = rng.random() < (0.55 if week >= 27 else 0.75)  # the online form from week 27 lets incomplete files in
        review_days = rng.randint(5, 20) + (8 if week >= 27 else 0) + (6 if kind == "new_building" else 0)
        returns = 0 if complete else rng.choice([1, 1, 2])
        submitted = (week - 1) * 7 + rng.randint(0, 6)
        decided = submitted + review_days + returns * rng.randint(6, 14)
        status = "decided" if decided <= 364 else "open"
        rows.append({"application": f"P-{i + 1:05d}", "week": week, "kind": kind, "channel": "online" if week >= 27 else "counter",
                     "complete_on_submission": int(complete), "returns_for_missing_documents": returns,
                     "submitted_day": submitted, "decided_day": decided if status == "decided" else "", "status": status})
    return rows


CAP_BRIEF = """# Capstone brief: the building permits department of a municipality

The director of permits wrote:

> "The backlog of building permits has doubled since we moved applications online. The council wants a plan. Should we hire
> six more plan reviewers? Tell me what to do."

The head of the plan-review section adds that many online applications arrive without the documents the
reviewers need, and that files are returned to applicants, sometimes twice.

Your materials: `permits.csv` (3,600 synthetic applications of one year), `inventory.json` (what data exist, who holds
them, how long they take), and `review/backlog_analysis.py`, an analysis by a colleague.
All data is synthetic.

You hand in (a public GitHub repository): the framing card, an analysis plan of at most two pages, and review notes on
the supplied analysis ranked by consequence. You present for eight minutes; during the talk the sponsor changes one
constraint, and you defend your recommendation for ten minutes.
"""
CAP_INVENTORY = {
    "deadline_business_days": 10,
    "datasets": [
        {"id": "permits", "name": "Permit applications and decisions", "holder": "The municipality", "classification": "Restricted",
         "access_business_days": 1, "personal_data": ["applicant name", "national ID", "plot address"], "file": "permits.csv"},
        {"id": "reviewer_rota", "name": "Plan reviewers' rota and leave", "holder": "The municipality", "classification": "Restricted",
         "access_business_days": 3, "personal_data": ["employee names"], "file": None},
        {"id": "civil_defence", "name": "Civil-defence approvals", "holder": "another government entity", "classification": "Restricted",
         "external": True, "sharing_assess_business_days": 10, "sharing_deliver_business_days": 5, "personal_data": [], "file": None},
    ],
}
CAP_ANALYSIS = '''# Backlog analysis by a colleague (as handed over)
# cell b1
permits = pd.read_csv("permits.csv")
# cell b2
permits["days_to_decision"] = permits.decided_day - permits.submitted_day
# cell b3
by_half = permits.groupby(permits.week >= 27)["days_to_decision"].mean()
print(by_half)
# cell b4
print("Decisions take longer since week 27 because reviewers are too few: hire six reviewers.")
'''
CAP_PRACTICE_CHANGE = """# A practice constraint change (the one used in the defence is different and unseen)

"The council has frozen hiring for this year. Whatever you recommend must work with the reviewers we have."
"""


# ---------------------------------------------------------------------------------------------- reference results
REF_INTERVIEW = {
    "map": {"decides": ["Customer service operations manager, with the director for the call-centre contract"],
            "uses": ["Contact-centre team leaders", "The outsourced call-centre supplier"],
            "affected": ["Customers who call again", "Agents whose bonus depends on the target"]},
    "questions": [
        "What decision do you need to take about repeat complaints, and by when?",
        "How do you count a repeat contact today: how do you know it is the same customer?",
        "What evidence would convince you that a change worked, and what would you not trust?",
        "Which targets or incentives do the agents work under at the moment?",
        "What has changed in the contact centre in the last year that might matter?",
        "Which data about calls can we use, and what about the call recordings and personal data?",
    ],
    "record": {
        "decision": "Whether to change the terms of the outsourced call-centre contract, renewed in four weeks",
        "constraints": ["Decision needed within four weeks", "First-contact target counts towards bonuses since month 13",
                        "Contacts are linked by mobile number", "Recordings need the data protection officer's review"],
        "acceptable_evidence": ["Repeat contacts within seven days"],
        "heard": ["The call script was shortened in month 13"],
        "assumed": ["That repeat contacts rose after month 13: not yet checked"],
    },
}
REF_NOTES = [
    {"id": "N8", "problem": "Cell c4 measures success as leaks found, which rose 3.4 times, not as water lost",
     "consequence": "The recommendation to buy loggers rests on activity; measured on water, the effect is 2.3 points and the decision is not to buy",
     "fix": "Report the change in non-revenue water against the other districts as the headline, and leaks found as context"},
    {"id": "N4", "problem": "Cell c3 compares District D2's months 10 to 12 with 13 to 15, with no comparison districts",
     "consequence": "The bulk-meter drift and regression to the mean add about 1.8 points, enough to cross the 3-point rule and reverse the decision",
     "fix": "Use months 1 to 9 against 15 to 24, bills rescaled to 30 days, against the other districts without District D3"},
    {"id": "N7", "problem": "Cell m2 of the mains analysis reads the register only, so the mains replaced after two bursts are missing",
     "consequence": "Cast iron looks the soundest material; with the replaced mains counted it bursts most, so it moves from last to first in the renewal decision",
     "fix": "Rebuild the cohort from the register and the replacement log, and divide bursts by km-years in service"},
    {"id": "N6", "problem": "The mains analysis calls 15 bursts per 100 km a year the usual norm, with no source",
     "consequence": "A number nobody can verify is used to call cast iron sound, and the renewal decision would rest on it",
     "fix": "Remove the norm, or replace it with a sourced figure and its reference"},
    {"id": "N1", "problem": "Cell c2 joins repairs on the district name, and rows spelt 'District-D2' are dropped",
     "consequence": "About a third of District D2's repairs vanish from the leaks-found count, so any count-based claim is wrong",
     "fix": "Normalise the spelling or join on a district code, and assert the row count before and after the join"},
    {"id": "N3", "problem": "The mains analysis states the gap between materials as a fact, with no interval and no count of bursts",
     "consequence": "The reader cannot tell a real gap from chance in a few hundred bursts, so the claim looks more certain than it is",
     "fix": "Report the bursts and km-years behind each rate and an interval for each, and say what they mean for the order"},
    {"id": "N2", "problem": "The chart in cell c6 starts its axis at 20%, which makes a small fall look steep",
     "consequence": "The picture overstates the change for readers who look at the chart rather than the number in the text",
     "fix": "Start the axis at zero, or mark the axis break clearly and print the change on the chart"},
    {"id": "N5", "problem": "The repairs export spells the district as both 'District-D2' and 'District D2'",
     "consequence": "Cosmetic in the report itself, but it is the cause of the dropped rows of note N1",
     "fix": "Ask the export owner to use one spelling, and keep the join on the district code"},
]

REF_SCOPED = {
    "question": "Have bursts in District D1 become more frequent over 24 months, and do they follow summer temperatures, "
                "enough to justify a mains-renewal study next year?",
    "kind": "descriptive", "datasets": ["repair_orders", "weather"],
    "left_unanswered": "Whether road works or pipe age cause the bursts",
    "request_now": ["Road-works permits through a data-sharing request", "Pipe-network extract through the security approval"],
}


def references(accounts, reads, supply, repairs, contacts) -> dict:
    """Results the labs compute, written so that a cell after a skipped exercise can still run."""
    ref = {}
    billed = {}
    est = {}
    for r in reads:
        k = (r["district"], r["month"])
        billed[k] = billed.get(k, 0.0) + r["billed_m3"]
        est.setdefault(r["district"], [0, 0])
        est[r["district"]][0] += r["read_type"] == "estimated"
        est[r["district"]][1] += 1
    nrw = {}
    for s in supply:
        k = (s["district"], s["month"])
        nrw[k] = 100 * (s["system_input_m3"] - billed[k]) / s["system_input_m3"]
    ref["nrw_last12"] = {d: round(sum(nrw[(d, m)] for m in range(13, 25)) / 12, 1) for d, _, _ in DISTRICTS}
    ref["estimated_share"] = {d: round(100 * a / b, 1) for d, (a, b) in est.items()}
    ref["nrw_by_month"] = {d: [round(nrw[(d, m)], 2) for m in range(1, 25)] for d, _, _ in DISTRICTS}

    def med(xs):
        xs = sorted(xs)
        n = len(xs)
        return xs[n // 2] if n % 2 else (xs[n // 2 - 1] + xs[n // 2]) / 2

    pre = [r for r in repairs if r["month"] < TARGET_MONTH]
    post = [r for r in repairs if r["month"] >= TARGET_MONTH]
    ref["repair"] = {
        "median_close_before": med([r["closed_day"] - r["job_created_day"] for r in pre]),
        "median_close_after": med([r["closed_day"] - r["job_created_day"] for r in post]),
        "reopen_before": round(100 * sum(r["reopened"] for r in pre) / len(pre), 1),
        "reopen_after": round(100 * sum(r["reopened"] for r in post) / len(post), 1),
        "median_report_to_fix_before": med([r["final_fix_day"] - r["reported_day"] for r in pre]),
        "median_report_to_fix_after": med([r["final_fix_day"] - r["reported_day"] for r in post]),
    }
    return ref


def main():
    rng = random.Random(SEED)
    accounts = make_accounts(rng)
    cyc = cycle_days(rng)
    reads, true_use = make_reads(rng, accounts, cyc)
    supply = make_supply(rng, true_use)
    repairs = make_repairs(rng)
    contacts = make_contacts(rng, accounts)

    write_csv(DATA / "accounts.csv", [{k: v for k, v in a.items() if not k.startswith("_")} for a in accounts])
    write_csv(DATA / "reads.csv", reads)
    write_csv(DATA / "supply.csv", supply)
    write_csv(DATA / "repairs.csv", repairs)
    write_csv(DATA / "contacts.csv", contacts)
    write_json(DATA / "requests.json", REQUESTS)
    write_json(DATA / "roles.json", ROLES)
    write_json(DATA / "inventory.json", INVENTORY)
    write_json(DATA / "card_1_4.json", CARD_14)
    write_json(DATA / "card_2_3.json", CARD_23)
    write_json(DATA / "threats.json", THREATS)
    write_json(DATA / "card_2_2.json", CARD_22)
    write_json(DATA / "weak_notes.json", WEAK_NOTES)
    write_text(DATA / "plans" / "plan_A.md", PLAN_A)
    write_text(DATA / "plans" / "plan_B.md", PLAN_B)
    for name, text in BRIEFING.items():
        write_text(DATA / "briefing" / name, text)
    write_text(DATA / "review" / "short_complaints.py", SHORT_NOTEBOOK)
    register, replaced = make_mains(random.Random(SEED + 33))
    write_csv(DATA / "review" / "mains_register.csv", register)
    write_csv(DATA / "review" / "mains_replaced.csv", replaced)
    write_json(DATA / "review" / "selection_claims.json", SELECTION_CLAIMS)
    write_json(DATA / "review" / "flaws.json", {k: {"area": v["area"], "cell": v["cell"]} for k, v in FLAWS.items()})
    # Lab 3.2: a hash of each variant's flaw set, so a participant can check flags without seeing the key
    write_json(DATA / "review" / "variant_hashes.json",
               {str(v): digest("ds310", v, ",".join(variant_flaws(v))) for v in range(0, 41)})

    ref = references(accounts, reads, supply, repairs, contacts)
    R = DATA / "reference"
    write_json(R / "numbers.json", ref)
    write_json(R / "proxy.json", proxy_reference(contacts, repairs))
    mains_ref = mains_reference(register, replaced)
    write_json(R / "selection.json", mains_ref)
    sr = mains_ref["survivor_rate"]
    write_text(DATA / "review" / "mains_analysis.md",
               MAINS_ANALYSIS.replace("{ci}", str(sr["cast_iron"])).replace("{pvc}", str(sr["pvc"])).replace("{di}", str(sr["ductile_iron"])))
    write_json(R / "classify.json", {"key": CLASSIFY_KEY, "after_change": CLASSIFY_AFTER})
    write_json(R / "plan_threats.json", PLAN_KEYS)
    write_json(R / "short_scores.json", SHORT_REFERENCE)
    write_json(R / "note_severity.json", NOTE_SEVERITY)
    write_json(R / "card_2_3.json", CARD_23)
    write_json(R / "interview.json", REF_INTERVIEW)
    write_json(R / "scoped.json", REF_SCOPED)
    write_json(R / "review_notes.json", REF_NOTES)

    write_text(CAP.parent / "BRIEF.md", CAP_BRIEF)
    write_csv(CAP / "permits.csv", make_permits(random.Random(SEED + 1)))
    write_json(CAP / "inventory.json", CAP_INVENTORY)
    write_text(CAP / "review" / "backlog_analysis.py", CAP_ANALYSIS)
    write_text(CAP / "practice_constraint_change.md", CAP_PRACTICE_CHANGE)

    # the key of Lab 3.2's practice variants (public; the capstone variants are kept outside the repository)
    sol = ROOT / "solutions"
    sol.mkdir(exist_ok=True)
    write_json(sol / "flaw_variants.json", {"flaws": FLAWS, "variants": {str(v): variant_flaws(v) for v in range(0, 41)}})
    print("wrote", sum(1 for _ in DATA.rglob("*") if _.is_file()), "files in data/ and the capstone data")
    print("NRW last 12 months by district:", ref["nrw_last12"])
    print("estimated share:", ref["estimated_share"])
    print("repair:", ref["repair"])
    print("proxy:", proxy_reference(contacts, repairs))
    print("mains:", {k: mains_ref[k] for k in ("survivor_rate", "cohort_rate", "replaced_share_pct", "register_rows", "replaced_rows")})


if __name__ == "__main__":
    main()
