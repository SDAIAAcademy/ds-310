---
course: "Problem Framing and Analytical Review"
code: "DS-310"
version: "2027.4.0"
deck: "day3"
day: 3
language: "en"
view: "trainee"
source: "https://sdaiaacademy.github.io/ds-310/slides/day3.html"
---

# Problem Framing and Analytical Review

## Day 3: Review others' work

Review the question, the data, the method, the inference and the words, then rank by consequence

#### [day3#title] Review others' work

*SDAIA Academy · Problem Framing and Analytical Review*

Day 3: Review the question, the data, the method, the inference and the words, then rank by consequence

Data Science Track · 3 teaching days + capstone day · 4 sessions · 4 labs · DS-310

#### [day3#agenda] Review others' work

*Today*

- **Session 1 · A review checklist**: Rerun first, then check five areas from question to conclusion
- **Session 2 · Finding the flaws that matter**: Rank flaws by what they do to the decision, not by how easy they were to find
- **Session 3 · Survivorship and selection traps**: An analysis can be right about the rows it received and wrong about the population; ask who left before the data were drawn
- **Session 4 · Review notes people act on**: Each note states the problem, its consequence and a fix; the note that matters most comes first

#### [day3#review-day2] Which plan is protected against yesterday's main threats?

*Review of Day 2*

**Question:** Three plans for the logger decision. Which one answers the bulk-meter drift and the month-13 changes?

- A. District D2 months 10 to 12 against 13 to 15
- B. District D2 year 1 against year 2
- C. Leaks found in District D2, year 1 against year 2
- D. District D2 against the other districts, months 1 to 9 against 15 to 24, without District D3

### Session 1: A review checklist

#### [day3#s1] A review checklist

*Session 1*

- Rerun an analysis before judging it
- Apply a checklist of five areas from question fit to communication
- Score an analysis so another reviewer would score it alike

Course map: Day 3 of 3, session 1 of 4

#### [day3#rerun-first] A review starts by running the analysis, not by reading it

*The first step*

1. **Rerun** does it run, from the supplied data?
2. **Reconcile** does every sentence match the output above it?
3. **Check five areas** from question to communication

> **What goes wrong.** The reviewer reads a fluent text, agrees, and never sees that the code prints something else.

#### [day3#five-areas] Five areas, from the question to the words, scored 0 to 2

*The checklist*

| Area | 2 | 1 | 0 |
| --- | --- | --- | --- |
| **Question fit** | Answers the decision asked | A nearby question | Another question |
| **Data handling** | Right rows, divided by the right total, checked | One unchecked step | A step that changes the answer |
| **Method** | Fits the question type, with a comparison | Fits, but weak | Does not fit |
| **Inference** | Claims match evidence, uncertainty stated | Some overreach | Claims what the data cannot show |
| **Communication** | The reader acts correctly | Misleading in part | Misleads |

> These written levels are the anchors. Score each area against them, with one sentence of evidence: a score without evidence is an opinion.

#### [day3#short-notebook] Read the output, then the sentence. Would you sign it?

*Two cells of a short notebook*

```text
# file: cell 2 output
district
D5    707
D4    705
D3    699
D6    684
D1    668
D2    635
```

- **Cell 3 prints.** "District D4 has the most contacts, so it is where service is worst. Move two agents to the District D4 queue."
- **The output says.** District D5 has the most contacts, 707 against 705. And a count of contacts is not a measure of service anyway.

#### [day3#service-measure] Is service really worst in District D4?

*One check by the reviewer*

| Item | Value |
| --- | --- |
| District D1 | 28.0% |
| District D6 | 27.2% |
| District D5 | 26.6% |
| District D4 | 26.4% |
| District D2 | 26.0% |
| District D3 | 25.3% |

- A measure of service: contacts followed by another within 7 days, months 13 to 24
- All districts sit within three points: **none stands out**
- A reviewer may run one check of their own; they do not redo the analysis

#### [day3#score-sheet] How would you score the short notebook?

*The score*

| Area | Score | Why |
| --- | --- | --- |
| Question fit | 1 | Answers "most contacts", not "worst service" |
| Data handling | 1 | Raw counts; District D4's access problems drive billing calls |
| Method | 0 | A count of contacts does not measure service |
| Inference | 0 | Volume read as quality; staff moved on it |
| Communication | 0 | Names District D4; the output shows District D5 first |

> **Two points out of ten.** The analysis answered another question, so its method and its claim fail with it.

#### [day3#reviewer-agreement] A checklist is useful when two reviewers land within a point

*Two reviewers*

- **Anchors.** What a 2, a 1 and a 0 look like, written down before scoring
- **Evidence.** One sentence per score that points at a cell or a number
- **Compare.** Two reviewers score alone, then discuss only the gaps of two points

#### [day3#check-checklist] Which area does this flaw belong to?

*Checkpoint*

**Question:** An analysis of estimated bills prints "estimated share: 16.4%" for District D4. The summary below says "about one bill in four is estimated in District D4".

- A. Data handling
- B. Communication: the words misstate the output
- C. Method
- D. Inference: the claim is too certain for the evidence

#### [day3#lab-3-1] Score a short notebook

Lab 3.1 · 25 min

Apply the checklist to a short notebook and score it in five areas, then compare with the reference score.

[Open in Colab](https://colab.research.google.com/github/SDAIAAcademy/ds-310/blob/main/labs/D3_1_apply_checklist_short.ipynb)

- [ ] Rerun the short notebook (5 min)
- [ ] Score question fit and data handling (6 min)
- [ ] Score method and inference (6 min)
- [ ] Score communication and the total (4 min)
- [ ] Compare with the reference score (4 min)
- [ ] ✱ Stretch: Name the one change that would raise the score most

### Session 2: Finding the flaws that matter

#### [day3#s2] Finding the flaws that matter

*Session 2*

- Locate seeded flaws cell by cell
- Measure each flaw's consequence with a recomputed number
- Rank flaws by their effect on the decision

Course map: Day 3 of 3, session 2 of 4

#### [day3#seven-kinds] Seven kinds of seeded flaw, planted for practice: four in each copy (variant)

*The junior analyst's notebook*

|  | Kind of flaw | Area |
| --- | --- | --- |
| F1 | Success measured by an activity, not the outcome | Question fit |
| F2 | Two tables joined on a name: rows spelt differently vanish | Data handling |
| F3 | Before-after in one unit, no comparison, months that mix changes | Method |
| F4 | Significance or certainty claimed with no interval | Inference |
| F5 | Volumes not adjusted for the billing period | Data handling |
| F6 | A chart axis that does not start at zero | Communication |
| F7 | Estimated bills dropped from billed volume | Data handling |

> **Quiet flaws.** Three of the seven are in data handling. They are hard to see: the code runs and the numbers look normal.

#### [day3#clean-answer] With no flaw in it, what does the analysis say: buy, or not?

*The clean analysis*

**2.3** points less non-revenue water, 95% interval 1.4 to 3.3, against the other districts without District D3

- The junior analyst's notebook said buy, on leaks found rising 3.4 times
- The plan of Lab 2.3 fixed the rule before: buy at 3 points or more
- **Do not buy.** The fall is real but small: worth knowing, not worth the loggers at this price

#### [day3#consequence-defined] The consequence of a flaw is what it does to the answer, measured

*One flaw alone*

1. **The analysis with no flaw** the reference answer
2. **The analysis with only this flaw** the flawed answer
3. **The difference** points moved, and does the decision flip?

```python
# file: Lab 3.2
U.consequence(MY_NUMBER, "F3")
# clean 2.34 → flawed 4.12 points; decision: do not buy → buy
```

> **One flaw at a time.** With several flaws present, one can hide what another does to the answer.

#### [day3#variant-zero] Which of these four flaws change the decision?

*Variant 0, the shared example*

| Flaw alone | Effect, points | Decision |
| --- | --- | --- |
| F3 · months 10 to 12 against 13 to 15, District D2 only | 4.12 | buy |
| F1 · success measured as leaks found (the notebook prints 3.4 times) | none | buy |
| F2 · join drops rows spelt "District-D2" | 2.34 | do not buy |
| F6 · chart axis from 20% | 2.34 | do not buy |

> **Two reverse the recommendation, two change nothing.** Rank them by that, not by the work to fix them.

#### [day3#rank-rule] Rank by consequence, not by the order you found the flaws

*The ranking*

1. **Flips the decision**: F1 and F3 in variant 0; F7 too where it appears (+1.8 points, past the rule)
2. **Moves the number**, by how many points: none here; F5 moves it by 0.02 in other variants
3. **Leaves another figure wrong or unverifiable**: the join (the count of leaks), an unstated uncertainty
4. **Misleads the eye only**: an axis, when the number printed beside it is right

#### [day3#own-variant] Each participant reviews a variant of their own, checked without a visible key

*Your own copy*

- Your participant number picks four flaws from the pool
- `U.flags_correct` compares a hash (a scrambled copy) of your flags with the variant's
- Right or wrong, without revealing which flaws you missed

- **In the capstone.** The assessed review uses unseen variants made for each participant; review notes are matched against your own seeded flaws.

#### [day3#check-consequence] Which flaw goes first in the review?

*Checkpoint*

**Question:** A variant holds: a chart from 20%, unadjusted billing periods (moves the effect by 0.02 points), significance with no interval, and a before-after with no comparison (moves the effect from 2.3 to 4.1, past the 3-point rule).

- A. The chart axis
- B. The missing interval
- C. The before-after with no comparison
- D. The unadjusted billing periods

#### [day3#lab-3-2] Rank the flaws of your variant

Lab 3.2 · 25 min

Review a seeded-flaw notebook, a variant of its own for each participant, and rank its flaws by consequence.

[Open in Colab](https://colab.research.google.com/github/SDAIAAcademy/ds-310/blob/main/labs/D3_2_review_seeded_flaw.ipynb)

- [ ] Load your variant and rerun it (5 min)
- [ ] Find the flaws, cell by cell (9 min)
- [ ] Consequence of each, with a recomputed number (6 min)
- [ ] Rank by consequence (3 min)
- [ ] Check your flags (2 min)
- [ ] ✱ Stretch: Fix the top flaw and rerun the analysis

### Session 3: Survivorship and selection traps

#### [day3#s3] Survivorship and selection traps

*Session 3*

- Ask of any received analysis which units were in the population and which left before the data were drawn
- Rebuild the full cohort from the records of the units that left, and recompute the result
- Name survivorship, self-selection and selection on the outcome in received claims

Course map: Day 3 of 3, session 3 of 4

#### [day3#received-claim] Network planning says cast iron bursts least, so renew PVC first

*The received analysis*

| Mains in the asset register | Bursts per 100 km a year, 2022 to 2026 |
| --- | --- |
| Cast iron, laid 1968 to 1989 | 6.7 |
| Ductile iron, laid 1990 to 2004 | 7.8 |
| PVC, laid 2005 to 2016 | 10.4 |

> **It reruns exactly.** But the register lists only the mains in service today.

#### [day3#who-is-missing] Which mains left the register, and why?

*600 mains*

1. **600 mains** in the ground, start of 2022
2. **165 replaced** after a second burst, moved to a log
3. **435 in the register** what the analysis read

The register's rate comes out too low: the mains that burst most are missing, removed by the outcome being measured.

> **Survivorship bias:** units leave because of the outcome, before anyone draws the data, so those left look better than the whole group.

#### [day3#rebuild-cohort] Rebuild the cohort: every main in service at the start of 2022

*The fix*

The register and the replacement log together hold all 600, each main once.

```python
# file: labs/D3_3_selection_traps.ipynb
reg = register.assign(km_years=register.length_km * 5)
rep = replaced.assign(km_years=replaced.length_km
                      * (replaced.replaced_year - 2021))
full = pd.concat([reg, rep])
g = full.groupby("material")
rate = 100 * g.bursts_2022_2026.sum() / g.km_years.sum()
```

> **Km-years.** A replaced main counts only for its years in service: length times years, not length times five.

#### [day3#ranking-reverses] What happens to the order when all 600 mains count?

*The result*

| Bursts per 100 km a year | Register only | Whole cohort | Share replaced |
| --- | --- | --- | --- |
| Cast iron | 6.7 | 24.8 | 32.0% |
| Ductile iron | 7.8 | 16.0 | 19.4% |
| PVC | 10.4 | 21.8 | 29.2% |

> **The new order.** Cast iron moves from the lowest burst rate to the highest. The register alone would have sent the renewal budget to PVC first.

#### [day3#selection-family] Three ways the outcome chooses the rows you receive

*The family*

- **Survivorship.** Units removed by the outcome before the data were drawn: mains replaced after bursts
- **Self-selection.** Units chose the group compared: households that joined a water-saving programme
- **Selection on the outcome.** Only units with one result were measured: a survey of closed complaints only

> **One structure.** In all three, whether a row is in the data depends on the outcome, or on something that drives it.

#### [day3#questions-to-ask] Ask four questions of any received analysis before its numbers

*The reviewer's questions*

1. Which units were in the population at the start?
2. Which left before the data were drawn, and when?
3. Is leaving linked to the outcome?
4. Do records of the leavers exist: a log, an archive, closed accounts?

> **No records?** Say so in the note, bound the result, or withdraw the claim.

#### [day3#selection-note] The review note names the missing units, the new order and the fix

*The note*

- **Note M1 · critical.** Cell m2 reads the register only, so the mains replaced after two bursts are missing. Cast iron looks soundest at 6.7 bursts per 100 km a year; with the replaced mains it is 24.8, the highest: it moves from last to first in the renewal order. *Fix:* rebuild the cohort from the register and the replacement log, divide bursts by km-years, and rank the materials again with an interval for each.

#### [day3#check-selection] What do you ask first?

*Checkpoint*

**Question:** A received analysis: of the smart meters installed three years ago and still in service, 98% read correctly, so the meters are reliable.

- A. How many meters from that batch were removed as faulty, and are they counted?
- B. Is 98% far enough above the supplier's figure to be significant?
- C. Did a second analyst check the reads?
- D. Would a chart by district make the result clearer?

#### [day3#lab-3-3] The mains that left the register

Lab 3.3 · 25 min

Rerun a mains analysis that reads only the pipes still in service, rebuild the cohort with the replacement log, show cast iron move from last to first in the renewal order, and write the review note.

[Open in Colab](https://colab.research.google.com/github/SDAIAAcademy/ds-310/blob/main/labs/D3_3_selection_traps.ipynb)

- [ ] Read the received analysis and its claim (3 min)
- [ ] Rerun it on the register (4 min)
- [ ] Rebuild the cohort with the replacement log (8 min)
- [ ] Recompute the rates and compare the order (4 min)
- [ ] Name the selection in four received claims (3 min)
- [ ] Write the review note (3 min)
- [ ] ✱ Stretch: An interval for each rate: does the new order survive the noise?

### Session 4: Review notes people act on

#### [day3#s4] Review notes people act on

*Session 4*

- Rewrite a vague note as problem, consequence and fix
- Order notes by consequence for the decision
- Recommend the kind of analysis the request needed

Course map: Day 3 of 3, session 4 of 4

#### [day3#weak-strong-note] You wrote the analysis, and this note arrives. What do you do?

*One note, twice*

- **First version.** "The join looks off."
- **Second version.** **Problem:** cell c2 joins repairs on the district name; rows spelt "District-D2" are dropped. **Consequence:** about a third of District D2's repairs vanish from the count. **Fix:** join on a district code and assert the row count.

A note gets acted on when it names the problem, the consequence and the fix.

#### [day3#note-parts] Three parts, each a full sentence

*The parts*

- **Problem.** Where, and exactly what: the cell, the line, the number
- **Consequence.** What it does to the number or the decision, in points or in the choice
- **Fix.** An action: "join on the code", not "consider the join"

> **Tone.** Write about the analysis, not the analyst: "cell c3 compares" rather than "you compared".

#### [day3#ranked-notes] Eight notes, ranked by what they do to the decision

*The order*

| Rank | Note | Consequence |
| --- | --- | --- |
| 1 | Success measured as leaks found | Reverses the decision |
| 2 | Before-after with no comparison | Adds about 1.8 points, past the rule |
| 3 | Mains register read without the replaced mains | Moves cast iron from last to first for renewal |
| 4 to 6 | The unsourced norm of 15; the join; no interval | A wrong or unverifiable number |
| 7, 8 | Chart axis; the spelling in the export | Cosmetic, or a cause handled elsewhere |

> **Critical first.** Each of the first three notes changes what the director should decide. The cosmetic notes still go in, last.

#### [day3#verdict-first] A review opens with its verdict on the decision

*The first lines*

- **For the director.** The recommendation to buy loggers does not hold. Measured on water lost against the other districts, detection cut non-revenue water by 2.3 points, below the 3-point rule; the analysis counted leaks found and compared the wrong months. The junior analyst will rerun it with the fixes below before the capital committee meets.

#### [day3#recommend-kind] A review can conclude that the request needed another kind of analysis

*After the review*

- The logger request needs a causal analysis against the other districts, not a count of leaks found
- The mains request needs a description of the whole cohort, not a model: a rate per km-year answers it
- Sometimes the right recommendation is **no analysis yet**: the data cannot reach the question by the date

- **In the capstone defence.** You recommend the kind of analysis, and defend it when the sponsor changes a constraint.

#### [day3#capstone-brief] A municipality says its permits backlog doubled: frame it, plan it, review an analysis of it

*Capstone kickoff*

- **Sponsor:** the director of permits: "Should we hire six more plan reviewers?"
- **Data:** 3,600 synthetic applications, an inventory, and a colleague's analysis to review
- **Hand in:** a framing card, a two-page plan, ranked review notes, in a public repository

**8 + 10** minutes: the talk, during which the sponsor changes a constraint, then the defence

#### [day3#check-notes] Which note will the author act on?

*Checkpoint*

**Question:** Four notes on the same flaw in the mains analysis, which reads only the mains still in service.

- A. "What about the mains that were replaced?"
- B. "Add the replacement log."
- C. "You have made cast iron look too good."
- D. "Cell m2 reads the register only, so replaced mains are missing and cast iron comes last for renewal, not first; rebuild the cohort with the replacement log."

#### [day3#lab-3-4] Notes that get acted on

Lab 3.4 · 25 min

Rewrite review notes so each states the problem, its consequence and a fix, rank them, and choose the review target of the capstone.

[Open in Colab](https://colab.research.google.com/github/SDAIAAcademy/ds-310/blob/main/labs/D3_4_rewrite_review_notes.ipynb)

- [ ] Read the eight weak notes (3 min)
- [ ] Rewrite each: problem, consequence, fix (12 min)
- [ ] Rank by consequence (4 min)
- [ ] Tutor feedback and one revision (4 min)
- [ ] Open the capstone brief (2 min)
- [ ] ✱ Stretch: Write the summary paragraph a manager reads first

#### [day3#wrap-up] Three things to keep

*Day 3 · wrap-up*

- **Rerun, then read.** Run the analysis, reconcile every sentence with its output, then score five areas.
- **Rank by consequence.** A flaw that flips the decision goes first, whatever order you found it in.
- **Ask who left.** Before the numbers, ask which units left the data and whether the outcome made them leave.

#### [day3#next] Capstone day: the municipality's permits backlog

*Next*

Read `labs/capstone/BRIEF.md`, start your repository from `labs/capstone/README.md`, and draft the framing card. Bring questions for the sponsor.
