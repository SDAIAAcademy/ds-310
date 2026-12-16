---
course: "Problem Framing and Analytical Review"
code: "DS-310"
version: "2027.2.1"
deck: "day2"
day: 2
language: "en"
view: "trainee"
source: "https://sdaiaacademy.github.io/ds-310/slides/day2.html"
---

# Problem Framing and Analytical Review

## Day 2: Know the domain, plan the work

Learn how the numbers are made before you plan what to do with them

#### [day2#title] Know the domain, plan the work

*SDAIA Academy · Problem Framing and Analytical Review*

Day 2: Learn how the numbers are made before you plan what to do with them

Data Science Track · 3 teaching days + capstone day · 4 sessions · 4 labs · DS-310

#### [day2#agenda] Know the domain, plan the work

*Today*

- **Session 1 · How the data are made**: Meter reads become bills through estimates, billing cycles and meter swaps, and each step can mislead
- **Session 2 · Proxies and the outcome that matters**: The outcome a decision needs often arrives late; the proxy that stands in for it must be checked, and guarded once it carries a target
- **Session 3 · Analysis plans for observational questions**: Without randomisation, the plan fixes the data, the comparison, the threats and the deciding result before any outcome is seen
- **Session 4 · Threats to validity**: What could make the answer wrong: selection, regression to the mean, measurement change and more

#### [day2#review-day1] Which card is ready to plan from?

*Review of Day 1*

**Question:** Four drafts for the metering engineer's logger request. Which one could a peer plan from without asking anything?

- A. "Should the utility buy loggers for District D1 next year? Buy if detection cut non-revenue water by 3 points or more in District D2 against the other districts."
- B. "Analyse how many leaks the loggers found in District D2."
- C. "Should the utility buy loggers if detection works?"
- D. "Build a model of leak risk by district."

### Session 1: How the data are made

#### [day2#s1] How the data are made

*Session 1*

- Read a briefing pack and an expert interview for how a metric is produced
- Draw the meter-to-bill process as a diagram
- Mark where the data can mislead, with a number from the data

Course map: Day 2 of 3, session 1 of 4

#### [day2#water-balance] Non-revenue water mixes water that leaked with water that was not billed

*The domain*

1. **System input** what the bulk meters measure
2. **Billed consumption** what the bills say
3. **Non-revenue water** the difference

- **Real losses.** Leaks, bursts and overflows up to the customer meter
- **Apparent losses.** Meter inaccuracy, billing data errors, unauthorised use: water delivered but not billed

#### [day2#meter-to-bill] Seven steps turn water at a meter into a percentage in a report

*The process*

1. Water passes the customer meter
2. A reader visits on a route, every 27 to 35 days
3. A read is taken, or the bill is estimated from the last three reads
4. A bill is issued for the period ending this month
5. Bills are summed by district and month
6. The bulk meter gives district input for the calendar month
7. Non-revenue water is input minus billed

#### [day2#estimated-bills] District D4 estimates one bill in six, and estimates miss the summer

*Step 3*

| Item | Value |
| --- | --- |
| District D4 | 16.4% |
| District D1 | 4.3% |
| District D5 | 3.2% |
| District D6 | 2.9% |
| District D2 | 2.4% |
| District D3 | 2.3% |

- An estimate is the **average of the last three actual reads**
- It does not follow the summer rise, so summer bills come in low
- The next actual read catches up: the error **moves between months**

#### [day2#billing-cycles] A "monthly" bill covers 27 to 35 days, and that alone moves the percentage

*Step 2*

**4.29 → 0.85** standard deviation of monthly non-revenue water in District D5, months 1 to 12, in points: raw, then bills rescaled to 30 days

- The bulk meter measures a calendar month; the bill measures a reading period
- A 35-day bill in a 30-day month makes the district look tight
- Rescaling each bill to 30 days removes about four fifths of the swing

#### [day2#smart-meter-step] Smart meters raised District D3's bills by measuring, not by use

*Step 1*

| Billed per account per 30 days, year 2 against year 1 | Change |
| --- | --- |
| District D3, smart meters from month 13 | +12.1% |
| The other five districts | -1.6% |

- Old mechanical meters miss about **1.5% more each year**
- New meters bill water the old ones missed: **apparent losses** fall
- This is why District D3 had the lowest non-revenue water on Day 1

#### [day2#ask-the-engineer] The engineer knows what the documents leave out

*The expert interview*

**You:** How is the district input measured, and has anything changed with those meters?

**Metering engineer (good example):** The District D2 bulk meter was over-reading for a few months. It was recalibrated in month 13.

**You:** When is a repair job closed?

**Metering engineer (good example):** Since the three-day target, crews close the job when they leave the site. If the leak comes back, it is reopened.

#### [day2#map-with-marks] A process map is done when it marks where the data mislead, with a number

*The deliverable*

```text
# file: out/meter_to_bill.mmd
flowchart LR
  S1["1. Water passes the customer meter"] --> S2["2. Reader visits ..."]
  S2 --> S3["3. Read taken, or estimate ..."]
  M3(["⚠ Estimates: 16.4% of District D4 bills"]) -.- S3
  M2(["⚠ Cycle 27 to 35 days: sd 4.29 raw, 0.85 rescaled"]) -.- S2
  M1(["⚠ Smart meters: billed +12.1% against -1.6%"]) -.- S1
```

Mermaid text renders in a Mermaid viewer or in draw.io; the lab writes it for you.

#### [day2#check-data-made] What does the rise in recorded leaks show?

*Checkpoint*

**Question:** From month 13, District D2's crews search for leaks with acoustic loggers. Recorded leaks in District D2 triple. A manager says "the network there is getting worse".

- A. The network in District D2 is deteriorating
- B. The loggers have already cut water loss threefold
- C. The repair records are unreliable and should be ignored
- D. The crews are searching; whether less water is lost must be read from non-revenue water

#### [day2#lab-2-1] The meter-to-bill map

Lab 2.1 · 25 min

Map the meter-to-bill process and mark where the data can mislead: a Mermaid process map with three marked points, each with its number from the data.

[Open in Colab](https://colab.research.google.com/github/SDAIAAcademy/ds-310/blob/main/labs/D2_1_map_meter_bill.ipynb)

- [ ] Read the briefing pack (5 min)
- [ ] Ask the metering engineer three questions (5 min)
- [ ] The process as a Mermaid map (5 min)
- [ ] Three points where the data mislead, with numbers (8 min)
- [ ] Save the map (2 min)
- [ ] ✱ Stretch: Add a fourth mark on the leak-repair work order

### Session 2: Proxies and the outcome that matters

#### [day2#s2] Proxies and the outcome that matters

*Session 2*

- Tell the outcome a decision needs from the proxy that stands in for it
- Check from past data whether a proxy tracks its outcome, and see the link break under a target
- Write a framing card that names the outcome, the proxy, its check and a guardrail

Course map: Day 2 of 3, session 2 of 4

#### [day2#outcome-or-proxy] The decision needs an outcome; the number at hand is often a proxy

*The outcome and its stand-in*

| Decision | Outcome it needs | Proxy at hand | Outcome known |
| --- | --- | --- | --- |
| Call-centre contract | No further contact within 30 days | Call marked resolved | 30 days later |
| Repair crews | Days from report to final fix | Days from job created to job closed | When no reopening follows |
| Leak detection | Water lost | Leaks found | Months later |

#### [day2#goodhart-four] A proxy fails under pressure in four ways

*Goodhart's law*

- **Regressional.** Selecting on a noisy proxy also selects the noise
- **Extremal.** Pushed into a range where the old relation no longer holds
- **Causal.** The action taken on the proxy breaks its link to the goal
- **Adversarial.** People with other goals game the measure

> **The original law.** An observed regularity tends to collapse once pressure is placed on it for control.

#### [day2#proxy-earns-place] A proxy earns its place by tracking the outcome in past data

*The check*

- **12.1%** contact again within 30 days after a call marked resolved, months 1 to 12
- **78.2%** contact again within 30 days after a call not marked resolved

- Check it in data from before anyone was paid on the proxy
- Tracking the outcome is necessary, not enough: the action must move both in the same way

#### [day2#repair-time-gamed] Repair time halved; the customer's wait did not

*The first target*

| Repair jobs | Months 1 to 12 | Months 13 to 24 |
| --- | --- | --- |
| Median days, job created to job closed (the target) | 4 | 2 |
| Jobs reopened after closure | 5.6% | 25.7% |
| Mean days, customer report to final fix | 4.85 | 5.17 |
| Correlation of the target with the customer's wait, per job | 0.67 | 0.27 |

#### [day2#fcr-gamed] More calls were marked resolved, and fewer customers were settled

*The second target*

- **73.5 → 86.1%** contacts marked resolved (the proxy)
- **70.4 → 67.0%** contacts with no further contact within 30 days (the outcome)
- **12.1 → 25.6%** contact again within 30 days after a resolved mark

> **Two changes in month 13:** the target and a shorter call script (Lab 1.3).

#### [day2#outcome-arrives-late] The outcome arrives late: the card says when, and what to watch until then

*Time*

1. **Day 0** Call ends: the proxy is known
2. **Day 30** Repeat or not: the outcome is known
3. **Week 4** Contract decision

- Contacts of the last 30 days are **not yet scored**: unknown, not settled

#### [day2#guardrails] A guardrail is a second metric that worsens when the first is gamed

*Guardrails*

| Guardrail | Guards | Behaviour it exposes | Before → after |
| --- | --- | --- | --- |
| Jobs reopened after closure | Repair time | Closing before the leak is fixed | 5.6 → 25.7% |
| Contacts followed by another within 30 days | First-contact resolution | Marking a call resolved when the customer must call again | 29.6 → 33.0% |

#### [day2#good-guardrail] A good guardrail is hard to game in the same move

*Design*

- **Opposite direction.** It worsens when the target is gamed: reopenings rise when jobs close early
- **Different owner.** Someone other than the people under the target produces it: the customer's next call
- **Closer to the goal.** It measures what the customer or the network lives with: report to final fix

> **Pointer.** DS-307 puts a guardrail beside the drivers of a metric tree, with an owner and a direction; these three tests apply there too.

#### [day2#card-names-proxy] The revised card measures the outcome and names the proxy with its check

*The deliverable*

```text
# file: out/card_2_2.md
Variable: contacts with no further contact within 30 days
Rule: keep the target only if that share is 70% or more
Proxy: first-contact resolution (marked resolved)
Check: repeats 12.1% after a resolved mark, 78.2% without (year 1)
Limit: under the bonus, the mark predicts much less (25.6%)
Guardrail: repeats within 30 days, reported monthly
```

#### [day2#check-proxies] Which evidence lets a proxy stand in for the outcome?

*Checkpoint*

**Question:** The utility wants to pay leak crews on "leaks repaired within 48 hours", because water lost is known only from the yearly balance. Which evidence best supports using the proxy?

- A. Repairs within 48 hours rose by a third last year
- B. In past years, with nobody paid for speed, districts that repaired faster lost less water
- C. Crew supervisors agree that speed matters most
- D. The measure is easy to compute weekly from the job system

#### [day2#lab-2-2] Does the proxy track the outcome?

Lab 2.2 · 25 min

Test whether first-contact resolution and repair time tracked the outcomes customers live with before the targets, show where the link broke, and rewrite the framing card around the outcome.

[Open in Colab](https://colab.research.google.com/github/SDAIAAcademy/ds-310/blob/main/labs/D2_2_proxy_and_outcome.ipynb)

- [ ] Read the draft card: which line is a proxy? (3 min)
- [ ] Before the target: does the proxy predict the 30-day outcome? (6 min)
- [ ] After the target: the proxy against the outcome (6 min)
- [ ] Repair time against the customer's wait (5 min)
- [ ] Rewrite the card: outcome, proxy, check and guardrail (5 min)
- [ ] ✱ Stretch: A guardrail for estimated bills inside non-revenue water

### Session 3: Analysis plans for observational questions

#### [day2#s3] Analysis plans for observational questions

*Session 3*

- Write an analysis plan for an observational question with data, comparison and threats to validity
- Compute what change the available data can detect
- State in advance the result that would change the decision

Course map: Day 2 of 3, session 3 of 4

#### [day2#plan-sections] Seven sections, two pages, written before any result

*An analysis plan*

1. **Question**: the framed decision
2. **Data**: datasets, fields, grain, when ready
3. **Method**: with its comparison
4. **Detectable change**: can the data see the effect?

5. **Threats**: at least three, each with its answer
6. **The result that changes the decision**, in numbers
7. **Timeline**: in business days, back from the decision

#### [day2#fixed-before] Choices made after seeing the data bend the answer, even without fishing

*Recall · DS-205 pre-registration*

- Which months, which districts, raw or rescaled, mean or median: each choice is a fork
- Made after looking, each fork drifts toward the result someone hoped for
- Gelman and Loken: a multiple-comparisons problem arises even with **one analysis and no conscious fishing**

> **Recall.** DS-205 pre-registers an experiment, where randomisation supplies the comparison. An observational plan fixes the same choices in advance and must also choose its comparison.

#### [day2#plan-data-grain] Ask for the grain the method needs, not the rows the system holds

*Data*

| Dataset | What the plan asks for | Ready |
| --- | --- | --- |
| Bulk supply | Input by district and month | 1 day |
| Billing reads | Billed m3 and billing days as district-month totals: no names, mobiles or national IDs | 2 days |
| Pipe network, road works | Not needed for this question | 8 and 15 days |

#### [day2#plan-method] Compare District D2 with the other districts, and skip the months that mix effects

*Method · recap of DS-303*

1. **Before: months 1 to 9** District D2 and five districts
2. **Months 10 to 14 left out** meter drift, recalibration, detection starting
3. **After: months 15 to 24** the same districts

Difference in differences (DS-303 teaches it in full): District D2's change minus the other districts' change, bills rescaled to 30 days.

#### [day2#detectable-change] With raw bills the plan cannot see the 3 points it needs

*Detectable change*

| Item | Value |
| --- | --- |
| Raw bills | 6.45 points |
| Rescaled to 30 days | 1.27 points |
| The decision rule | 3 points |

- Smallest change 9 months before and 10 after can detect: about 2.8 standard errors
- Noise from the five comparison districts in year 1
- Knowing this **before** the analysis changes the method

#### [day2#would-change] Write the result that would change the decision, in numbers

*The deciding result*

- **Vague.** "If detection shows a meaningful effect, consider extending it."
- **Deciding.** "Below 3 points, or an interval that reaches 0: do not buy. 3 points or more: buy for District D1 (39.3%) and consider District D4."

#### [day2#plan-rubric] A rule check catches missing parts; a reader judges the rest

*Scoring*

```python
# file: Lab 2.3
U.score_plan(plan)
{'complete': 2, 'data_feasible': 2, 'method_has_comparison': 2,
 'threats': 2, 'would_change_numeric': 2, 'fits_two_pages': 2,
 'total': 12, 'max': 12}
```

> **Necessary, not sufficient.** A plan can score 12 and pick the wrong comparison. The peer swap of Session 4 is the second check.

#### [day2#check-plans] What is wrong with this plan?

*Checkpoint*

**Question:** An analyst computes non-revenue water for all six districts, sees which districts moved like District D2 before month 13, and then writes into the plan that those two are the comparison.

- A. Two comparison districts are too few
- B. Pre-period data should never be looked at
- C. The comparison was chosen after seeing the data, so it can bend toward a hoped-for result
- D. It should say "difference in differences" explicitly

#### [day2#lab-2-3] A plan for a framed question

Lab 2.3 · 25 min

Write a plan for a framed question, including the result that would change the decision, and score it against the rubric.

[Open in Colab](https://colab.research.google.com/github/SDAIAAcademy/ds-310/blob/main/labs/D2_3_write_plan_framed.ipynb)

- [ ] Read the card, the inventory and the deadline (3 min)
- [ ] Data and method (7 min)
- [ ] What change the data can detect (5 min)
- [ ] Threats and the result that changes the decision (7 min)
- [ ] Score the plan against the rubric (3 min)
- [ ] ✱ Stretch: Plan B, if the meter data arrive a week late

### Session 4: Threats to validity

#### [day2#s4] Threats to validity

*Session 4*

- Name the main threats to the validity of a plan
- Show regression to the mean in data chosen for being extreme
- Rank threats by how much they could change the decision

Course map: Day 2 of 3, session 4 of 4

#### [day2#threat-catalogue] Ten questions that could make the answer wrong

*Ten threats*

| Threat | The question | Threat | The question |
| --- | --- | --- | --- |
| Selection | Chosen, or kept, in a way linked to the outcome? | Construct | Does the metric still mean what it meant? |
| Regression to the mean | Picked because it was extreme? | Missing or merged | Are events lost or merged? |
| History | Did something else change at once? | Spillover | Does one unit affect the others? |
| Measurement change | Did the way of measuring change? | Forking paths | Choices made after seeing the data? |
| Seasonality | Do the periods differ by season? | Small sample | Too few units to see the signal? |

#### [day2#regression-to-mean] The district picked for its worst month improves next month on its own

*Recall DS-205, in the data*

- **-3.42** points: next-month change of the district with the highest non-revenue water, months 1 to 12
- **+0.33** points: next-month change of all districts in the same months

> **Plan A.** District D2 was chosen because it was highest in month 12. Part of its fall would have happened with no detection at all.

#### [day2#measurement-change] Plan A's "before" months were inflated by a meter fault

*Measurement change*

| Non-revenue water, bills rescaled to 30 days | District D2 | Other districts |
| --- | --- | --- |
| Months 1 to 9 | 31.5% | 29.0% |
| Months 10 to 12 (bulk meter over-reading) | 36.2% | 29.1% |
| Months 13 to 15 | 32.1% | 27.4% |

#### [day2#history-month-13] Month 13 changed five things at once

*History*

- Active detection in District D2
- Bulk-meter recalibration in District D2
- Smart meters in District D3
- Repair-time and first-contact targets everywhere
- A shorter call script in the contact centre

- **What a comparison answers.** Changes shared by every district cancel out. Changes in one district, such as District D3's meters, distort the comparison: run it with and without that district.

#### [day2#construct-threat] Plan B measures the target with the metric the target corrupted

*Construct*

- **Plan B.** "First-contact resolution rose by 12 points: keep the target." The flag is set by the agents whose bonus depends on it.
- **Better.** Judge the target by repeat contacts within seven days, which the customer produces, and state that mobile-number linking undercounts them.

#### [day2#rank-threats] List three threats, ordered by how much each could change the decision

*Ranking*

1. **Could reverse the decision**: the estimate may be mostly artefact (regression to the mean, measurement change)
2. **Could move it across the threshold**: a bias of a few points near the 3-point rule (history)
3. **Adds noise only**: mention it, do not lead with it (small sample, when the detectable change is small)

> **Tomorrow.** Review notes are ranked the same way: by consequence, not by the order you found them.

#### [day2#peer-swap] Give a peer three threats, most dangerous first, with one sentence each

*The swap*

**Reviewer:** 1. Measurement change: you use months 10 to 12 as "before", and the bulk meter over-read then. 2. History: District D3's smart meters change one comparison district. 3. Seasonality: the periods hold different months.

**Author (good example):** Agreed on 1 and 2. On 3: both periods compare against districts measured in the same months, so seasonality cancels.

#### [day2#check-threats] What is the main threat to this plan?

*Checkpoint*

**Question:** A plan compares District D3's non-revenue water, bills rescaled to 30 days, in year 1 (27.7%) and year 2 (19.0%), after the smart meters, and concludes that the meters cut leakage.

- A. Measurement change: the new meters bill water the old ones missed
- B. Small sample: twelve months each side are too few
- C. Regression to the mean: District D3 was picked for a bad month
- D. Seasonality: summer months differ

#### [day2#lab-2-4] Three threats each

Lab 2.4 · 25 min

Swap plans with a peer and list each other's three main threats, after doing the same for two supplied plans.

[Open in Colab](https://colab.research.google.com/github/SDAIAAcademy/ds-310/blob/main/labs/D2_4_swap_plans_peer.ipynb)

- [ ] Read the threat catalogue (3 min)
- [ ] Plan A: its three main threats (7 min)
- [ ] Regression to the mean in the data (5 min)
- [ ] Plan B: its three main threats (5 min)
- [ ] Swap with your neighbour and list theirs (5 min)
- [ ] ✱ Stretch: Rewrite one plan so that its worst threat is answered

#### [day2#wrap-up] Three things to keep

*Day 2 · wrap-up*

- **Know how it is made.** Estimates, billing cycles and meter swaps move non-revenue water without a drop saved.
- **Check the proxy.** Frame the outcome; keep a proxy only while past data show it tracks the outcome, and guard it.
- **Plan, then look.** Method, exclusions, detectable change and the deciding result are fixed before the outcome.

#### [day2#next] Day 3: Review others' work

*Next*

Tomorrow you review analyses received from colleagues, including one that lost the units that failed. Bring your threat list from Lab 2.4: it is the start of a review checklist.
