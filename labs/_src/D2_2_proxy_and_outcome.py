# /// script
# requires-python = ">=3.11"
# dependencies = ["pandas>=2.2"]
# ///

# %% [markdown]
# # Lab 2.2 · Does the proxy track the outcome?
#
# Day 2 · Session 2 (Proxies and the outcome that matters) · 25 min.
#
# The customer service operations manager must decide, in four weeks, whether to keep the first-contact target in the
# call-centre contract. A colleague drafted the framing card, and it names first-contact resolution as the outcome. That
# number is a proxy: an agent marks a call resolved at the end of the call, long before anyone knows whether the customer
# must call again. You test whether the proxy tracked the outcome before the target, whether it still does after, do
# the same for repair time, and rewrite the card around the outcome.
#
# **AI policy: AI-tutor.** A tutor may question your card; it does not write it.
#
# **Reference state.** `data/card_2_2.json`, `data/contacts.csv`, `data/repairs.csv`. Nothing from another lab.
#
# **Tasks**
# - [ ] 1 · Read the draft card: which line is a proxy? (3')
# - [ ] 2 · Before the target: does the proxy predict the 30-day outcome? (6')
# - [ ] 3 · After the target: the proxy against the outcome (6')
# - [ ] 4 · Repair time against the customer's wait (5')
# - [ ] 5 · Rewrite the card: outcome, proxy, check and guardrail (5')
# - [ ] ✱ Stretch · A guardrail for estimated bills inside non-revenue water

# %%
import os, sys, subprocess
from pathlib import Path

IN_COLAB = "google.colab" in sys.modules
if IN_COLAB:
    REPO_URL = "https://github.com/SDAIAAcademy/ds-310.git"
    if not Path("/content/ds-310").exists():
        subprocess.run(["git", "clone", "-q", REPO_URL, "/content/ds-310"], check=True)
    os.chdir("/content/ds-310/labs")
    subprocess.run([sys.executable, "-m", "pip", "install", "-q", "-r", "requirements-colab.txt"], check=True)
else:
    while not Path("water.py").exists() and Path.cwd() != Path.cwd().parent:
        os.chdir("..")  # solutions/ notebooks run from labs/
sys.path.insert(0, os.getcwd())

import json
import pandas as pd
import water as U

WINDOW = 30  # days: the outcome is "no further contact from the same account within 30 days"
REF = U.reference("proxy")

# %% [markdown]
# ## 1 · The draft card (3')
#
# Read the card. The checker of Day 1 finds no gap in it: every field is filled and the rule has a number. Look at the
# estimand's variable and the decision rule. What does the manager actually want to be true for the customer?

# %%
card = U.js("card_2_2")
print(json.dumps(card, indent=1, ensure_ascii=False))
print("gaps the Day 1 checker finds:", U.card_gaps(card) or "none")

# %% [markdown]
# 🔍 A card can be complete and still frame the wrong number. "Marked resolved" is the agent's judgement at the end of
# the call. The outcome is whether the customer had to contact the water utility (the case organisation) again.

# %% [markdown]
# ## 2 · Before the target: does the proxy predict the outcome? (6')
#
# ✏️ **Exercise** · Return one row per period (`before`: months 1 to 12, `after`: 13 to 24) and value of
# `marked_resolved` (0 or 1), with the share of contacts followed by another contact from the same account within 30
# days, in percent (`repeat30_pct`), and the number of contacts (`contacts`). Sort by account and day and look at the
# next contact of the same account. Leave out contacts in the last 30 days of month 24: their outcome is not known yet.

# %%
contacts = U.csv("contacts")


def outcome_table(df: pd.DataFrame, window: int = WINDOW) -> pd.DataFrame:
    # BEGIN SOLUTION
    d = df.sort_values(["account_id", "day", "contact_id"]).copy()
    d["next_day"] = d.groupby("account_id").day.shift(-1)
    d["repeat"] = (d.next_day - d.day) <= window
    d = d[d.day <= df.month.max() * 30 - window]
    d["period"] = (d.month >= U.TARGET_MONTH).map({False: "before", True: "after"})
    out = d.groupby(["period", "marked_resolved"]).agg(repeat30_pct=("repeat", "mean"), contacts=("repeat", "size"))
    out["repeat30_pct"] = (100 * out.repeat30_pct).round(1)
    return out.loc[["before", "after"]]
    # END SOLUTION


# %%
try:
    ot = outcome_table(contacts)
except NotImplementedError:
    R = REF["repeat30_pct"]
    ot = pd.DataFrame({"repeat30_pct": [R["before"]["not_marked"], R["before"]["marked"], R["after"]["not_marked"], R["after"]["marked"]]},
                      index=pd.MultiIndex.from_tuples([("before", 0), ("before", 1), ("after", 0), ("after", 1)],
                                                      names=["period", "marked_resolved"]))
print(ot)
gap_before = ot.loc[("before", 0), "repeat30_pct"] - ot.loc[("before", 1), "repeat30_pct"]
print(f"\nbefore the target, a call marked resolved was followed by another within 30 days {gap_before:.1f} points less often")
U.check(abs(ot.loc[("before", 1), "repeat30_pct"] - REF["repeat30_pct"]["before"]["marked"]) < 0.2, "the 30-day outcome is computed as the reference")
U.check(gap_before > 50, "before the target, the proxy separated settled contacts from unsettled ones well")

# %% [markdown]
# 🔍 In year 1 nobody was paid for marking calls resolved, and the mark told you a lot about the outcome. That is the
# evidence that once earned the proxy its place.

# %% [markdown]
# ## 3 · After the target: the proxy against the outcome (6')
#
# ✏️ **Exercise** · Per period, return the share of contacts marked resolved (`marked_pct`, the proxy) and the share
# of contacts with no further contact within 30 days (`settled_pct`, the outcome), both in percent, from the same
# contacts as task 2.

# %%
def proxy_vs_outcome(ot: pd.DataFrame) -> pd.DataFrame:
    # BEGIN SOLUTION
    if "contacts" not in ot:
        raise NotImplementedError
    rows = {}
    for period in ["before", "after"]:
        part = ot.loc[period]
        n = part.contacts.sum()
        rows[period] = {"marked_pct": round(100 * part.loc[1, "contacts"] / n, 1),
                        "settled_pct": round(100 - (part.repeat30_pct * part.contacts).sum() / n, 1)}
    return pd.DataFrame(rows).T
    # END SOLUTION


# %%
try:
    po = proxy_vs_outcome(ot)
except NotImplementedError:
    po = pd.DataFrame({"marked_pct": REF["marked_pct"], "settled_pct": REF["settled_pct"]}).loc[["before", "after"]]
print(po)
U.check(po.loc["after", "marked_pct"] > po.loc["before", "marked_pct"] + 10, "the proxy rose by more than 10 points")
U.check(po.loc["after", "settled_pct"] < po.loc["before", "settled_pct"], "the outcome did not rise with it: it fell")
gap_after = ot.loc[("after", 0), "repeat30_pct"] - ot.loc[("after", 1), "repeat30_pct"]
print(f"the proxy's separation fell from {gap_before:.1f} to {gap_after:.1f} points: a 'resolved' mark now means less")

# %% [markdown]
# 🔍 Two causes are in play from month 13: the target, and a shorter call script. Either can lower the outcome, which
# is why Session 4 calls this a history threat. For the card, it is enough that the proxy no longer tells you the outcome.

# %% [markdown]
# ## 4 · Repair time against the customer's wait (5')
#
# ✏️ **Exercise** · For each period, return the correlation between days from job creation to job closed (the target)
# and days from the customer's report to the final fix (what the customer lives with), one row per repair job.

# %%
repairs = U.csv("repairs")


def repair_link(df: pd.DataFrame) -> dict:
    # BEGIN SOLUTION
    d = df.assign(close=df.closed_day - df.job_created_day, wait=df.final_fix_day - df.reported_day)
    return {p: round(float(g.close.corr(g.wait)), 2)
            for p, g in d.groupby((d.month >= U.TARGET_MONTH).map({False: "before", True: "after"}))}
    # END SOLUTION


# %%
try:
    link = repair_link(repairs)
except NotImplementedError:
    link = REF["repair_corr"]
print("correlation of repair time with the customer's wait:", link)
U.check(link["before"] > 0.5 and link["after"] < 0.4, "repair time tracked the wait before the target and lost the link after")

# %% [markdown]
# ## 5 · Rewrite the card (5')
#
# ✏️ **Exercise** · Rewrite the card so that its variable and its rule are the **outcome**. Add a `proxy` entry with
# four short fields: the proxy, the check that showed how far it tracks the outcome (with numbers), its limit, and one
# guardrail that worsens when the proxy is gamed.

# %%
def revised_card() -> dict:
    # BEGIN SOLUTION
    c = json.loads(json.dumps(card))
    c["estimand"]["variable"] = "Share of contacts with no further contact from the same account within 30 days"
    c["estimand"]["intercurrent"] = "The shorter call script of month 13; contacts in the last 30 days are not yet scored"
    c["decision_rule"] = ("Keep the target only if at least 70% of contacts have no further contact within 30 days, "
                          "the year-1 level; otherwise drop it or add the guardrail to the contract")
    c["proxy"] = {
        "proxy": "First-contact resolution, the share of contacts marked resolved",
        "check": f"Year 1: repeats within 30 days {ot.loc[('before', 1), 'repeat30_pct']}% after a resolved mark "
                 f"against {ot.loc[('before', 0), 'repeat30_pct']}% without; year 2: {ot.loc[('after', 1), 'repeat30_pct']}%",
        "limit": "Since the target counts in the bonus, a resolved mark predicts the outcome much less well",
        "guardrail": "Contacts followed by another from the same account within 30 days, reported by the supplier monthly",
    }
    return c
    # END SOLUTION


# %%
try:
    new_card = revised_card()
except NotImplementedError:
    new_card = json.loads(json.dumps(card))
    new_card["estimand"]["variable"] = "Share of contacts with no further contact from the same account within 30 days"
    new_card["decision_rule"] = "Keep the target only if at least 70% of contacts have no further contact within 30 days"
    new_card["proxy"] = {"proxy": "(reference)", "check": "12.1% against 78.2% in year 1", "limit": "(reference)",
                         "guardrail": "Contacts followed by another within 30 days"}
U.check(not U.card_gaps(new_card), "the revised card still passes the Day 1 checker")
U.check("30 days" in new_card["estimand"]["variable"] and "marked" not in new_card["estimand"]["variable"].lower(),
        "the variable is the outcome, not the proxy")
U.check(all(new_card.get("proxy", {}).get(k) for k in ["proxy", "check", "limit", "guardrail"]), "the card names the proxy, its check, its limit and a guardrail")
U.check(any(ch.isdigit() for ch in new_card["proxy"]["check"]), "the proxy's check is stated in numbers")
md = U.card_markdown(new_card, "Framing card: the first-contact target in the call-centre contract")
md += "\n**Proxy and its check**\n" + "\n".join(f"- {k}: {v}" for k, v in new_card["proxy"].items()) + "\n"
U.save("card_2_2.md", md)
print(U.tutor(md, "does this card measure the outcome or the proxy?"))

# %% [markdown]
# ## ✱ Stretch · A guardrail for estimated bills
#
# Non-revenue water is the outcome for leak work, and it is known only months later. District D4 could lower it on paper
# by estimating bills generously. Which second number would show it?

# %%
def estimate_guardrail() -> dict:
    # BEGIN SOLUTION
    r = U.csv("reads")
    share = 100 * (r.read_type == "estimated").groupby([r.district, r.month > 12]).mean().unstack()
    return {"metric": "Share of bills estimated, by district, %", "guards": "non-revenue water",
            "d4_year1": round(float(share.loc["D4", False]), 1), "d4_year2": round(float(share.loc["D4", True]), 1)}
    # END SOLUTION


try:
    print(estimate_guardrail())
except NotImplementedError:
    print("stretch not done")

# %% [markdown]
# ## Checkpoint
#
# 1. The draft card passed the Day 1 checker. Why was it still the wrong card?
#    <details><summary>Answer</summary>Its variable and rule were a proxy, the agent's mark at the end of the call. The
#    decision is about customers who must call again, so the card must measure that, and use the mark only as a
#    proxy with a stated check.</details>
# 2. What earned "marked resolved" its place before month 13?
#    <details><summary>Answer</summary>Past data: a resolved mark was followed by another contact within 30 days far less
#    often (about 12% against 78%). The proxy tracked the outcome while nobody was paid for it.</details>
# 3. Why does a long-term outcome need a date in the card?
#    <details><summary>Answer</summary>It is known only later: contacts of the last 30 days cannot be scored yet, and
#    water lost needs months. The card says when the outcome will be measured and what is watched until then.</details>
#
# **Carry forward.** `out/card_2_2.md`. Lab 2.3 starts from the supplied card `data/card_2_3.json`.
