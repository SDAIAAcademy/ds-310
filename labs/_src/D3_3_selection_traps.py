# /// script
# requires-python = ">=3.11"
# dependencies = ["pandas>=2.2"]
# ///

# %% [markdown]
# # Lab 3.3 · The mains that left the register
#
# Day 3 · Session 3 (Survivorship and selection traps) · 25 min.
#
# The network planning section sends an analysis: cast-iron mains burst least, so next year's renewal budget should go to
# PVC first. The analysis reads the asset register, which lists the mains still in service. Mains that burst twice in
# the five years were replaced and moved to a separate log. You rerun the analysis, rebuild the full set of mains that
# were in the ground at the start, recompute the burst rates, name the selection in four more received claims, and write
# the review note.
#
# **AI policy: AI-tutor.** A tutor may question your note; it does not review the analysis for you.
#
# **Reference state.** `data/review/mains_analysis.md`, `data/review/mains_register.csv`, `data/review/mains_replaced.csv`,
# `data/review/selection_claims.json`. Nothing from another lab.
#
# **Tasks**
# - [ ] 1 · Read the received analysis and its claim (3')
# - [ ] 2 · Rerun it on the register (4')
# - [ ] 3 · Rebuild the cohort with the replacement log (8')
# - [ ] 4 · Recompute the rates and compare the order (4')
# - [ ] 5 · Name the selection in four received claims (3')
# - [ ] 6 · Write the review note (3')
# - [ ] ✱ Stretch · An interval for each rate: does the new order survive the noise?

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

import math
import pandas as pd
import water as U

FIRST, LAST = 2022, 2026  # the five years of burst records
REF = U.reference("selection")

# %% [markdown]
# ## 1 · The received analysis (3')
#
# Read it as a reviewer: which rows did it start from, and who could be missing from them?

# %%
print(U.text("review/mains_analysis.md"))

# %% [markdown]
# ## 2 · Rerun it on the register (4')
#
# ✏️ **Exercise** · Return the bursts per 100 km a year by material, computed as the analysis does: bursts in the
# register divided by length times five years.

# %%
register = U.csv("review/mains_register")


def received_rates(reg: pd.DataFrame) -> pd.Series:
    # BEGIN SOLUTION
    g = reg.assign(km_years=reg.length_km * (LAST - FIRST + 1)).groupby("material")
    return (100 * g.bursts_2022_2026.sum() / g.km_years.sum()).round(1)
    # END SOLUTION


# %%
try:
    received = received_rates(register)
except NotImplementedError:
    received = pd.Series(REF["survivor_rate"])
print(received)
U.check(abs(received["cast_iron"] - REF["survivor_rate"]["cast_iron"]) < 0.05, "the rerun reproduces the analysis's figure for cast iron")
U.check(received.idxmin() == "cast_iron", "on the register alone, cast iron looks the soundest")

# %% [markdown]
# 🔍 The rerun matches. A rerun shows that the numbers come from the code; it cannot show that the right rows went in.

# %% [markdown]
# ## 3 · Rebuild the cohort (8')
#
# ✏️ **Exercise** · Put the register and the replacement log together: every main that was in the ground at the start
# of 2022. Add `km_years`, the kilometre-years each main was in service in the window: five years for a main still in
# the register; for a replaced main, the years from 2022 to its `replaced_year`, counted in full (it was replaced at the
# end of that year).

# %%
replaced = U.csv("review/mains_replaced")


def cohort(reg: pd.DataFrame, rep: pd.DataFrame) -> pd.DataFrame:
    # BEGIN SOLUTION
    a = reg.assign(replaced_year=pd.NA, km_years=reg.length_km * (LAST - FIRST + 1))
    b = rep.assign(km_years=rep.length_km * (rep.replaced_year - FIRST + 1))
    return pd.concat([a, b], ignore_index=True)
    # END SOLUTION


# %%
try:
    full = cohort(register, replaced)
except NotImplementedError:
    full = pd.concat([register.assign(km_years=register.length_km * 5),
                      replaced.assign(km_years=replaced.length_km * (replaced.replaced_year - FIRST + 1))], ignore_index=True)
print(full.groupby("material").agg(mains=("main_id", "size"), bursts=("bursts_2022_2026", "sum"), km_years=("km_years", "sum")).round(1))
U.check(len(full) == REF["register_rows"] + REF["replaced_rows"], "every main of the cohort is there once")
U.check(full.main_id.is_unique, "no main is counted twice")
shares = (100 * replaced.groupby("material").size() / full.groupby("material").size()).round(1)
print("\nshare of mains replaced in the window, %:", shares.to_dict())

# %% [markdown]
# ## 4 · Recompute the rates and compare the order (4')
#
# ✏️ **Exercise** · Return bursts per 100 km a year by material for the whole cohort: bursts divided by kilometre-years.

# %%
def cohort_rates(df: pd.DataFrame) -> pd.Series:
    # BEGIN SOLUTION
    g = df.groupby("material")
    return (100 * g.bursts_2022_2026.sum() / g.km_years.sum()).round(1)
    # END SOLUTION


# %%
try:
    rates = cohort_rates(full)
except NotImplementedError:
    rates = pd.Series(REF["cohort_rate"])
table = pd.DataFrame({"register only": received, "whole cohort": rates})
print(table)
U.check(abs(rates["cast_iron"] - REF["cohort_rate"]["cast_iron"]) < 0.05, "the cohort rate for cast iron matches the reference")
U.check(rates.idxmax() == "cast_iron", "counted with the replaced mains, cast iron bursts most")
print(f"\nCast iron: {received['cast_iron']} on the register, {rates['cast_iron']} on the cohort: "
      f"{rates['cast_iron'] / received['cast_iron']:.1f} times the received figure. It moves from last to first in the renewal order.")

# %% [markdown]
# 🔍 The register is a list of survivors. The rule that removed mains (two bursts) is the outcome the analysis measures,
# so the survivors are the mains that burst least. That is survivorship: the selection happened before the data
# reached you.

# %% [markdown]
# ## 5 · Name the selection in four received claims (3')
#
# ✏️ **Exercise** · Give each claim one label: `survivorship` (units removed by the outcome before the data were
# drawn), `self-selection` (units chose to be in the group compared), `selection on the outcome` (only units with a
# given result were measured) or `no selection problem`.

# %%
claims = U.js("review/selection_claims")
for c in claims:
    print(c["id"], c["claim"])
LABELS = ["survivorship", "self-selection", "selection on the outcome", "no selection problem"]


def claim_labels() -> dict:
    # BEGIN SOLUTION
    return {"S1": "selection on the outcome", "S2": "self-selection", "S3": "survivorship", "S4": "no selection problem"}
    # END SOLUTION


# %%
try:
    labels = claim_labels()
except NotImplementedError:
    labels = REF["claims_key"]
U.check(all(v in LABELS for v in labels.values()), "every label is one of the four")
right = sum(labels.get(k) == v for k, v in REF["claims_key"].items())
print(f"{right} of 4 match the trainer's key")
U.check(right >= 3, "at least three of four claims labelled as the key")

# %% [markdown]
# ## 6 · The review note (3')
#
# ✏️ **Exercise** · One note in the three parts of Session 4: the problem (where, exactly), the consequence for the
# renewal decision (with your numbers), the fix.

# %%
def review_note() -> dict:
    # BEGIN SOLUTION
    return {"id": "M1",
            "problem": "Cell m2 reads the register only, so the mains replaced after two bursts in 2022 to 2026 are missing",
            "consequence": (f"Cast iron looks soundest at {received['cast_iron']} bursts per 100 km a year; with the replaced mains "
                            f"it is {rates['cast_iron']}, the highest, so it moves from last to first in the renewal order"),
            "fix": "Rebuild the cohort from the register and the replacement log, divide bursts by km-years, and rank the materials again with an interval for each"}
    # END SOLUTION


# %%
try:
    note = review_note()
except NotImplementedError:
    note = {"id": "M1", "problem": "The analysis reads the register only and misses the replaced mains",
            "consequence": "The renewal decision changes: cast iron moves from last to first once the replaced mains are counted",
            "fix": "Rebuild the cohort from the register and the replacement log before ranking materials"}
print(U.note_problems(note) or "the note has a full problem, consequence and fix")
U.check(not U.note_problems(note), "the note can be acted on")
U.save("review_mains.md", f"# Review note: the mains analysis\n\n**{note['problem']}.** {note['consequence']}. *Fix:* {note['fix']}.\n")
print(U.tutor(f"{note['problem']}. {note['consequence']}. Fix: {note['fix']}", "would the author know which rows were missing?"))

# %% [markdown]
# ## ✱ Stretch · An interval for each rate
#
# Treat each material's bursts as a count with Poisson noise: an approximate 95% interval is the rate plus or minus
# 1.96 times the square root of the bursts, divided by the kilometre-years (times 100). Does cast iron stay above PVC?

# %%
def rate_intervals(df: pd.DataFrame) -> pd.DataFrame:
    # BEGIN SOLUTION
    g = df.groupby("material").agg(bursts=("bursts_2022_2026", "sum"), km_years=("km_years", "sum"))
    g["rate"] = 100 * g.bursts / g.km_years
    half = 100 * 1.96 * g.bursts.map(math.sqrt) / g.km_years
    g["low"], g["high"] = g.rate - half, g.rate + half
    return g.round(1)
    # END SOLUTION


try:
    print(rate_intervals(full))
except NotImplementedError:
    print("stretch not done")

# %% [markdown]
# 🔍 Cast iron stays above PVC on the point estimate, but the two intervals overlap. What the data settle is that cast
# iron is not the soundest material; the order between cast iron and PVC needs more years, or a model with pipe age.

# %% [markdown]
# ## Checkpoint
#
# 1. The rerun reproduced the analysis exactly. Why was the analysis still wrong?
#    <details><summary>Answer</summary>A rerun checks the code against its input. The input was a list of survivors:
#    mains removed after two bursts were not in it, so the rows were wrong before any code ran.</details>
# 2. Why does survivorship flatter cast iron more than PVC?
#    <details><summary>Answer</summary>More cast-iron mains burst twice and were replaced, so more of the burst-prone ones
#    left the register. The more a group loses to the outcome, the better its survivors look.</details>
# 3. What do you ask first when you receive an analysis?
#    <details><summary>Answer</summary>Which units were in the population at the start, which left before the data were
#    drawn, and whether leaving is linked to the outcome measured.</details>
#
# **Carry forward.** `out/review_mains.md`. Lab 3.4 starts from `data/weak_notes.json`; three of its notes are about
# this mains analysis.
