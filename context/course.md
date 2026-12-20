---
course: "Problem Framing and Analytical Review"
code: "DS-310"
version: "2027.3.1"
scope: "course"
language: "en"
view: "trainee"
source: "https://sdaiaacademy.github.io/ds-310/"
---

# Problem Framing and Analytical Review

Turn vague requests into answerable decision questions, plan the analysis, and review received analyses by consequence

Participants practise the work before and after an analysis, using requests from a fictional water utility (the case organisation). They turn vague requests into decision questions with an estimand, a metric and a decision rule, interview a role-played manager, use domain knowledge of metering, billing and repair to see where the data mislead, and test whether data and deadline make the question answerable. They then review analyses received from colleagues, including one whose data have lost the units that failed, and write review notes ranked by consequence. Metric definition and metric trees are DS-307; team review standards are DS-407.

- **Audience:** Practitioners. Data scientists and analysts who have completed the level 200 set or can show equivalent work: an analysis they framed, carried out and explained to a stakeholder.
- **Prerequisites:** AE-201 Machine Learning Foundations and Model Evaluation; DS-205 Designing and Reading Experiments; DS-303 Causal Inference from Observational Data; Has completed at least one analysis for a stakeholder; Reads a notebook in Python or R and reruns it; Setup: a laptop processor with uv, or Google Colab. Nothing downloads a model; a free hosted model key is optional (every tutor cell has a stand-in). Run 00_setup_check before Day 1; see labs/README.md.
- **Case study:** A fictional water utility: The case organisation has six districts whose managers send vague requests about water loss, leak repair, billing and complaints. Participants frame those requests with an estimand and a decision rule, interview a role-played operations manager and metering engineer, map how meter reads become bills, test whether the utility's targets still track the outcomes customers live with, write and attack analysis plans, and review three received analyses with seeded flaws, one of them a mains analysis that reads only the pipes still in service. The capstone moves to a second case, the building permits department of a municipality and its permits backlog. All data is synthetic and generated with a fixed seed.

## Outcomes

- LO1 (Applied): Prepare a decision question with estimand, population, metric and decision rule from a vague request, given five requests from the utility's managers
- LO2 (Applied): Analyse whether a proxy tracks the outcome a decision needs and propose a guardrail against its gaming, given the utility's contact and repair records before and after its targets
- LO3 (Applied): Use domain documents and an expert interview to map how the data behind a metric are produced, given a briefing pack on metering, billing cycles and leak repair, and a role-played engineer
- LO4 (Performance): Design an analysis plan stating data, method, threats to validity and the result that would change the decision, given a framed question, a data inventory and a two-week deadline
- LO5 (Performance): Review an analysis for errors in question fit, data handling, method, inference and communication, including which units its data lost, given three received analyses with seeded flaws
- LO6 (Performance): Decide whether a request needs description, an experiment, a causal analysis, a predictive model or no analysis, given a role-played sponsor whose constraints change during the meeting

## Day 1: From request to question

A request names a worry; a question names a decision, an estimand and a rule

#### [day1#title] From request to question

*SDAIA Academy · Problem Framing and Analytical Review*

Day 1: A request names a worry; a question names a decision, an estimand and a rule

Data Science Track · 3 teaching days + capstone day · 4 sessions · 4 labs · DS-310

#### [day1#agenda] From request to question

*Today*

- **Session 1 · Requests are not questions**: From a manager's worry to a decision question with an estimand, a metric and a decision rule
- **Session 2 · Question types**: Descriptive, predictive, causal or unanswerable, and the kind of analysis each one needs
- **Session 3 · Interviewing a stakeholder**: Find the constraints, the acceptable evidence and the people affected before any analysis
- **Session 4 · Feasibility and scope**: Test a question against the data, their classification, the time to get them and the deadline

#### [day1#course-map] The course at a glance

*Problem Framing and Analytical Review*

#### [day1#utility-case] The case organisation: a fictional water utility with six districts

*The case for three days*

- **2,400 accounts**, 24 months of bills, a bulk meter at each district's inlet, leak repairs, a contact log; all synthetic
- Water put into the network but never billed is non-revenue water: managers worry about it most
- They also ask about estimated bills, repeat complaints, and **loggers** that listen for leaks

- **The sponsor.** Director of non-revenue water and customer operations
- **Two stakeholders.** Customer service manager and metering engineer
- **You.** Senior analyst who frames, plans and reviews

#### [day1#setup-check] One notebook proves your setup

*Before the first lab*

- **Colab:** open `00_setup_check` from the course page
- **Laptop:** from `labs/`, run `uv sync`, then `uv run jupyter lab`
- A hosted model key is optional: without it, tutor cells use a stand-in

```text
# file: 00_setup_check
missing libraries: none
reads.csv: 57,600 bills, 2,400 accounts, 6 districts
hosted model: none; labs use stand-ins
setup complete
```

### Session 1: Requests are not questions

#### [day1#s1] Requests are not questions

*Session 1*

- Separate the decision behind a request from the topic it names
- State an estimand with population, variable, contrast and summary
- Write a decision rule a peer can apply without asking you

Course map: Day 1 of 3, session 1 of 4

#### [day1#course-assumes] Three ideas this course takes as known

*A refresher*

- A gap between two percentages is counted in percentage points, or points.
- An experiment gives a change to units picked at random, so the groups differ only by the change and by chance.
- Difference in differences: how much one group changed, minus how much similar groups changed over the same months.

#### [day1#worry-not-question] One request, two ways to begin

*The request*

**Metering engineer, request R4:** The acoustic-logger pilot in District D2 found lots of leaks. Should we buy loggers for more districts?

**Analyst, first reflex (weak example):** I will count the leaks the loggers found and compare districts.

**Analyst, framed (good example):** Should the utility buy loggers for Districts D1 and D4 next year? Buy if detection cut non-revenue water by at least 3 points in District D2, relative to the other districts.

A request names a worry; a question names a decision.

#### [day1#five-requests] Five requests: what is missing from each?

*The given*

| Request | From | What is missing |
| --- | --- | --- |
| R1 "Water loss in District D1 is out of control" | Director | The choice the board faces |
| R2 "Look into the estimated bills" | Billing manager | A threshold for acting |
| R3 "Find out what is going on" with repeats | Service manager | Everything but the topic |
| R4 "Should we buy loggers for more districts?" | Metering engineer | The outcome: water, not leaks found |
| R5 "Do the smart meters work?" | Director | Work at what: saving water or measuring it? |

#### [day1#decision-first] The decision comes first: who chooses, between what

*Before the data*

- **Decision maker.** A person with the authority and the budget: the director, with the capital committee
- **The decision.** A question that ends in a choice: "Should ...?", "Which ...?"
- **Options.** At least two, with "do nothing" among them

> These three, the number that answers and the rule for acting on it make a framing card.

#### [day1#estimand-parts] An estimand states exactly which number answers the question

*The number that answers*

| Part | Question it answers | R4, framed |
| --- | --- | --- |
| **Population** | Which units, which period? | District-months of six districts, months 1 to 24 |
| **Variable** | What is measured on each unit? | Non-revenue water, % of the water put in |
| **Contrast** | With what, against what? | District D2 with detection against five districts without |
| **Intercurrent events** | What happens on the way that changes the meaning? | The bulk meter was recalibrated in month 13 |
| **Summary** | Which one number? | Difference in differences, in points |

#### [day1#leaks-found-trap] Leaks found is an activity; water lost is the outcome

*The variable*

- Crews who search **find more leaks by design**: a rise says that they searched
- The company pays for water lost, so the variable is **non-revenue water**
- By district, months 13 to 24

| Item | Value |
| --- | --- |
| District D1 | 39.3% |
| District D2 | 28.0% |
| District D4 | 27.7% |
| District D6 | 26.9% |
| District D5 | 22.3% |
| District D3 | 16.5% |

#### [day1#decision-rule] A decision rule names the number at which the choice changes

*When to act*

- **Not a rule.** "Buy loggers if detection works well."
  "Act if many bills are estimated."
- **A rule.** "Buy for a district if detection cut non-revenue water by at least 3 points and the district is above 25%."
  "Book second visits if more than 10% of District D4 bills are estimated."

> **Why now.** A threshold set after the result bends to the result.

#### [day1#affected-and-personal-data] Every card says who is affected and whether personal data are needed

*Responsible framing*

- **Affected:** customers facing interruptions, readers, crews, other uses of the budget
- **Personal data:** a district total answers R4; names, mobiles and national IDs do not help

- **The rule behind it.** The Personal Data Protection Law limits personal data to the minimum the purpose needs.

#### [day1#peer-test] A card is done when a peer can plan from it without asking you

*The test of a card*

```python
# file: Lab 1.1
U.card_gaps({"decision": "Look into the estimated bills",
             "decision_rule": "Act if the share is high"})
```

```text
# file: what a peer still asks
What is the decision maker?  What are the options?
Is the decision written as a question that ends in a choice?
Estimand: what is the population? ... the summary?
Decision rule: at what number does the choice change?
What does 'high' mean here, in a number?
```

#### [day1#check-framing] Which gap matters most in this card?

*Checkpoint*

**Question:** The billing manager's card reads: "Measure how accurate District D4's bills were in 2026, using all billing data, and report the results to management." What should be added first?

- A. A longer period, so the estimate is more precise
- B. The decision it informs and the number at which that decision changes
- C. A chart template for the management report
- D. A model of which bills will be inaccurate next year

#### [day1#lab-1-1] Two framing cards (AI-off)

Lab 1.1 · 25 min

Reframe two vague requests as decision questions with an estimand (AI-off): two framing cards that a peer can plan from without further questions.

[Open in Colab](https://colab.research.google.com/github/SDAIAAcademy/ds-310/blob/main/labs/D1_1_reframe_two_vague.ipynb)

- [ ] Read the two requests and the baseline numbers (4 min)
- [ ] Card 1: decision maker, decision and options (6 min)
- [ ] Card 1: estimand and decision rule (6 min)
- [ ] Card 2: the same, faster (6 min)
- [ ] Peer test: what a planner would still ask (3 min)
- [ ] ✱ Stretch: Frame a third request and swap it with a neighbour

### Session 2: Question types

#### [day1#s2] Question types

*Session 2*

- Classify a request as descriptive, predictive, causal or unanswerable
- Match each type to description, an experiment, a causal analysis, a model or no analysis
- Change the recommendation when a constraint changes

Course map: Day 1 of 3, session 2 of 4

#### [day1#four-labels] Each kind of question needs a different kind of analysis

*Four labels*

| The request asks | Label | It needs |
| --- | --- | --- |
| What happened, how much, where | **Descriptive** | A description |
| What will happen to each unit | **Predictive** | A predictive model: a score per unit |
| What a change did, or would do | **Causal** | An experiment if one can still run; otherwise a causal analysis of existing data |
| Something the data cannot reach, or no decision | **Unanswerable** | No analysis yet: reframe or collect |

#### [day1#mistaken-type] Most analysis errors start by mistaking the type of question

*The commonest error*

A finer list adds two types: **exploratory**, a search for patterns, and **inferential**, from a sample to everyone.

| Real type | Taken for | The error |
| --- | --- | --- |
| Inferential | Causal | Correlation read as causation |
| Exploratory | Inferential | Data dredging: a pattern found by searching, claimed for everyone |
| Exploratory | Predictive | Overfitting: a rule that fits only the data it came from |

#### [day1#which-misleads] Three requests: which label does each one get?

*Words mislead*

- **C1.** "How many leak repairs did each district have last quarter?" **Descriptive:** a count of the past
- **C2.** "Which accounts are likely to get an estimated bill next month?" **Predictive:** a forecast per account
- **C5.** "Which mains are most likely to burst next summer?" **Predictive:** a forecast per main

> **Ask two things.** Past or future? The whole group, or each unit? The word "which" does not tell you.

#### [day1#experiment-or-not] Can this change still be tested by an experiment?

*Causal questions*

- **C4.** A text message before the reader's visit: an idea so far **Yes.** Pick accounts at random
- **C8.** Smart meters, in one district since month 13 **No.** A causal analysis against similar districts
- **C3.** A target to settle calls at once, everywhere since month 13 **No.** A causal analysis, and the weakest: nobody left to compare with

> **The rule.** An experiment needs a change that can still be assigned at random.

#### [day1#unanswerable] "Unanswerable" is an answer, if it comes with a better question

*The fourth label*

- **C6 as asked.** "Why do customers distrust us?" No decision, and no data on trust.
- **C6 reframed.** "Which contact reasons are followed by a repeat contact within seven days most often, so we fix the top two first?"

- Say what data would make it answerable, and what decision it would serve

#### [day1#constraint-changes] When a constraint changes, the recommendation changes with it

*The meeting moves*

**Director:** The text-message budget is frozen until next year, and the board wants a decision on meter reading in ten business days. No new trial can run before then.

**Analyst (good example):** Then C4 gets no analysis now: decide the reading schedule on cost and practicality, and run the reminder experiment when the budget returns.

> **In the capstone.** The sponsor changes one constraint during your talk.

#### [day1#process-models] A project cycle starts with the business, but frames no question

*Process models*

1. **Business understanding** the only phase about the decision
2. **Data understanding, preparation, modeling, evaluation, deployment** five phases about the data and the model

- These six phases are CRISP-DM, the cross-industry standard process for data mining
- It assumes a model will be built: no place for "no analysis"

#### [day1#check-question-type] What does this request need?

*Checkpoint*

**Question:** In month 13 the utility moved meter reading in all six districts to a new contractor. The billing manager asks: "Did the new contractor cut the number of estimated bills?" The decision is whether to renew the contract.

- A. A description of estimated bills by month
- B. An experiment that randomises districts
- C. A causal analysis of existing data, stating its weaknesses
- D. A predictive model of estimated bills

#### [day1#lab-1-2] Eight requests classified

Lab 1.2 · 25 min

Classify eight requests as descriptive, predictive, causal or unanswerable, name the analysis each needs, and revise when the sponsor changes a constraint.

[Open in Colab](https://colab.research.google.com/github/SDAIAAcademy/ds-310/blob/main/labs/D1_2_classify_eight_requests.ipynb)

- [ ] Read the four labels and the eight requests (3 min)
- [ ] Classify each request (8 min)
- [ ] Name the analysis each one needs (6 min)
- [ ] The sponsor changes a constraint: revise (5 min)
- [ ] Compare with the key and explain one disagreement (3 min)
- [ ] ✱ Stretch: Rewrite the unanswerable request so that data could answer it

### Session 3: Interviewing a stakeholder

#### [day1#s3] Interviewing a stakeholder

*Session 3*

- Map decision makers, users and affected groups for a request
- Ask open questions that surface constraints and acceptable evidence
- Record what was said apart from what was assumed

Course map: Day 1 of 3, session 3 of 4

#### [day1#three-groups] Map who decides, who uses the answer and who is affected

*Request R3, repeat complaints*

- **Decide.** The service manager, with the director for the call-centre contract
- **Use.** Team leaders; the outsourced call-centre supplier
- **Affected.** Customers who call again; agents whose bonus rides on a target; older customers with estimated bills

#### [day1#open-questions] Two questions to the same manager

*How you ask*

**Question 1:** Don't you think it's the agents?

**Service manager (weak example):** Yes, I suppose so.

**Question 2:** How do you know that a repeat contact is the same customer?

**Service manager (good example):** The system links contacts by mobile number. When a customer calls from another phone, it is a new customer to us.

A leading question finds agreement; a closed one gets yes or no. An open question finds constraints.

#### [day1#six-topics] Six topics cover most of what a stakeholder knows

*What to cover*

1. **The decision and its date**: what changes, and by when?
2. **How the number is counted**: how do you know it is a repeat?
3. **Acceptable evidence**: what would convince you?
4. **Incentives**: which targets do people work under?
5. **What changed**: what moved in the last year?
6. **Rules on data**: what may be used, by whom, where?

#### [day1#hidden-constraints] Five constraints changed the analysis before it started

*What nobody volunteers*

| Heard in the interview | What it changes |
| --- | --- |
| Contacts linked by mobile number | Repeats from another phone are missed |
| Contract renewal in four weeks | The deadline, and the decision |
| First-contact resolution (calls settled at once) carries a bonus since month 13 | "Resolved" is no longer a clean measure |
| Recordings need the data protection officer | No call audio in a two-week plan |
| Trusts repeats within seven days, not the survey | Which measure the answer uses |

#### [day1#heard-assumed] Write what you heard apart from what you assumed

*The record*

- **Heard.** "We shortened the call script in month 13. Handling time fell a lot."
- **Assumed.** That repeat contacts rose after month 13. Not yet checked in the data.

> **Why it matters.** An assumption written as a fact becomes a finding by Day 3.

#### [day1#acceptable-evidence] Agree the evidence before you produce it

*Before the analysis*

- The service manager trusts **repeat contacts within seven days**
- Not the **satisfaction survey**: few people answer it

- **On the framing card.** The variable is the evidence the decision maker accepts. If it is not, or has a known flaw, the card says so.

#### [day1#role-play-rules] The interview is a role-play

*The role-play*

- **In the room.** The trainer or a neighbour holds the role card and answers only what is asked. Eight minutes, then swap.
- **Alone.** `U.interview("service_manager", q)` answers by topic and counts the constraints you reached.

#### [day1#check-interview] Which question finds out how a repeat is counted?

*Checkpoint*

**Question:** You suspect the repeat-contact rate is undercounted, but you do not know how the system links contacts. Which question do you ask the service manager?

- A. "How does the system decide that two contacts come from the same customer?"
- B. "Is the repeat rate accurate?"
- C. "Surely some repeats are missed, right?"
- D. "Do you trust the repeat-contact figures?"

#### [day1#lab-1-3] Interview the operations manager

Lab 1.3 · 25 min

Interview a role-played operations manager and record constraints and acceptable evidence: an interview record with the constraints found and the questions left.

[Open in Colab](https://colab.research.google.com/github/SDAIAAcademy/ds-310/blob/main/labs/D1_3_interview_role_played.ipynb)

- [ ] Read the request and the stakeholder map (3 min)
- [ ] Write six open questions (6 min)
- [ ] Interview: a role-play or the stand-in (8 min)
- [ ] Record constraints and acceptable evidence (6 min)
- [ ] List what you did not ask (2 min)
- [ ] ✱ Stretch: Interview the data protection officer about the same request

### Session 4: Feasibility and scope

#### [day1#s4] Feasibility and scope

*Session 4*

- Estimate when each dataset in a plan can be ready
- Apply classification, sharing time limits and minimisation to a data request
- Cut a question's scope until it fits the deadline

Course map: Day 1 of 3, session 4 of 4

#### [day1#three-clocks] Three clocks decide whether a question is answerable in time

*Feasibility*

1. **Decision** the board meets in 10 business days
2. **Analysis** 4 business days for this team
3. **Data ready** by business day 6, approvals and sharing requests done

> **What goes wrong:** the data request goes out after the plan.

#### [day1#inventory-days] Do road works explain the bursts in District D1? Five datasets would help

*The given*

| Dataset | Held by | Class | Ready (business days) |
| --- | --- | --- | --- |
| Leak-repair work orders | The utility | Restricted | 1 |
| Daily temperature | Open data | Public | 0 |
| Billing reads | The utility | Restricted | 2 |
| Pipe network | The utility | Secret | 8 |
| Road-works permits | Regional roads office | Restricted | 15 |

> **Recap.** A dataset's classification (Top Secret, Secret, Restricted or Public) sets who may use it, and how.

#### [day1#sharing-timeframe] Where do the 15 business days come from?

*Road-works permits*

**10 + 5** business days at most: assess, then share once approved

- Another entity holds the data: the Data Sharing Policy of the National Data Management Office (NDMO) sets the limits

#### [day1#classification-levels] The classification of a dataset sets where and how fast you can use it

*Four levels*

- **Top Secret.** Not in a two-week plan
- **Secret.** Pipe network: a security approval, 8 days
- **Restricted.** Billing, repairs, contacts: inside the utility's environment
- **Public.** Open temperature data: no request

> **Hosted assistants.** A Restricted extract does not go to a public assistant.

#### [day1#minimise-request] Ask for what the purpose needs, not what happens to be ready

*Billing reads, ready in time*

- **Tempting.** "Billing reads are ready in two days: take them, we might link bursts to customers later."
- **Better.** "The burst question needs repairs and temperature. Billing brings names, mobiles and national IDs it does not need."

> This is data minimisation: on the card, a reason for every dataset kept.

#### [day1#cut-scope] Cut the question until it fits, and say what the cut leaves out

*Cutting scope*

1. **Asked (causal)** Do road works explain the bursts in District D1, and should renewal go to its oldest mains?
2. **Scoped (descriptive)** Have bursts in District D1 become more frequent over 24 months, and do they follow summer temperatures, enough to justify a renewal study?

#### [day1#phase-two] A scoped card says what is left unanswered and requests it now

*The cost of the cut*

- **Left unanswered:** whether road works or pipe age cause the bursts
- **Requested today:** the road-works permits (a sharing request) and the pipe network (a security approval)
- **Told to the sponsor:** a description now, a causal answer in about a month

> **What goes wrong.** The scoped answer is presented as the answer to the original question.

#### [day1#check-feasibility] How do you answer this data request?

*Checkpoint*

**Question:** Planning the burst analysis, a colleague asks for the billing extract with national IDs "in case we want to link bursts to customers later". The question is about bursts by month.

- A. Take it: it is ready in two days
- B. Take it, but scramble (hash) the national IDs
- C. Refuse it: Restricted data cannot be analysed
- D. Leave it out: the burst question needs no personal data; a later purpose gets its own request

#### [day1#lab-1-4] Check and cut one question

Lab 1.4 · 25 min

Check one question against the data inventory and the deadline and cut its scope until it is answerable in ten business days.

[Open in Colab](https://colab.research.google.com/github/SDAIAAcademy/ds-310/blob/main/labs/D1_4_check_one_question.ipynb)

- [ ] Read the card and the data inventory (3 min)
- [ ] Days until each dataset is ready (7 min)
- [ ] Classification and personal data per dataset (5 min)
- [ ] Cut the scope to fit ten business days (7 min)
- [ ] Write the scoped card (3 min)
- [ ] ✱ Stretch: The sponsor moves the deadline to five business days: cut again

#### [day1#wrap-up] Three things to keep

*Day 1 · wrap-up*

- **Decision first.** A card names a choice, an estimand and a rule.
- **Type before method.** Four labels; "no analysis" is a valid recommendation.
- **Feasible by the date.** Count back from the decision; minimise personal data; say what the cut leaves out.

#### [day1#next] Day 2: Know the domain, plan the work

*Next*

Read the three short files in `labs/data/briefing/` (metering, billing cycles, leak repair).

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

#### [day2#water-balance] What sits inside non-revenue water?

*The domain*

1. **System input** what the bulk meters measure
2. **Billed consumption** what the bills say
3. **Non-revenue water** the difference

- **Real losses.** Leaks, bursts and overflows up to the customer meter
- **Apparent losses.** Meter inaccuracy, billing errors, unauthorised use: delivered, not billed

> A change in metering or billing moves non-revenue water with no drop saved.

#### [day2#meter-to-bill] Seven steps turn water at a meter into a percentage in a report

*The process*

1. Water passes the customer meter
2. A reader visits on a route, every 27 to 35 days
3. A read is taken, or the bill is estimated
4. A bill is issued for the period ending this month
5. Bills are summed by district and month
6. The bulk meter gives district input for the calendar month
7. Non-revenue water is input minus billed

#### [day2#estimated-bills] An estimated bill is the average of the last three actual reads

*Estimated bills*

- It does not follow the summer rise, so summer bills come in **low**
- Non-revenue water looks **too high**; a real bill catches up later, but not in these data
- District D4 estimates one bill in six

| Item | Value |
| --- | --- |
| District D4 | 16.4% |
| District D1 | 4.3% |
| District D5 | 3.2% |
| District D6 | 2.9% |
| District D2 | 2.4% |
| District D3 | 2.3% |

#### [day2#billing-cycles] A "monthly" bill covers 27 to 35 days

*The billing period*

- The bulk meter measures a calendar month; the bill measures a reading period
- A 35-day bill in a 30-day month makes the district look **tight**
- Rescaling each bill to 30 days removes about four fifths of the swing

**4.29 → 0.85** standard deviation (usual distance from the average) of monthly non-revenue water, District D5, months 1 to 12, in points: raw, then rescaled

#### [day2#smart-meter-step] District D3's bills rose after the smart meters. Why?

*District D3 and the smart meters*

| Billed per account per 30 days, year 2 against year 1 | Change |
| --- | --- |
| District D3, smart meters from month 13 | +12.1% |
| The other five districts | -1.6% |

- Old mechanical meters miss about **1.5% more each year**
- New meters bill water the old ones missed: **apparent losses** fall, use did not rise
- So District D3 had the lowest non-revenue water on Day 1

#### [day2#ask-the-engineer] The engineer knows what the documents leave out

*The expert interview*

**You:** How is the district input measured, and has anything changed with those meters?

**Metering engineer (good example):** The District D2 bulk meter was over-reading for a few months. It was recalibrated in month 13.

**You:** When is a repair job closed?

**Metering engineer (good example):** Since month 13 the target is three days, so crews close the job when they leave the site. If the leak comes back, it is reopened.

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

#### [day2#check-data-made] What does the rise in recorded leaks show?

*Checkpoint*

**Question:** From month 13, District D2's crews search for leaks with acoustic loggers. Recorded leaks there more than triple. A manager says "the network there is getting worse".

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

#### [day2#outcome-or-proxy] Each decision needs an outcome. Which number is at hand?

*Three decisions*

| Decision | Outcome it needs | Number at hand | Outcome known |
| --- | --- | --- | --- |
| Call-centre contract | No further contact within 30 days | Call marked resolved | 30 days later |
| Repair crews | Days from report to final fix | Days from job created to closed | When no reopening follows |
| Leak detection | Water lost | Leaks found | Months later |

> A number that stands in for an outcome is a proxy: known early, easy to move.

#### [day2#goodhart-four] A proxy fails under pressure in four ways

*Under pressure*

> Press on a number to control people, and its old pattern tends to break: Goodhart's law.

- **Regressional.** Selecting on a noisy proxy also selects the noise
- **Extremal.** Pushed into a range where the old relation no longer holds
- **Causal.** The action taken on the proxy breaks its link to the goal
- **Adversarial.** People with other goals game the measure

#### [day2#proxy-earns-place] A proxy earns its place by tracking the outcome in past data

*The check, in year 1*

- **12.1%** contact again within 30 days after a call marked resolved, months 1 to 12
- **78.2%** contact again within 30 days after a call not marked resolved

- Check it in data from before anyone was paid on the proxy
- Necessary, not enough: the action must move both in the same way

#### [day2#repair-time-gamed] Repair time halved. What else would you check?

*The first target*

| Repair jobs | Months 1 to 12 | Months 13 to 24 |
| --- | --- | --- |
| Median days, job created to closed (the target) | 4 | 2 |
| Jobs reopened after closure | 5.6% | 25.7% |
| Mean days, customer report to final fix | 4.85 | 5.17 |
| Correlation of the target with the customer's wait, per job | 0.67 | 0.27 |

The customer's wait did not halve: it grew.

#### [day2#fcr-gamed] Calls marked resolved rose by 12.6 points. What did customers do?

*The second target*

- **73.5 → 86.1%** contacts marked resolved (the proxy)
- **70.4 → 67.0%** contacts with no further contact within 30 days (the outcome)
- **12.1 → 25.6%** contact again within 30 days after a resolved mark

> **Two changes in month 13:** the target and a shorter call script.

#### [day2#outcome-arrives-late] Can the contract decision use today's calls?

*Time*

1. **Day 0** Call ends: the proxy is known
2. **Day 28** Contract decision
3. **Day 30** Repeat or not: the outcome is known

- Contacts of the last 30 days are **not yet scored**: unknown, not settled
- The card says when the outcome is known, and what to watch until then

#### [day2#guardrails] A guardrail is a second metric that worsens when the first is gamed

*A second metric*

| Target | Gamed by | Guardrail | Before → after |
| --- | --- | --- | --- |
| Repair time | Closing before the leak is fixed | Jobs reopened after closure | 5.6 → 25.7% |
| First-contact resolution | Marking a call resolved when the customer must call again | Contacts followed by another within 30 days | 29.6 → 33.0% |

#### [day2#good-guardrail] A good guardrail is hard to game in the same move

*Three tests*

- **Opposite direction.** It worsens when the target is gamed: reopenings rise when jobs close early
- **Different owner.** Someone other than the people under the target produces it: the customer's next call
- **Closer to the goal.** It measures what the customer or the network lives with: report to final fix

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

The logger pilot is **observational**: the change has happened, and nobody assigned it at random.

1. **Question**: the framed decision
2. **Data**: fields, dates, grain (what one row is)
3. **Method**, with its comparison
4. **Detectable change**: the smallest effect the data can show

5. **Threats**: at least three ways the answer could be wrong, each with what the plan does about it
6. **The result that changes the decision**, in numbers
7. **Timeline**: in business days, back from the decision

#### [day2#fixed-before] Every analysis is a chain of choices

*Choices*

- Which months, which districts, raw or rescaled, mean or median: each choice is a fork
- Made after seeing the data, each fork drifts toward the result someone hoped for: forking paths
- Gelman and Loken: it happens even with **one analysis and no conscious fishing**

> **Recap.** Pre-registration fixes an experiment's choices before its data. An observational plan does the same, and must also choose its comparison.

#### [day2#plan-data-grain] Ask for the grain the method needs, not the rows the system holds

*Data*

| Dataset | What the plan asks for | Ready |
| --- | --- | --- |
| Billing reads | Billed m3 and billing days as district-month totals: no names, mobiles or IDs | 2 days |
| Bulk supply | Input by district and month | 1 day |
| Pipe network, road works | Not needed for this question | 8 and 15 days |

#### [day2#plan-method] Compare District D2 with the other districts, and skip the months that mix effects

*Method*

1. **Before: months 1 to 9** District D2 and five districts
2. **Months 10 to 14 left out** meter drift, recalibration, detection starting
3. **After: months 15 to 24** the same districts

Difference in differences: District D2's change minus the other districts' change, bills rescaled to 30 days.

#### [day2#detectable-change] The rule needs 3 points. Can this plan see them?

*Detectable change*

| Item | Value |
| --- | --- |
| The decision rule | 3 points |
| Raw bills | 6.45 points |
| Rescaled to 30 days | 1.27 points |

- Detectable here: about 2.8 standard errors (the usual miss of an estimate)
- Knowing this **before** the analysis changes the method

#### [day2#would-change] Write the result that would change the decision, in numbers

*The deciding result*

- **Vague.** "If detection shows a meaningful effect, consider extending it."
- **Deciding.** "Below 3 points, or an interval that reaches 0: do not buy. 3 points or more: buy for District D1 (39.3%) and consider District D4."

> **Recap.** A 95% confidence interval is the range of effects that fit the data.

#### [day2#plan-rubric] A rule check catches missing parts; a reader judges the rest

*Scoring*

```python
# file: Lab 2.3
U.score_plan(plan)
{'complete': 2, 'data_feasible': 2, 'method_has_comparison': 2,
 'threats': 2, 'would_change_numeric': 2, 'fits_two_pages': 2,
 'total': 12, 'max': 12}
```

> **Necessary, not sufficient.** A plan can score 12 and pick the wrong comparison.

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

*Ten questions*

| The question | Threat | The question | Threat |
| --- | --- | --- | --- |
| Chosen, or kept, in a way linked to the outcome? | **Selection** | Does the metric still mean what it meant? | **Construct** |
| Picked because it was extreme? | **Regression to the mean** | Are events lost or merged? | **Missing or merged** |
| Did something else change at once? | **History** | Does one unit affect the others? | **Spillover** |
| Did the way of measuring change? | **Measurement change** | Choices made after seeing the data? | **Forking paths** |
| Do the periods differ by season? | **Seasonality** | Too few units to see the signal? | **Small sample** |

#### [day2#regression-to-mean] A district has the worst figure this month. What does it do next month?

*The worst month*

- **-3.42** points: next-month change of the district with the highest non-revenue water, months 1 to 12
- **+0.33** points: next-month change of all districts in the same months

> **Regression to the mean.** A colleague's Plan A studies District D2 because it was highest in month 12. Part of its fall needed no detection.

#### [day2#measurement-change] District D2 fell by about 4 points. How much of it is detection?

*Plan A, in numbers*

| Non-revenue water, bills rescaled to 30 days | District D2 | Other districts |
| --- | --- | --- |
| Months 1 to 9 | 31.5% | 29.0% |
| Months 10 to 12, Plan A's "before" | 36.2% | 29.1% |
| Months 13 to 15, its "after" | 32.1% | 27.4% |

> **Measurement change.** The bulk meter was over-reading, which inflated the "before" months.

#### [day2#history-month-13] Month 13 changed five things at once

*History*

- Active detection in District D2
- Bulk-meter recalibration in District D2
- Smart meters in District D3
- Repair-time and first-contact targets everywhere
- A shorter call script in the contact centre

- **What a comparison answers.** Changes shared by every district cancel out. Changes in one district, such as District D3's meters, distort it: run it with and without that district.

#### [day2#construct-threat] "First-contact resolution rose by 12 points: keep the target"

*Plan B*

- **A construct threat.** The target corrupted the metric that measures it: the mark is set by the agents whose bonus depends on it.
- **Better.** Judge it by repeat contacts within seven days, which the customer produces; state that mobile-number linking undercounts them.

#### [day2#rank-threats] List three threats, ordered by how much each could change the decision

*The order*

1. **Could reverse the decision**: the estimate may be mostly artefact (regression to the mean, measurement change)
2. **Could move it across the threshold**: a bias of a few points near the 3-point rule (history)
3. **Adds noise only**: mention it, do not lead with it (small sample, when the detectable change is small)

> **Tomorrow.** Review notes are ranked the same way, not in the order you found them.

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
- **Check the proxy.** Frame the outcome; keep a proxy only while it tracks the outcome, and guard it.
- **Plan, then look.** Method, exclusions, detectable change and the deciding result are fixed before the outcome.

#### [day2#next] Day 3: Review others' work

*Next*

Tomorrow you review analyses received from colleagues. Bring your threat list from Lab 2.4.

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

## Capstone: Capstone: the permits backlog, framed and defended

An 8-minute talk while the sponsor changes a constraint, then 10 minutes of defence

#### [capstone#title] Capstone: the permits backlog, framed and defended

*SDAIA Academy · Problem Framing and Analytical Review*

Capstone: An 8-minute talk while the sponsor changes a constraint, then 10 minutes of defence

Data Science Track · 3 teaching days + capstone day · 8 min talk and demo · 10 min Q&A · DS-310

#### [capstone#agenda] Frame alone, finish, then present and defend

*Capstone day*

- **Supervised framing check**: three requests framed without AI assistance, on paper or offline
- **Finish and publish**: framing card, plan and ranked review notes, in a public repository by the deadline
- **Present and defend**: the talk, during which the sponsor changes a constraint, then the defence
- **Review and closing**: what the room learned, the follow-up task

#### [capstone#framing-check] The supervised framing check: three requests, 40 minutes, no AI

*20% of the result*

- Three short requests you have not seen, from three managers
- One framing card each: decision, estimand (population, variable, comparison, summary), metric, decision rule, what would change it
- Marked on whether a peer could plan from it without further questions

#### [capstone#the-brief] A municipality says its permits backlog doubled after applications moved online

*The case*

**Director of permits:** Should we hire six more plan reviewers? Tell me what to do.

**Head of plan review:** Many online applications arrive without the documents we need, and files go back to applicants, sometimes twice.

- `permits.csv`: 3,600 synthetic applications of one year
- `inventory.json`: what data exist, who holds them, how long they take
- `review/backlog_analysis.py`: a colleague's analysis, to review

#### [capstone#hand-in] Three files and a README, in a public repository

*The repository*

- **framing_card.md.** The decision, the estimand, the metric, the rule, and the guardrail you watch
- **analysis_plan.md.** At most two pages: data, method, threats, the result that would change the decision, feasibility by the date
- **review_notes.md.** Notes on your variant of the backlog analysis: problem, consequence, fix, ranked by consequence

> **Start from** `labs/capstone/README.md`: copy it to your repository and fill it in. No personal data, and the synthetic data only.

#### [capstone#own-variant] Each participant reviews a variant of the backlog analysis of their own

*Your own copy*

- The repository holds one version, for practice
- The trainer gives you your own variant this morning, with its seeded flaws
- Your review notes are matched against your variant's flaws

- **As in Lab 3.2.** The same pool of kinds of flaw, the same ranking rule: what the flaw does to the decision comes first.

#### [capstone#rubric] Five criteria, 100 points

*The capstone and its defence*

| Item | Value |
| --- | --- |
| Framing card a peer can plan from | 20% |
| Analysis plan, threats and the deciding result | 20% |
| Review notes ranked by consequence | 20% |
| The kind of analysis recommended | 10% |
| Defence under the changed constraint | 30% |

#### [capstone#weights] Three parts make the result; the defence has its own floor

*The result*

| Part | Weight |
| --- | --- |
| Supervised framing check, without AI | 20% |
| Framing card, plan and review notes, on the rubric | 50% |
| Live defence with an unseen change of constraint | 30% |

> **To pass:** 70% overall, and at least 60% on the live defence.

#### [capstone#format] The talk, the changed constraint, the defence

*Eight minutes, then ten*

- **3 min · the question.** The framing card: the decision, the estimand, the rule
- **3 min · the plan.** Method, the main threat, the result that would change the decision
- **2 min · the review.** The top note of your variant and its consequence

> **During the talk** the sponsor changes one constraint. The ten-minute defence starts from it: what changes in your recommendation, and what does not?

#### [capstone#practice-change] A practice constraint change: what happens to your plan?

*Practise it now*

**Director of permits:** The council has frozen hiring for this year. Whatever you recommend must work with the reviewers we have.

- Does the decision still exist? Which options are left?
- Does the kind of analysis change: from a causal question about staff to a description of where time is lost?
- What stays the same in your plan, and why?

#### [capstone#running-order] Who presents when

*Running order*

| # | Participant | Repository |
| --- | --- | --- |
| 1 |  |  |
| 2 |  |  |
| 3 |  |  |
| 4 |  |  |
| 5 |  |  |
| 6 |  |  |

#### [capstone#final-prep] Fifteen minutes: open your repository as a stranger would

*Before the first talk*

Open the public link in a private window. Are the three files there, and could a peer plan from your card alone?

#### [capstone#now-presenting] Talk

*Now presenting*

##### Defence

#### [capstone#review] What the room learned

*After the defences*

- **The best framing.** Which card could the room plan from without a single question?
- **The flaw most missed.** Which seeded flaw went unranked or ranked low most often?
- **The best defence.** Who moved exactly the part of the plan the constraint touched?

#### [capstone#what-next] The follow-up task, and what comes next

*After the course*

- **Follow-up task.** Within four weeks, write one framing card for a real request at work and have a colleague plan from it; keep personal and Restricted data out of anything you share.
- **Keep the repository.** It shows a framing, a plan and a review that are your own work.
- **Next Academy courses.** Metric definition in depth is DS-307; team review standards are DS-407.

#### [capstone#thanks] Thank you

*SDAIA Academy*

Problem Framing and Analytical Review
