---
course: "Problem Framing and Analytical Review"
code: "DS-310"
version: "2027.5.0"
deck: "day1"
day: 1
language: "en"
view: "trainee"
source: "https://sdaiaacademy.github.io/ds-310/slides/day1.html"
---

# Problem Framing and Analytical Review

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
| Road-works permits | Regional roads office | Restricted | 25 |

> **Recap.** A dataset's classification (Top Secret, Secret, Restricted or Public) sets who may use it, and how.

#### [day1#sharing-timeframe] Where do the 25 business days come from?

*Road-works permits*

**10 + 5 + 10** business days at most: decide, complete the agreement, share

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
- **Told to the sponsor:** a description now, a causal answer in about six weeks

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
